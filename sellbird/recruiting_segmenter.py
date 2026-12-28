"""Recruiting Job-Family & Client-Posting Segmentation Engine for Sellbird.

Repurposes Sellbird's pipeline for technical recruiting:
1. Classifies every candidate from a CSV/JSON export (including 50-column enriched
   LinkedIn connections) into every matching Job Family (14 families).
2. Scores each candidate against every open Client Job Posting across the 12-client
   catalog (Gimlet Labs, Normal Computing, EliseAI, David AI, OpenAI, Anthropic,
   Together AI, Fireworks AI, Baseten, Modal, Tenstorrent, Tensordyne).
3. Enforces anti-poach exclusions (never pitches a candidate on their current employer).
4. Enforces confidential email safety (personal email only for candidate job outreach;
   flags linkedin_dm when only a corporate work email exists).
5. Drafts Sellbird-compliant recruiting openers (short, lowercase subject, zero dashes,
   zero exclamation marks, grounded in candidate skills + exact client posting) and
   exports per-client / per-job-family CSVs compatible with `sellbird import`.
"""

from __future__ import annotations

import csv
import json
import pathlib
import re
from collections import Counter, defaultdict
from typing import Any

from sellbird.recruiting_catalog import CLIENT_CATALOG, JOB_FAMILIES

CITY_ALIASES = {
    "sf": "San Francisco",
    "nyc": "New York",
    "la": "Los Angeles",
    "mv": "Mountain View",
}

BAY_AREA_CITIES = {
    "san francisco", "san jose", "mountain view", "sunnyvale", "santa clara",
    "palo alto", "menlo park", "cupertino", "san mateo", "redwood city", "fremont", "oakland",
}

HIGH_SIGNAL_PEDIGREE = (
    "openai", "anthropic", "deepmind", "google", "meta", "nvidia", "apple",
    "amd", "intel", "qualcomm", "cerebras", "waymo", "zoox", "databricks",
    "stripe", "microsoft", "amazon", "aws", "broadcom", "arm", "marvell",
)


def _first_email(raw: str) -> str:
    for part in re.split(r"[;,|\s]+", str(raw or "").strip()):
        cleaned = part.strip("<>()\"'")
        if "@" in cleaned and "." in cleaned.split("@")[-1]:
            return cleaned.lower()
    return ""


def _normalize_location(city: str, state: str, country: str) -> str:
    c = str(city or "").strip()
    if c.lower() in CITY_ALIASES:
        c = CITY_ALIASES[c.lower()]
    st = str(state or "").strip()
    co = str(country or "").strip()
    parts = [p for p in (c, st, co if co and co.upper() != "US" else "") if p]
    return ", ".join(parts) if parts else co


def _parse_year(raw: str) -> int:
    s = str(raw or "").strip()
    return int(s[:4]) if len(s) >= 4 and s[:4].isdigit() else 0


def _contains_term(haystack: str, term: str) -> bool:
    t = term.lower().strip()
    if not t:
        return False
    if len(t) <= 3 and t.isalnum():
        return bool(re.search(rf"\b{re.escape(t)}\b", haystack))
    return t in haystack


def _sanitize_sellbird_copy(text: str) -> str:
    """Enforce Sellbird writer rules: no em/en dashes between words, no exclamation marks."""
    out = text.replace("—", ", ").replace("–", ", ").replace(" - ", ", ").replace("!", ".")
    return re.sub(r"[ \t]{2,}", " ", out).strip()


def normalize_candidate(row: dict[str, Any]) -> dict[str, Any]:
    """Normalize a raw LinkedIn enriched or generic candidate row."""
    first = str(row.get("First Name") or row.get("first_name") or "").strip()
    last = str(row.get("Last Name") or row.get("last_name") or "").strip()
    full_name = str(row.get("LO Full Name") or row.get("full_name") or row.get("name") or f"{first} {last}").strip()
    if not first and full_name:
        first, _, rest = full_name.partition(" ")
        last = last or rest.strip()
    company = str(row.get("LO Current Company") or row.get("Company") or row.get("company") or "").strip()
    title = str(row.get("LO Current Title") or row.get("Position") or row.get("title") or "").strip()
    headline = str(row.get("LO Headline") or row.get("headline") or "").strip()
    skills = str(row.get("LO Skills") or row.get("skills") or "").strip()
    job_function = str(row.get("LO Job Functions") or row.get("job_function") or "").strip()
    seniority = str(row.get("LO Seniority") or row.get("seniority") or "").strip()
    city = str(row.get("LO City") or row.get("city") or "").strip()
    state = str(row.get("LO State") or row.get("state") or "").strip()
    country = str(row.get("LO Country") or row.get("country") or "").strip()
    location = str(row.get("location") or "").strip() or _normalize_location(city, state, country)
    role_start = str(row.get("LO Current Role Start") or row.get("role_start") or "").strip()
    start_year = _parse_year(role_start)
    linkedin_url = str(row.get("URL") or row.get("LO Profile URL") or row.get("linkedin_url") or "").strip()

    personal_email = _first_email(
        str(row.get("LO Personal Emails") or row.get("personal_email") or row.get("Email Address") or "")
    )
    work_email = _first_email(
        str(row.get("LO Best Work Email") or row.get("work_email") or row.get("email") or "")
    )
    work_status = str(row.get("LO Best Work Email Status") or row.get("work_email_status") or "").strip().lower()
    has_verified_work = bool(work_email and "verified" in work_status)

    return {
        "full_name": full_name or "Unknown",
        "first_name": first or "there",
        "last_name": last,
        "company": company,
        "title": title,
        "headline": headline,
        "skills": skills,
        "job_function": job_function,
        "seniority": seniority,
        "location": location,
        "role_start": role_start,
        "start_year": start_year,
        "linkedin_url": linkedin_url,
        "personal_email": personal_email,
        "work_email": work_email,
        "has_personal_email": bool(personal_email),
        "has_verified_work_email": has_verified_work,
    }


