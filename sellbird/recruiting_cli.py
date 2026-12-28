"""CLI commands for Sellbird Recruiting Edition (Job-Family x Client-Posting Outreach).

Registers:
- `sellbird talent-catalog`  — list all 12 clients, 14 job families, and open postings
- `sellbird talent-segment`  — segment a candidate CSV/JSON into Sellbird-importable
                               per-client / per-role outreach campaigns
- `sellbird talent-config`   — generate a Nerd Talent recruiting `sellbird.local.yaml`
"""

from __future__ import annotations

import json
import pathlib
from typing import Any

from sellbird.recruiting_catalog import CLIENT_CATALOG, JOB_FAMILIES, get_catalog
from sellbird.recruiting_segmenter import load_candidate_rows, segment_candidates


def render_recruiting_yaml(client_filter: str = "") -> str:
    """Build an approval-first sellbird.local.yaml configured for Nerd Talent recruiting."""
    cat = get_catalog(client_filter=client_filter)
    hiring_signals: list[str] = []
    for c in cat["clients"]:
        for r in c["roles"]:
            if r["title"] not in hiring_signals:
                hiring_signals.append(r["title"])
    signals_yaml = "\n".join(f'    - "{s}"' for s in hiring_signals[:25])
    clients_line = ", ".join(c["client"] for c in cat["clients"])
    return f"""# sellbird.local.yaml — Nerd Talent Recruiting Edition (Repurposed Sellbird)
# Target clients ({cat['client_count']}): {clients_line}
# Safety: Keep require_approval: true and use PERSONAL emails only for confidential candidate outreach.

persona:
  name: "Jason Liu"
  company: "Nerd Talent"
  role: "Founder & Technical Recruiting Partner"
  tone: "direct, peer-to-peer, technical, concise"

product:
  name: "Nerd Talent — Confidential AI, Inference, Silicon & Applied AI Search"
  one_liner: "Direct, calibrated introductions to Staff+, Research, Silicon, FDE, Product, and GTM roles at frontier AI labs and inference startups."
  offer:
    booking_url: "https://cal.com/nerdtalent/role-brief"

icp:
  titles:
    - "Staff Software Engineer"
    - "Principal Engineer"
    - "ML Compiler Engineer"
    - "Inference Systems Engineer"
    - "GPU Kernel Engineer"
    - "ASIC Architect"
    - "Research Scientist"
    - "Forward Deployed Engineer"
    - "Technical Product Manager"
  hiring_signals:
{signals_yaml}

channels:
  email:
    require_approval: true
    daily_limit: 12
    send_window:
      start: "08:30"
      end: "17:00"
      weekdays_only: true

writer:
  site_facts: false
  max_words: 65
  prompt_file: "prompts/writer_recruiting.md"
"""


def cmd_talent_catalog(args: Any) -> None:
    cat = get_catalog(client_filter=args.client, family_filter=args.family)
    if args.json:
        print(json.dumps(cat, indent=2))
        return
    print(f"\nNerd Talent Client & Job-Family Catalog ({cat['client_count']} clients, {cat['role_count']} open roles)\n")
    for c in cat["clients"]:
        print(f"  {c['client']}  ({c['ats_url']})")
        for r in c["roles"]:
            fam_label = JOB_FAMILIES[r["family"]]["label"]
            locs = ", ".join(r["locations"])
            print(f"    - [{r['role_id']}] {r['title']}  |  Family: {fam_label}  |  {locs}")
        print()


