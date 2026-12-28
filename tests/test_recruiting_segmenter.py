"""Synthetic unit tests for Sellbird Nerd Talent Recruiting Edition.

All candidates and companies in fixtures are fictional (zero real PII).
"""

from __future__ import annotations

import csv
import pathlib
import tempfile
import unittest

from sellbird.recruiting_catalog import CLIENT_CATALOG, JOB_FAMILIES, get_catalog
from sellbird.recruiting_cli import render_recruiting_yaml
from sellbird.recruiting_segmenter import (
    match_candidate_to_client_jobs,
    normalize_candidate,
    segment_candidates,
)

SYNTHETIC_CANDIDATES = [
    {
        "First Name": "Jane", "Last Name": "Example",
        "Company": "Acme Cloud", "Position": "Staff ML Compiler Engineer",
        "LO Headline": "MLIR, LLVM, Triton compiler passes and GPU kernels",
        "LO City": "SF", "LO State": "CA", "LO Country": "US",
        "LO Current Role Start": "2022-08-01",
        "LO Personal Emails": "jane.example@personal.example",
        "LO Best Work Email": "jane@acme-cloud.example", "LO Best Work Email Status": "verified",
        "LO Skills": "MLIR; LLVM; Triton; CUDA; C++; Compiler; vLLM",
        "URL": "https://www.linkedin.com/in/jane-example-demo",
    },
    {
        "First Name": "Raj", "Last Name": "Silicon",
        "Company": "FabCorp Demo", "Position": "Principal ASIC Architect",
        "LO Headline": "AI inference chip microarchitecture, RTL, SystemVerilog, HBM",
        "LO City": "Santa Clara", "LO State": "CA", "LO Country": "US",
        "LO Current Role Start": "2022-03-01",
        "LO Personal Emails": "raj.silicon@personal.example",
        "LO Skills": "ASIC; RTL; SystemVerilog; UVM; Physical Design; DFT; RISC-V; HBM",
        "URL": "https://www.linkedin.com/in/raj-silicon-demo",
    },
    {
        "First Name": "Maya", "Last Name": "Voice",
        "Company": "SynthLabs Demo", "Position": "Senior Research Scientist - Speech & Audio AI",
        "LO Headline": "ASR, TTS, multimodal voice models and RL post-training",
        "LO City": "New York", "LO State": "NY", "LO Country": "US",
        "LO Current Role Start": "2023-02-01",
        "LO Personal Emails": "maya.voice@personal.example",
        "LO Skills": "Speech; Audio; ASR; TTS; PyTorch; Deep Learning; LLM; Research",
        "URL": "https://www.linkedin.com/in/maya-voice-demo",
    },
    {
        "First Name": "Sam", "Last Name": "Forward",
        "Company": "EnterpriseAI Demo", "Position": "Forward Deployed Engineer",
        "LO Headline": "Forward Deployed Engineer building LLM evals and customer deployments",
        "LO City": "San Francisco", "LO State": "CA", "LO Country": "US",
        "LO Current Role Start": "2023-06-01",
        "LO Personal Emails": "sam.forward@personal.example",
        "LO Skills": "Forward Deployed; Evals; LLM; Python; APIs; Agents; Solutions Architecture",
        "URL": "https://www.linkedin.com/in/sam-forward-demo",
    },
    {
        "First Name": "Chris", "Last Name": "NoPoach",
        "Company": "Anthropic", "Position": "Research Scientist",
        "LO Headline": "Alignment and RL pretraining researcher at Anthropic",
        "LO City": "San Francisco", "LO State": "CA", "LO Country": "US",
        "LO Current Role Start": "2023-01-01",
        "LO Personal Emails": "chris.nopoach@personal.example",
        "LO Skills": "Alignment; Reinforcement Learning; Pretraining; PyTorch; LLM",
        "URL": "https://www.linkedin.com/in/chris-nopoach-demo",
    },
    {
        "First Name": "Taylor", "Last Name": "WorkOnly",
        "Company": "HyperNet Demo", "Position": "Staff Network Engineer",
        "LO Headline": "InfiniBand, RoCE, RDMA AI cluster fabrics",
        "LO City": "San Francisco", "LO State": "CA", "LO Country": "US",
        "LO Current Role Start": "2022-05-01",
        "LO Personal Emails": "",
        "LO Best Work Email": "taylor@hypernet.example", "LO Best Work Email Status": "verified",
        "LO Skills": "InfiniBand; RoCE; RDMA; BGP; Networking; Linux",
        "URL": "https://www.linkedin.com/in/taylor-workonly-demo",
    },
]