def score_candidate_families(cand: dict[str, Any]) -> dict[str, dict[str, Any]]:
    """Score a candidate across all 14 job families."""
    title_blob = f"{cand['title']} {cand['headline']}".lower()
    skill_blob = f"{cand['skills']} {cand['job_function']}".lower()
    full_blob = f"{title_blob} {skill_blob}"

    results: dict[str, dict[str, Any]] = {}
    for fam_key, spec in JOB_FAMILIES.items():
        title_hits = [k for k in spec["title_keywords"] if _contains_term(title_blob, k)]
        skill_hits = [k for k in spec["skill_keywords"] if _contains_term(full_blob, k)]
        if not title_hits and len(skill_hits) < 2:
            continue

        score = 0
        if title_hits:
            score += min(52, 34 + (len(title_hits) - 1) * 10)
        if skill_hits:
            score += min(42, len(skill_hits) * 11)
        if any(w in title_blob for w in ("staff", "principal", "senior", "lead", "director", "head", "mts", "architect")):
            score += 8
        if any(org in cand["company"].lower() for org in HIGH_SIGNAL_PEDIGREE):
            score += 6
        score = min(100, score)
        if score >= 45:
            results[fam_key] = {
                "score": score,
                "title_hits": title_hits[:4],
                "skill_hits": list(dict.fromkeys(skill_hits))[:6],
            }
    return results


def _location_fit(cand_loc: str, role_locs: list[str]) -> bool:
    cl = cand_loc.lower()
    if not cl or not role_locs:
        return False
    cand_in_bay = any(c in cl for c in BAY_AREA_CITIES)
    for rl in role_locs:
        rll = rl.lower()
        if rll in cl or (rll.split(",")[0] in cl):
            return True
        if cand_in_bay and any(c in rll for c in BAY_AREA_CITIES):
            return True
    return False


def _works_at_client(cand_company: str, client_spec: dict[str, Any]) -> bool:
    cc = cand_company.strip().lower()
    if not cc:
        return False
    for alias in client_spec.get("aliases") or [client_spec["client"].lower()]:
        a = alias.lower().strip()
        if cc == a or (len(a) >= 4 and a in cc):
            return True
    return False


def draft_recruiting_outreach(
    cand: dict[str, Any],
    client_spec: dict[str, Any],
    role: dict[str, Any],
    matched_skills: list[str],
) -> tuple[str, str]:
    """Draft a short, Sellbird pre-send-gate-compliant confidential recruiting opener."""
    first = cand["first_name"]
    fam_label = JOB_FAMILIES[role["family"]]["label"].lower()
    client = client_spec["client"]
    role_title = role["title"]
    skills_txt = ", ".join(matched_skills[:3]) if matched_skills else fam_label
    company_note = f" at {cand['company']}" if cand["company"] else ""

    subject = _sanitize_sellbird_copy(f"{client.lower()} {fam_label.split()[0]} role")
    subject = " ".join(subject.split()[:5]).lower()

    body = (
        f"Hi {first},\n\n"
        f"Saw your {skills_txt} background{company_note}. "
        f"{client} is hiring a {role_title} focused on {role['hook']}.\n\n"
        f"Open to seeing the role brief and comp band?"
    )
    return subject, _sanitize_sellbird_copy(body)