def cmd_talent_segment(args: Any) -> None:
    rows = load_candidate_rows(pathlib.Path(args.input_file))
    out_dir = pathlib.Path(args.out_dir) if args.out_dir else None
    result = segment_candidates(
        rows,
        client_filter=args.client,
        family_filter=args.family,
        location_filter=args.location,
        min_score=args.min_score,
        personal_only=not args.include_linkedin_only,
        limit_per_role=args.limit_per_role,
        max_per_source_company=args.max_per_company,
        out_dir=out_dir,
    )
    summary = result["summary"]
    if args.json:
        print(json.dumps(summary, indent=2))
        return

    mode = "Personal Email Only (Confidential-Safe)" if summary["personal_only_filter"] else "All Candidates (Personal Email + LinkedIn DM)"
    print(f"\nSellbird Recruiting Segmentation Complete [{mode}]")
    print(f"  Scanned unique candidates : {summary['total_unique_candidates_scanned']:,}")
    print(f"  Matched candidates (>={summary['min_score']}) : {summary['matched_candidates']:,}\n")

    print("  Matches by Client:")
    for client, info in summary["client_matrix"].items():
        top_fams = ", ".join(f"{JOB_FAMILIES[k]['label']}={v}" for k, v in list(info["by_family"].items())[:4])
        print(f"    - {client:18s} : {info['total_matches']:5d}  ({top_fams})")

    if summary["exported_csv_files"]:
        print(f"\n  Exported {len(summary['exported_csv_files'])} Sellbird-importable campaign CSVs to {out_dir}")
        print("  Next step: sellbird import <campaign.csv>  (drafts wait in the Approval Outbox)")
    print()


def cmd_talent_config(args: Any) -> None:
    yaml_text = render_recruiting_yaml(client_filter=args.client)
    if args.out:
        out_path = pathlib.Path(args.out)
        out_path.write_text(yaml_text, encoding="utf-8")
        print(f"Wrote Nerd Talent Sellbird config to {out_path}")
    else:
        print(yaml_text)


def register_recruiting_commands(subparsers: Any) -> None:
    sub = subparsers.add_parser(
        "talent-catalog",
        help="List Nerd Talent's 12 clients, 14 job families, and open client job postings",
    )
    sub.add_argument("--client", default="", help="Filter by client name or slug (e.g. gimlet, openai)")
    sub.add_argument("--family", default="", help="Filter by job family (e.g. ml_compilers, fde, hardware_silicon)")
    sub.add_argument("--json", action="store_true", help="Output raw JSON")
    sub.set_defaults(func=cmd_talent_catalog)

    sub = subparsers.add_parser(
        "talent-segment",
        help="Segment a candidate CSV/JSON across every Job Family + Client Job Posting (exports Sellbird CSVs)",
    )
    sub.add_argument("input_file", help="Path to local enriched LinkedIn CSV or JSON file")
    sub.add_argument("--client", default="", help="Filter to one client (e.g. 'Gimlet Labs', 'Normal Computing')")
    sub.add_argument("--family", default="", help="Filter to one job family (e.g. ml_compilers, inference, fde)")
    sub.add_argument("--location", default="", help="Filter candidate location substring (e.g. 'San Francisco', 'New York')")
    sub.add_argument("--min-score", type=int, default=58, help="Minimum candidate-to-role fit score 0-100 (default: 58)")
    sub.add_argument("--include-linkedin-only", action="store_true", help="Include candidates without personal email (marked linkedin_dm)")
    sub.add_argument("--limit-per-role", type=int, default=50, help="Max candidates exported per client role CSV (default: 50)")
    sub.add_argument("--max-per-company", type=int, default=5, help="Max candidates from any one source employer per role (default: 5)")
    sub.add_argument("--out-dir", default="", help="Directory to write per-role Sellbird-importable CSVs and segment_matrix.json")
    sub.add_argument("--json", action="store_true", help="Output summary matrix as JSON")
    sub.set_defaults(func=cmd_talent_segment)

    sub = subparsers.add_parser(
        "talent-config",
        help="Generate an approval-first sellbird.local.yaml for Nerd Talent recruiting campaigns",
    )
    sub.add_argument("--client", default="", help="Optional single client filter")
    sub.add_argument("--out", default="", help="Write config to file path instead of stdout")
    sub.set_defaults(func=cmd_talent_config)