class RecruitingSegmenterTests(unittest.TestCase):
    def test_catalog_covers_all_12_clients_and_14_job_families(self) -> None:
        cat = get_catalog()
        self.assertEqual(cat["client_count"], 12)
        self.assertEqual(len(JOB_FAMILIES), 14)
        client_names = {c["client"] for c in CLIENT_CATALOG}
        expected = {
            "Gimlet Labs", "Normal Computing", "EliseAI", "David AI",
            "OpenAI", "Anthropic", "Together AI", "Fireworks AI",
            "Baseten", "Modal", "Tenstorrent", "Tensordyne",
        }
        self.assertEqual(client_names, expected)

    def test_compiler_silicon_research_and_fde_routing(self) -> None:
        jane = normalize_candidate(SYNTHETIC_CANDIDATES[0])
        m_jane = match_candidate_to_client_jobs(jane)
        matched_clients = {m["client"] for m in m_jane["matches"]}
        self.assertIn("Gimlet Labs", matched_clients)
        self.assertIn("Tensordyne", matched_clients)
        self.assertIn("Tenstorrent", matched_clients)

        raj = normalize_candidate(SYNTHETIC_CANDIDATES[1])
        m_raj = match_candidate_to_client_jobs(raj)
        raj_clients = {m["client"] for m in m_raj["matches"]}
        self.assertIn("Normal Computing", raj_clients)
        self.assertIn("Tenstorrent", raj_clients)
        self.assertIn("Tensordyne", raj_clients)

        maya = normalize_candidate(SYNTHETIC_CANDIDATES[2])
        m_maya = match_candidate_to_client_jobs(maya)
        maya_clients = {m["client"] for m in m_maya["matches"]}
        self.assertIn("EliseAI", maya_clients)
        self.assertIn("David AI", maya_clients)

        sam = normalize_candidate(SYNTHETIC_CANDIDATES[3])
        m_sam = match_candidate_to_client_jobs(sam)
        sam_clients = {m["client"] for m in m_sam["matches"]}
        self.assertIn("David AI", sam_clients)
        self.assertIn("Baseten", sam_clients)
        self.assertIn("Fireworks AI", sam_clients)

    def test_anti_poach_excludes_current_client_employees(self) -> None:
        chris = normalize_candidate(SYNTHETIC_CANDIDATES[4])
        m_chris = match_candidate_to_client_jobs(chris)
        clients = {m["client"] for m in m_chris["matches"]}
        self.assertNotIn("Anthropic", clients)
        self.assertIn("OpenAI", clients)

    def test_personal_email_safety_and_sellbird_csv_export(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            out_dir = pathlib.Path(tmp) / "campaigns"
            res = segment_candidates(
                SYNTHETIC_CANDIDATES,
                personal_only=True,
                min_score=55,
                out_dir=out_dir,
            )
            # Taylor (work-email-only) must NOT be exported in personal_only mode.
            for rows in res["role_campaigns"].values():
                for row in rows:
                    self.assertNotEqual(row["full_name"], "Taylor WorkOnly")
                    self.assertEqual(row["safe_channel"], "personal_email")
                    self.assertNotIn("!", row["draft_body"])
                    self.assertNotIn("—", row["draft_body"])
                    self.assertEqual(row["draft_subject"], row["draft_subject"].lower())

            # Verify exported CSV files have Sellbird-importable email/name/title/company columns.
            self.assertGreater(len(res["summary"]["exported_csv_files"]), 0)
            sample_csv = pathlib.Path(res["summary"]["exported_csv_files"][0])
            with sample_csv.open(encoding="utf-8", newline="") as fh:
                reader = csv.DictReader(fh)
                self.assertIn("email", reader.fieldnames or [])
                self.assertIn("client_role", reader.fieldnames or [])
                self.assertIn("draft_body", reader.fieldnames or [])

    def test_recruiting_yaml_keeps_approval_on(self) -> None:
        yml = render_recruiting_yaml("Gimlet Labs")
        self.assertIn("require_approval: true", yml)
        self.assertIn("Gimlet Labs", yml)
        self.assertIn("prompts/writer_recruiting.md", yml)


if __name__ == "__main__":
    unittest.main()