def match_candidate_to_client_jobs(
    cand: dict[str, Any],
    clients: list[dict[str, Any]] | None = None,
    min_score: int = 55,
    family_filter: str = "",
) -> dict[str, Any]:
    """Map one candidate to all matching Job Families and ranked Client Job Postings."""
    fam_scores = score_candidate_families(cand)
    if not fam_scores:
        return {"candidate": cand, "families": {}, "primary_family": "", "matches": []}

    ordered_fams = sorted(fam_scores.items(), key=lambda kv: -kv[1]["score"])
    primary_family = ordered_fams[0][0]
    full_blob = f"{cand['title']} {cand['headline']} {cand['skills']}".lower()
    ff = family_filter.strip().lower()

    matches: list[dict[str, Any]] = []
    for client_spec in (clients or CLIENT_CATALOG):
        if _works_at_client(cand["company"], client_spec):
            continue  # Anti-poach guard: never pitch current employees of the client.

        for role in client_spec["roles"]:
            fam = role["family"]
            if ff and ff != fam and ff not in JOB_FAMILIES[fam]["label"].lower():
                continue
            fam_info = fam_scores.get(fam)
            if not fam_info:
                continue

            req_skills = role.get("required_skills") or []
            req_hits = [s for s in req_skills if _contains_term(full_blob, s)]
            req_ratio = (len(req_hits) / len(req_skills)) if req_skills else 0.5

            fit = int(fam_info["score"] * 0.58 + req_ratio * 28)
            loc_match = _location_fit(cand["location"], role.get("locations") or [])
            if loc_match:
                fit += 8
            if 2021 <= cand["start_year"] <= 2023:
                fit += 6  # 3-4 yr vesting cliff receptivity
            if cand["has_personal_email"]:
                fit += 4
            fit = min(100, fit)
            if fit < min_score:
                continue

            combined_skills = list(dict.fromkeys(req_hits + fam_info["skill_hits"]))[:5]
            subject, body = draft_recruiting_outreach(cand, client_spec, role, combined_skills)
            channel = "personal_email" if cand["has_personal_email"] else "linkedin_dm"
            matches.append(
                {
                    "client": client_spec["client"],
                    "client_slug": client_spec["slug"],
                    "ats_url": client_spec["ats_url"],
                    "role_id": role["role_id"],
                    "role_title": role["title"],
                    "job_family": fam,
                    "job_family_label": JOB_FAMILIES[fam]["label"],
                    "fit_score": fit,
                    "location_match": loc_match,
                    "matched_skills": combined_skills,
                    "safe_channel": channel,
                    "target_email": cand["personal_email"] if channel == "personal_email" else "",
                    "draft_subject": subject,
                    "draft_body": body,
                }
            )

    matches.sort(key=lambda m: (-m["fit_score"], m["client"], m["role_title"]))
    return {
        "candidate": cand,
        "primary_family": primary_family,
        "families": fam_scores,
        "matches": matches,
    }


def load_candidate_rows(path: pathlib.Path) -> list[dict[str, Any]]:
    """Load candidates from CSV or JSON (including gsheets read-all --json exports)."""
    fp = pathlib.Path(path)
    if not fp.is_file():
        raise ValueError(f"Input file not found: {fp}")
    if fp.suffix.lower() == ".csv":
        with fp.open("r", encoding="utf-8", errors="replace", newline="") as fh:
            return list(csv.DictReader(fh))
    text = fp.read_text(encoding="utf-8", errors="replace").strip()
    if text.startswith("---") and "[" in text:
        text = text[text.index("["):]
    data = json.loads(text)
    if isinstance(data, list) and data and isinstance(data[0], list):
        hdr = [str(h) for h in data[0]]
        return [{hdr[i]: (r[i] if i < len(r) else "") for i in range(len(hdr))} for r in data[1:] if isinstance(r, list)]
    if isinstance(data, dict) and isinstance(data.get("contacts"), list):
        return data["contacts"]
    if isinstance(data, list):
        return data
    raise ValueError("Unsupported candidate file format.")


def segment_candidates(
    rows: list[dict[str, Any]],
    *,
    client_filter: str = "",
    family_filter: str = "",
    location_filter: str = "",
    min_score: int = 58,
    personal_only: bool = True,
    limit_per_role: int = 50,
    max_per_source_company: int = 5,
    out_dir: pathlib.Path | None = None,
) -> dict[str, Any]:
    """Segment a full candidate dataset across all (Job Family x Client Job Posting) cohorts."""
    cf = client_filter.strip().lower()
    lf = location_filter.strip().lower()
    active_clients = [
        c for c in CLIENT_CATALOG
        if not cf or cf in c["client"].lower() or cf in c["slug"].lower()
    ]
    if not active_clients:
        raise ValueError(f"No clients matched filter: '{client_filter}'")

    seen: set[str] = set()
    family_totals: Counter[str] = Counter()
    family_personal: Counter[str] = Counter()
    by_client: dict[str, Counter[str]] = defaultdict(Counter)
    by_role_bucket: dict[str, list[dict[str, Any]]] = defaultdict(list)
    total_unique = 0
    matched_candidates = 0

    for raw in rows:
        if not isinstance(raw, dict):
            continue
        cand = normalize_candidate(raw)
        key = cand["linkedin_url"].lower() or f"{cand['full_name'].lower()}|{cand['company'].lower()}|{cand['title'].lower()}"
        if key in seen:
            continue
        seen.add(key)
        total_unique += 1

        if lf and lf not in cand["location"].lower():
            continue
        if personal_only and not cand["has_personal_email"]:
            continue

        scored = match_candidate_to_client_jobs(
            cand,
            clients=active_clients,
            min_score=min_score,
            family_filter=family_filter,
        )
        if not scored["families"]:
            continue
        for fk in scored["families"]:
            family_totals[fk] += 1
            if cand["has_personal_email"]:
                family_personal[fk] += 1

        if not scored["matches"]:
            continue
        matched_candidates += 1

        # Keep top match per client for each candidate so one person isn't spammed for 5 roles at the same client.
        best_per_client: dict[str, dict[str, Any]] = {}
        for m in scored["matches"]:
            if m["client_slug"] not in best_per_client:
                best_per_client[m["client_slug"]] = m

        for m in best_per_client.values():
            by_client[m["client"]][m["job_family"]] += 1
            by_role_bucket[m["role_id"]].append(
                {
                    "email": m["target_email"],
                    "first_name": cand["first_name"],
                    "last_name": cand["last_name"],
                    "full_name": cand["full_name"],
                    "title": cand["title"],
                    "company": cand["company"],
                    "location": cand["location"],
                    "role_start": cand["role_start"],
                    "linkedin_url": cand["linkedin_url"],
                    "safe_channel": m["safe_channel"],
                    "client": m["client"],
                    "client_slug": m["client_slug"],
                    "role_id": m["role_id"],
                    "client_role": m["role_title"],
                    "job_family": m["job_family"],
                    "job_family_label": m["job_family_label"],
                    "fit_score": m["fit_score"],
                    "matched_skills": "; ".join(m["matched_skills"]),
                    "draft_subject": m["draft_subject"],
                    "draft_body": m["draft_body"],
                }
            )

    # Cap & diversify each client job posting bucket, optionally writing Sellbird-importable CSVs.
    role_campaigns: dict[str, list[dict[str, Any]]] = {}
    exported_files: list[str] = []
    csv_fields = [
        "email", "first_name", "last_name", "title", "company", "location", "linkedin_url",
        "safe_channel", "client", "client_role", "job_family", "fit_score",
        "matched_skills", "draft_subject", "draft_body",
    ]
    if out_dir is not None:
        out_dir = pathlib.Path(out_dir)
        out_dir.mkdir(parents=True, exist_ok=True)

    for role_id, bucket in sorted(by_role_bucket.items()):
        bucket.sort(key=lambda x: (-x["fit_score"], x["full_name"]))
        selected: list[dict[str, Any]] = []
        src_co_counts: Counter[str] = Counter()
        for item in bucket:
            ck = (item["company"] or f"ind-{item['full_name']}").lower()
            if max_per_source_company > 0 and src_co_counts[ck] >= max_per_source_company:
                continue
            src_co_counts[ck] += 1
            selected.append(item)
            if len(selected) >= limit_per_role:
                break
        role_campaigns[role_id] = selected

        if out_dir is not None and selected:
            csv_path = out_dir / f"{role_id}.csv"
            with csv_path.open("w", encoding="utf-8", newline="") as fh:
                writer = csv.DictWriter(fh, fieldnames=csv_fields)
                writer.writeheader()
                for row in selected:
                    writer.writerow({k: row[k] for k in csv_fields})
            exported_files.append(str(csv_path))

    client_matrix = {
        client: {
            "total_matches": sum(fams.values()),
            "by_family": dict(sorted(fams.items(), key=lambda kv: -kv[1])),
        }
        for client, fams in sorted(by_client.items(), key=lambda kv: -sum(kv[1].values()))
    }

    summary = {
        "total_unique_candidates_scanned": total_unique,
        "personal_only_filter": personal_only,
        "min_score": min_score,
        "matched_candidates": matched_candidates,
        "active_clients": [c["client"] for c in active_clients],
        "family_totals": dict(family_totals.most_common()),
        "family_personal_email": dict(family_personal.most_common()),
        "client_matrix": client_matrix,
        "role_campaign_counts": {k: len(v) for k, v in role_campaigns.items()},
        "exported_csv_files": exported_files,
    }
    if out_dir is not None:
        (out_dir / "segment_matrix.json").write_text(json.dumps(summary, indent=2), encoding="utf-8")

    return {"summary": summary, "role_campaigns": role_campaigns}
