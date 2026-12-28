"""Nerd Talent 12-Client x 14-Job-Family Open Role Catalog for Sellbird.

Pure Python standard library registry mapping:
- 14 technical, research, hardware, product, GTM, and FDE job families
- 12 target AI, inference, silicon, and frontier lab clients with public ATS URLs
  and concrete client job postings for segmented recruiting outreach.

Zero personal data or real candidate records live here.
"""

from __future__ import annotations

from typing import Any

JOB_FAMILIES: dict[str, dict[str, Any]] = {
    "ml_compilers": {
        "label": "ML Compilers",
        "title_keywords": [
            "compiler", "mlir", "llvm", "triton", "xla", "tvm", "codegen", "graph compiler",
            "tensor compiler", "ai compiler", "lowering",
        ],
        "skill_keywords": [
            "mlir", "llvm", "triton", "xla", "tvm", "openxla", "torch.compile", "inductor",
            "compiler", "c++", "cuda", "codegen", "ir", "tt-mlir",
        ],
        "pitch_angle": "clean-slate AI compiler passes and hardware utilization",
    },
    "inference": {
        "label": "Inference Systems",
        "title_keywords": [
            "inference", "serving", "model serving", "llm runtime", "inference engine",
            "inference platform", "inference performance", "ml systems",
        ],
        "skill_keywords": [
            "vllm", "tensorrt", "tensorrt-llm", "sglang", "kv cache", "quantization",
            "fp8", "speculative decoding", "inference", "model serving", "triton inference",
            "onnx", "cuda", "pytorch",
        ],
        "pitch_angle": "ultra-low-latency model serving and token throughput optimization",
    },
    "distributed_systems": {
        "label": "Distributed Systems",
        "title_keywords": [
            "distributed systems", "distributed", "storage systems", "core platform",
            "systems engineer", "cluster", "scheduler", "orchestration", "runtime",
        ],
        "skill_keywords": [
            "distributed systems", "ray", "nccl", "kubernetes", "rust", "go", "c++",
            "raft", "etcd", "sharding", "scheduling", "storage", "grpc", "linux",
        ],
        "pitch_angle": "large-scale multi-node scheduling, isolation, and distributed runtime",
    },
    "infrastructure": {
        "label": "AI & Cloud Infrastructure",
        "title_keywords": [
            "infrastructure", "infra", "platform engineer", "fleet", "reliability",
            "sre", "site reliability", "mlops", "cloud infrastructure", "compute platform",
        ],
        "skill_keywords": [
            "kubernetes", "docker", "terraform", "slurm", "aws", "gcp", "linux",
            "containers", "observability", "reliability", "fleet", "ci/cd", "go", "python",
        ],
        "pitch_angle": "high-reliability GPU fleet and production AI cloud infrastructure",
    },
    "gpu_performance": {
        "label": "GPU Performance & Kernels",
        "title_keywords": [
            "gpu", "kernel", "cuda", "performance engineer", "low-level", "accelerator",
            "kernels", "hpc", "high performance computing",
        ],
        "skill_keywords": [
            "cuda", "cutlass", "ptx", "triton", "flashattention", "rocm", "nsight",
            "gpu", "kernels", "c++", "simd", "hpc", "nccl", "opencl",
        ],
        "pitch_angle": "custom GPU kernels, memory bandwidth, and peak FLOPs efficiency",
    },
    "network_engineering": {
        "label": "Network Engineering",
        "title_keywords": [
            "network engineer", "networking", "fabric", "rdma", "infiniband",
            "datacenter network", "neteng", "interconnect",
        ],
        "skill_keywords": [
            "infiniband", "roce", "rdma", "bgp", "evpn", "ebpf", "dpdk", "tcp/ip",
            "networking", "switches", "optical", "nccl", "sonic", "linux networking",
        ],
        "pitch_angle": "high-throughput AI cluster fabrics, RDMA, and multi-node networking",
    },
    "hardware_silicon": {
        "label": "Hardware & Silicon Engineering",
        "title_keywords": [
            "silicon", "asic", "rtl", "hardware engineer", "design verification",
            "physical design", "dft", "chip", "microarchitecture", "rack architect",
            "memory architect", "fpga", "soc", "vlsi", "silicon product",
        ],
        "skill_keywords": [
            "asic", "rtl", "systemverilog", "verilog", "uvm", "dft", "physical design",
            "synthesis", "timing closure", "fpga", "soc", "risc-v", "pcie", "hbm",
            "serdes", "silicon", "architecture", "cadence", "synopsys",
        ],
        "pitch_angle": "next-gen AI inference silicon from microarchitecture through tape-out",
    },
    "software_engineering": {
        "label": "Software Engineering",
        "title_keywords": [
            "software engineer", "swe", "backend", "full stack", "full-stack",
            "firmware", "embedded", "developer experience", "product engineer",
            "simulator", "tools engineer", "member of technical staff",
        ],
        "skill_keywords": [
            "python", "typescript", "go", "rust", "c++", "c", "firmware", "react",
            "postgresql", "api", "microservices", "software engineering", "realtime",
            "webrtc", "linux",
        ],
        "pitch_angle": "high-ownership core engineering shipping production AI systems",
    },
    "ai_research": {
        "label": "AI Research & Research Scientists",
        "title_keywords": [
            "research scientist", "research engineer", "ai research", "ml researcher",
            "pretraining", "post-training", "alignment", "reinforcement learning",
            "foundation model", "speech researcher", "voice ml", "applied scientist",
        ],
        "skill_keywords": [
            "pytorch", "reinforcement learning", "rlhf", "pretraining", "post-training",
            "transformers", "diffusion", "speech", "audio", "asr", "tts", "nlp",
            "deep learning", "llm", "research", "multimodal",
        ],
        "pitch_angle": "frontier model training, post-training, and voice/reasoning research",
    },
    "applied_ai": {
        "label": "Applied AI Engineering",
        "title_keywords": [
            "applied ai", "applied ml", "ai engineer", "llm engineer", "ml engineer",
            "machine learning engineer", "agent", "evals",
        ],
        "skill_keywords": [
            "llm", "agents", "evals", "rag", "fine-tuning", "prompt engineering",
            "pytorch", "python", "openai", "anthropic", "machine learning", "voice ai",
        ],
        "pitch_angle": "shipping production LLM agents, eval harnesses, and applied AI workflows",
    },
    "compute": {
        "label": "Compute & Accelerator Systems",
        "title_keywords": [
            "compute", "tpu", "capacity", "training systems", "supercomputing",
            "accelerator", "systems performance", "fleet",
        ],
        "skill_keywords": [
            "tpu", "gpu", "xla", "jax", "cuda", "slurm", "nccl", "distributed training",
            "compute", "capacity", "hardware-software co-design", "pytorch",
        ],
        "pitch_angle": "frontier-scale compute efficiency across GPU and custom accelerator fleets",
    },
    "product": {
        "label": "Product Management & Design",
        "title_keywords": [
            "product manager", "pm", "technical product", "research product",
            "product strategy", "head of product", "vp product", "product designer",
            "staff product",
        ],
        "skill_keywords": [
            "product management", "product strategy", "roadmap", "ai product",
            "developer tools", "enterprise saas", "api", "product design", "analytics",
        ],
        "pitch_angle": "defining category-leading AI platform and developer product roadmaps",
    },
    "gtm": {
        "label": "GTM, Sales & Partnerships",
        "title_keywords": [
            "account executive", "gtm", "go-to-market", "sales", "partnerships",
            "business development", "revenue", "deployment strategist", "head of deployments",
            "head of marketing", "deal strategy", "enterprise sales",
        ],
        "skill_keywords": [
            "enterprise sales", "gtm", "go-to-market", "partnerships", "saas sales",
            "revenue", "account executive", "strategy", "business development", "ai sales",
        ],
        "pitch_angle": "scaling enterprise and AI-native commercial adoption from the ground up",
    },
    "fde": {
        "label": "Forward Deployed Engineer & Solutions",
        "title_keywords": [
            "forward deployed", "fde", "field engineer", "solutions architect",
            "solutions engineer", "deployment strategist", "customer engineer",
            "technical account", "sales engineer",
        ],
        "skill_keywords": [
            "forward deployed", "solutions architecture", "solutions engineering",
            "customer engineering", "python", "apis", "llm", "cloud", "aws", "gcp",
            "evals", "enterprise", "presales",
        ],
        "pitch_angle": "embedding directly with flagship customers to ship production AI systems",
    },
}

CLIENT_CATALOG: list[dict[str, Any]] = [
    {
        "client": "Gimlet Labs",
        "slug": "gimlet-labs",
        "aliases": ["gimlet", "gimlet labs"],
        "ats_url": "https://jobs.ashbyhq.com/gimlet",
        "hq_locations": ["San Francisco, CA", "Santa Clara, CA"],
        "summary": "Heterogeneous AI inference cloud partitioning agent workloads across GPUs and custom accelerators.",
        "roles": [
            {
                "role_id": "gimlet-ml-compilers",
                "title": "Member of Technical Staff - Compiler Engineer",
                "family": "ml_compilers",
                "locations": ["San Francisco, CA"],
                "required_skills": ["mlir", "llvm", "triton", "c++", "compiler"],
                "hook": "building heterogeneous ML compiler pipelines across diverse AI accelerators",
            },
            {
                "role_id": "gimlet-inference",
                "title": "Member of Technical Staff - Inference Systems",
                "family": "inference",
                "locations": ["San Francisco, CA"],
                "required_skills": ["vllm", "inference", "kv cache", "cuda", "python", "c++"],
                "hook": "serverless AI agent inference and cross-accelerator workload routing",
            },
            {
                "role_id": "gimlet-distributed",
                "title": "Member of Technical Staff - Distributed Systems",
                "family": "distributed_systems",
                "locations": ["San Francisco, CA"],
                "required_skills": ["distributed systems", "rust", "go", "c++", "scheduling"],
                "hook": "distributed workload partitioning and low-latency cluster orchestration",
            },
            {
                "role_id": "gimlet-infra",
                "title": "Member of Technical Staff - Infrastructure",
                "family": "infrastructure",
                "locations": ["San Francisco, CA"],
                "required_skills": ["kubernetes", "linux", "containers", "infrastructure", "go"],
                "hook": "core heterogeneous AI cloud infrastructure and production fleet control",
            },
            {
                "role_id": "gimlet-gpu-kernels",
                "title": "Member of Technical Staff - Kernels / GPU Performance",
                "family": "gpu_performance",
                "locations": ["San Francisco, CA"],
                "required_skills": ["cuda", "triton", "cutlass", "kernels", "gpu", "c++"],
                "hook": "custom GPU kernels and hardware-level inference performance",
            },
            {
                "role_id": "gimlet-network",
                "title": "Network Engineer",
                "family": "network_engineering",
                "locations": ["San Francisco, CA", "Santa Clara, CA"],
                "required_skills": ["infiniband", "roce", "rdma", "bgp", "networking", "linux"],
                "hook": "high-speed AI data-center fabrics and multi-node interconnect engineering",
            },
        ],
    },
    {
        "client": "Normal Computing",
        "slug": "normal-computing",
        "aliases": ["normal computing", "normal computing corporation"],
        "ats_url": "https://jobs.ashbyhq.com/NormalComputing",
        "hq_locations": ["New York, NY", "Mountain View, CA", "San Francisco, CA"],
        "summary": "AI inference hardware, compute-in-memory silicon, rack-scale systems, and full compiler/firmware stack.",
        "roles": [
            {
                "role_id": "normal-asic-rtl",
                "title": "ASIC Architect / RTL Design Engineer (AI Chip Microarchitecture)",
                "family": "hardware_silicon",
                "locations": ["Mountain View, CA", "New York, NY", "San Francisco, CA"],
                "required_skills": ["asic", "rtl", "systemverilog", "architecture", "silicon"],
                "hook": "ground-up AI inference silicon microarchitecture and rack-scale systems",
            },
            {
                "role_id": "normal-dv-pd-dft",
                "title": "Hardware Engineer - Design Verification / Physical Design / DFT",
                "family": "hardware_silicon",
                "locations": ["Mountain View, CA", "New York, NY", "San Francisco, CA"],
                "required_skills": ["uvm", "systemverilog", "dft", "physical design", "silicon"],
                "hook": "taking custom AI inference ASICs from verification and DFT through tape-out",
            },
            {
                "role_id": "normal-silicon-product",
                "title": "Head of Silicon Product Engineering / Systems & Rack Architect",
                "family": "hardware_silicon",
                "locations": ["Mountain View, CA", "San Francisco, CA"],
                "required_skills": ["silicon", "soc", "pcie", "hbm", "architecture"],
                "hook": "leading NPI-to-production silicon product engineering and rack architecture",
            },
            {
                "role_id": "normal-compiler-sw",
                "title": "Frontend Compiler Engineer for AI Models",
                "family": "ml_compilers",
                "locations": ["New York, NY", "Mountain View, CA", "San Francisco, CA"],
                "required_skills": ["mlir", "llvm", "pytorch", "compiler", "c++", "python"],
                "hook": "building the AI model compiler frontend targeting custom inference silicon",
            },
            {
                "role_id": "normal-firmware-sim",
                "title": "Senior Firmware Engineer / Simulator & Debug Tools Lead",
                "family": "software_engineering",
                "locations": ["New York, NY", "Mountain View, CA", "San Francisco, CA"],
                "required_skills": ["firmware", "c++", "c", "linux", "embedded", "python"],
                "hook": "co-designing firmware, hardware simulators, and bring-up tooling",
            },
        ],
    },
    {
        "client": "EliseAI",
        "slug": "eliseai",
        "aliases": ["eliseai", "elise ai", "meetelise"],
        "ats_url": "https://eliseai.com/careers",
        "hq_locations": ["New York, NY", "San Francisco, CA"],
        "summary": "Unicorn vertical AI platform automating housing and healthcare operations with realtime voice & conversational agents.",
        "roles": [
            {
                "role_id": "elise-research-scientist",
                "title": "Research Scientist - Voice & Conversational AI",
                "family": "ai_research",
                "locations": ["New York, NY", "San Francisco, CA"],
                "required_skills": ["speech", "audio", "asr", "tts", "llm", "pytorch", "research"],
                "hook": "production voice and conversational AI research deployed across millions of calls",
            },
            {
                "role_id": "elise-swe",
                "title": "Senior / Staff Software Engineer - Voice & Realtime Systems",
                "family": "software_engineering",
                "locations": ["New York, NY", "San Francisco, CA"],
                "required_skills": ["python", "typescript", "webrtc", "realtime", "backend", "api"],
                "hook": "high-velocity engineering shipping realtime AI workflows in housing and healthcare",
            },
            {
                "role_id": "elise-product",
                "title": "Product Manager / Director, Product Strategy & Operations",
                "family": "product",
                "locations": ["New York, NY", "San Francisco, CA"],
                "required_skills": ["product management", "product strategy", "ai product", "enterprise saas"],
                "hook": "owning new vertical AI product launches at unicorn scale",
            },
            {
                "role_id": "elise-gtm",
                "title": "GTM Strategy & Operations / Enterprise Account Executive",
                "family": "gtm",
                "locations": ["New York, NY", "San Francisco, CA"],
                "required_skills": ["gtm", "enterprise sales", "go-to-market", "strategy", "saas sales"],
                "hook": "scaling vertical AI enterprise GTM across housing and healthcare",
            },
            {
                "role_id": "elise-fde",
                "title": "Forward Deployed Engineer - Healthcare & Housing AI",
                "family": "fde",
                "locations": ["New York, NY", "San Francisco, CA"],
                "required_skills": ["forward deployed", "python", "llm", "apis", "solutions engineering"],
                "hook": "deploying production voice and workflow AI directly with flagship enterprise accounts",
            },
        ],
    },
    {
        "client": "David AI",
        "slug": "david-ai",
        "aliases": ["david ai", "davidai"],
        "ats_url": "https://jobs.ashbyhq.com/david-ai",
        "hq_locations": ["San Francisco, CA", "New York, NY"],
        "summary": "Voice and audio AI data, evaluation, and model platform powering leading frontier AI labs.",
        "roles": [
            {
                "role_id": "david-fde-evals",
                "title": "Forward Deployed Engineer (Evals / Production)",
                "family": "fde",
                "locations": ["San Francisco, CA", "New York, NY"],
                "required_skills": ["forward deployed", "evals", "python", "llm", "audio", "apis"],
                "hook": "embedding with top frontier AI labs on audio AI evaluations and production rollouts",
            },
            {
                "role_id": "david-research",
                "title": "Research Scientist / Research Engineer (Audio & Speech ML)",
                "family": "ai_research",
                "locations": ["San Francisco, CA"],
                "required_skills": ["speech", "audio", "pytorch", "deep learning", "research", "ml"],
                "hook": "advancing voice and multimodal audio models at the frontier",
            },
            {
                "role_id": "david-swe-product",
                "title": "Software Engineer, Product",
                "family": "software_engineering",
                "locations": ["San Francisco, CA", "New York, NY"],
                "required_skills": ["python", "typescript", "react", "backend", "api"],
                "hook": "building core product platforms for high-scale voice AI datasets and evals",
            },
            {
                "role_id": "david-product",
                "title": "Technical Product Manager / Research Product Manager",
                "family": "product",
                "locations": ["San Francisco, CA"],
                "required_skills": ["product management", "ai product", "roadmap", "research"],
                "hook": "shaping research and production audio AI products for frontier lab partners",
            },
            {
                "role_id": "david-gtm",
                "title": "Deployment Strategist / Head of Deployments",
                "family": "gtm",
                "locations": ["San Francisco, CA", "New York, NY"],
                "required_skills": ["gtm", "deployment", "enterprise sales", "partnerships", "ai"],
                "hook": "leading customer deployments and strategic commercial expansion in voice AI",
            },
        ],
    },
    {
        "client": "OpenAI",
        "slug": "openai",
        "aliases": ["openai"],
        "ats_url": "https://openai.com/careers",
        "hq_locations": ["San Francisco, CA", "New York, NY", "Seattle, WA"],
        "summary": "Frontier AI research lab building reasoning models, ChatGPT, API platform, and hyperscale compute.",
        "roles": [
            {
                "role_id": "openai-research",
                "title": "Research Scientist / Research Engineer",
                "family": "ai_research",
                "locations": ["San Francisco, CA", "New York, NY"],
                "required_skills": ["pretraining", "post-training", "reinforcement learning", "pytorch", "llm"],
                "hook": "frontier pretraining, reasoning RL, and multimodal model research",
            },
            {
                "role_id": "openai-applied-ai",
                "title": "Applied AI Engineer",
                "family": "applied_ai",
                "locations": ["San Francisco, CA", "New York, NY"],
                "required_skills": ["llm", "agents", "evals", "python", "fine-tuning"],
                "hook": "turning frontier reasoning models into flagship applied AI products",
            },
            {
                "role_id": "openai-compute",
                "title": "Compute Systems / ML Compilers & Kernel Engineer",
                "family": "compute",
                "locations": ["San Francisco, CA", "Seattle, WA"],
                "required_skills": ["cuda", "triton", "tpu", "mlir", "nccl", "c++", "gpu"],
                "hook": "pushing frontier training and inference efficiency across massive GPU/TPU fleets",
            },
            {
                "role_id": "openai-infra",
                "title": "Infrastructure & Distributed Systems Engineer",
                "family": "infrastructure",
                "locations": ["San Francisco, CA", "Seattle, WA", "New York, NY"],
                "required_skills": ["distributed systems", "kubernetes", "rust", "go", "inference", "linux"],
                "hook": "operating some of the largest AI training and serving clusters in the world",
            },
            {
                "role_id": "openai-product",
                "title": "Product Manager - Platform / Enterprise / Models",
                "family": "product",
                "locations": ["San Francisco, CA", "New York, NY"],
                "required_skills": ["product management", "ai product", "developer tools", "enterprise saas"],
                "hook": "leading high-leverage product launches across frontier APIs and enterprise AI",
            },
            {
                "role_id": "openai-fde",
                "title": "Forward Deployed Engineer - Strategic Enterprise",
                "family": "fde",
                "locations": ["San Francisco, CA", "New York, NY"],
                "required_skills": ["forward deployed", "python", "llm", "agents", "solutions architecture"],
                "hook": "partnering directly with Fortune 500 engineering leaders on production AI systems",
            },
        ],
    },
    {
        "client": "Anthropic",
        "slug": "anthropic",
        "aliases": ["anthropic"],
        "ats_url": "https://boards.greenhouse.io/anthropic",
        "hq_locations": ["San Francisco, CA", "New York, NY", "Seattle, WA"],
        "summary": "AI safety and research company building Claude, developer coding agents, and frontier compute systems.",
        "roles": [
            {
                "role_id": "anthropic-research",
                "title": "Research Scientist / Research Engineer (Alignment, RL & Pretraining)",
                "family": "ai_research",
                "locations": ["San Francisco, CA", "New York, NY"],
                "required_skills": ["alignment", "reinforcement learning", "pretraining", "pytorch", "llm"],
                "hook": "frontier model research, interpretability, and RL post-training on Claude",
            },
            {
                "role_id": "anthropic-applied-ai",
                "title": "Applied AI Engineer",
                "family": "applied_ai",
                "locations": ["San Francisco, CA", "New York, NY"],
                "required_skills": ["llm", "agents", "evals", "python", "prompt engineering"],
                "hook": "building high-reliability Claude agent workflows and enterprise evaluations",
            },
            {
                "role_id": "anthropic-compute",
                "title": "Compute & Performance Systems Engineer (Kernels / Accelerators)",
                "family": "compute",
                "locations": ["San Francisco, CA", "Seattle, WA"],
                "required_skills": ["cuda", "tpu", "jax", "triton", "c++", "kernels"],
                "hook": "co-designing kernels and training/inference performance across GPU, TPU, and Trainium",
            },
            {
                "role_id": "anthropic-infra",
                "title": "Infrastructure & Inference Systems Engineer",
                "family": "infrastructure",
                "locations": ["San Francisco, CA", "Seattle, WA", "New York, NY"],
                "required_skills": ["distributed systems", "kubernetes", "inference", "python", "rust"],
                "hook": "scaling low-latency Claude serving and mission-critical training infrastructure",
            },
            {
                "role_id": "anthropic-product",
                "title": "Product Manager - Claude & Developer Platform",
                "family": "product",
                "locations": ["San Francisco, CA", "New York, NY"],
                "required_skills": ["product management", "developer tools", "ai product", "api"],
                "hook": "owning flagship developer platform and coding-agent products",
            },
            {
                "role_id": "anthropic-fde",
                "title": "Forward Deployed Engineer - Applied AI",
                "family": "fde",
                "locations": ["San Francisco, CA", "New York, NY"],
                "required_skills": ["forward deployed", "python", "llm", "agents", "enterprise"],
                "hook": "embedding with strategic enterprise teams to deploy production Claude agents",
            },
        ],
    },
    {
        "client": "Together AI",
        "slug": "together-ai",
        "aliases": ["together ai", "together.ai", "together computer"],
        "ats_url": "https://job-boards.greenhouse.io/togetherai",
        "hq_locations": ["San Francisco, CA"],
        "summary": "AI Native Cloud for open-source and custom model inference, FlashAttention/kernel research, and distributed training.",
        "roles": [
            {
                "role_id": "together-gpu-compilers",
                "title": "GPU Kernel & ML Compiler Engineer",
                "family": "gpu_performance",
                "locations": ["San Francisco, CA"],
                "required_skills": ["cuda", "flashattention", "cutlass", "triton", "c++", "kernels"],
                "hook": "pushing state-of-the-art attention kernels and quantization speedups on Together Cloud",
            },
            {
                "role_id": "together-inference",
                "title": "Staff Inference Systems Engineer",
                "family": "inference",
                "locations": ["San Francisco, CA"],
                "required_skills": ["inference", "vllm", "speculative decoding", "kv cache", "cuda", "c++"],
                "hook": "scaling speculative decoding and high-throughput LLM serving engines",
            },
            {
                "role_id": "together-infra",
                "title": "Distributed Systems & Cloud Infrastructure Engineer",
                "family": "distributed_systems",
                "locations": ["San Francisco, CA"],
                "required_skills": ["distributed systems", "kubernetes", "slurm", "nccl", "go", "rust"],
                "hook": "building multi-thousand-GPU training and inference cloud orchestration",
            },
            {
                "role_id": "together-fde",
                "title": "Forward Deployed Engineer (Strategic Inference / Applied AI)",
                "family": "fde",
                "locations": ["San Francisco, CA", "New York, NY"],
                "required_skills": ["forward deployed", "inference", "llm", "python", "fine-tuning"],
                "hook": "partnering with high-growth AI startups on custom inference and post-training",
            },
        ],
    },
    {
        "client": "Fireworks AI",
        "slug": "fireworks-ai",
        "aliases": ["fireworks ai", "fireworks"],
        "ats_url": "https://jobs.ashbyhq.com/fireworks",
        "hq_locations": ["San Mateo, CA", "San Francisco, CA", "New York, NY"],
        "summary": "High-speed generative AI inference and fine-tuning platform past $300M+ ARR powering Cursor, Vercel, and enterprise AI.",
        "roles": [
            {
                "role_id": "fireworks-inference",
                "title": "Member of Technical Staff - Inference Engine & GPU Performance",
                "family": "inference",
                "locations": ["San Mateo, CA", "San Francisco, CA"],
                "required_skills": ["cuda", "inference", "quantization", "vllm", "tensorrt", "c++"],
                "hook": "building the fastest production LLM inference engine at $300M+ ARR scale",
            },
            {
                "role_id": "fireworks-infra",
                "title": "Member of Technical Staff - LLM Infrastructure & Reliability",
                "family": "infrastructure",
                "locations": ["San Mateo, CA", "San Francisco, CA"],
                "required_skills": ["distributed systems", "kubernetes", "infrastructure", "reliability", "go"],
                "hook": "owning global GPU serving reliability and control-plane infrastructure",
            },
            {
                "role_id": "fireworks-fde",
                "title": "AI Field Engineer / AI Deployment Strategist",
                "family": "fde",
                "locations": ["San Mateo, CA", "San Francisco, CA", "New York, NY"],
                "required_skills": ["forward deployed", "solutions engineering", "llm", "inference", "python"],
                "hook": "serving as technical lead for flagship GenAI-native and enterprise accounts",
            },
            {
                "role_id": "fireworks-gtm",
                "title": "Account Executive (AI Native Team) / Partnerships Lead",
                "family": "gtm",
                "locations": ["San Francisco, CA", "New York, NY"],
                "required_skills": ["enterprise sales", "account executive", "gtm", "partnerships", "ai"],
                "hook": "driving commercial adoption across top AI-native startups and cloud ecosystems",
            },
        ],
    },
    {
        "client": "Baseten",
        "slug": "baseten",
        "aliases": ["baseten"],
        "ats_url": "https://jobs.ashbyhq.com/baseten",
        "hq_locations": ["San Francisco, CA", "New York, NY", "Seattle, WA"],
        "summary": "Unified AI inference, training, and agent execution platform with 100+ open roles across EPD, Agent Infra, and FDE.",
        "roles": [
            {
                "role_id": "baseten-inference",
                "title": "Software Engineer - Inference Platform",
                "family": "inference",
                "locations": ["San Francisco, CA", "New York, NY"],
                "required_skills": ["inference", "tensorrt", "vllm", "python", "cuda", "kubernetes"],
                "hook": "scaling multi-cloud model inference and latency-critical serving pipelines",
            },
            {
                "role_id": "baseten-agent-infra",
                "title": "Software Engineer - Compute, Isolation & Core Platform (Agent Infra)",
                "family": "distributed_systems",
                "locations": ["San Francisco, CA"],
                "required_skills": ["distributed systems", "containers", "rust", "go", "linux", "storage"],
                "hook": "architecting sandboxed compute, storage, and core platform for AI agents",
            },
            {
                "role_id": "baseten-networking",
                "title": "Software Engineer - Networking (Agent Infra) / Fleet Systems",
                "family": "network_engineering",
                "locations": ["San Francisco, CA"],
                "required_skills": ["networking", "ebpf", "linux", "distributed systems", "fleet"],
                "hook": "building high-performance agent networking and GPU fleet infrastructure",
            },
            {
                "role_id": "baseten-fde",
                "title": "Software Engineer / EM - Forward Deployed Engineering & Solutions Architect",
                "family": "fde",
                "locations": ["San Francisco, CA", "New York, NY"],
                "required_skills": ["forward deployed", "solutions architecture", "llm", "python", "inference"],
                "hook": "leading LLM production deployments for high-scale AI customers",
            },
            {
                "role_id": "baseten-gtm",
                "title": "Account Executive / Sales Manager - AI Native & Strategic",
                "family": "gtm",
                "locations": ["San Francisco, CA", "New York, NY"],
                "required_skills": ["account executive", "enterprise sales", "gtm", "sales", "ai"],
                "hook": "closing strategic AI-native infrastructure accounts across SF and NYC",
            },
        ],
    },
    {
        "client": "Modal",
        "slug": "modal",
        "aliases": ["modal", "modal labs"],
        "ats_url": "https://jobs.ashbyhq.com/modal",
        "hq_locations": ["New York, NY", "San Francisco, CA"],
        "summary": "Serverless cloud runtime for AI, inference, sandboxes, and data workloads built in Rust and Python.",
        "roles": [
            {
                "role_id": "modal-inference-runtime",
                "title": "Member of Technical Staff - Inference Runtime",
                "family": "inference",
                "locations": ["New York, NY", "San Francisco, CA"],
                "required_skills": ["inference", "rust", "python", "vllm", "cuda", "containers"],
                "hook": "building sub-second cold-start GPU inference runtimes",
            },
            {
                "role_id": "modal-distributed",
                "title": "Member of Technical Staff - Distributed Systems & Container Runtime",
                "family": "distributed_systems",
                "locations": ["New York, NY", "San Francisco, CA"],
                "required_skills": ["rust", "distributed systems", "linux", "containers", "scheduling"],
                "hook": "re-architecting cloud compute scheduling, custom filesystems, and container runtimes in Rust",
            },
            {
                "role_id": "modal-applied-ai",
                "title": "Applied AI Engineer",
                "family": "applied_ai",
                "locations": ["New York, NY", "San Francisco, CA"],
                "required_skills": ["llm", "agents", "python", "evals", "inference"],
                "hook": "building production AI agent execution and inference blueprints on Modal",
            },
            {
                "role_id": "modal-fde-gtm",
                "title": "Forward Deployed / Solutions Engineer & Enterprise GTM",
                "family": "fde",
                "locations": ["New York, NY", "San Francisco, CA"],
                "required_skills": ["solutions engineering", "forward deployed", "python", "cloud", "gtm"],
                "hook": "driving enterprise adoption of serverless GPU infrastructure",
            },
        ],
    },
    {
        "client": "Tenstorrent",
        "slug": "tenstorrent",
        "aliases": ["tenstorrent"],
        "ats_url": "https://tenstorrent.com/en/careers",
        "hq_locations": ["Santa Clara, CA", "Austin, TX", "Toronto, ON"],
        "summary": "Open AI hardware and RISC-V silicon company led by Jim Keller building scalable accelerators and TT-MLIR/TT-Metal stack.",
        "roles": [
            {
                "role_id": "tenstorrent-silicon",
                "title": "ASIC / RISC-V Architect, RTL, DV & Physical Design Engineer",
                "family": "hardware_silicon",
                "locations": ["Santa Clara, CA", "Austin, TX", "San Jose, CA"],
                "required_skills": ["asic", "rtl", "risc-v", "systemverilog", "uvm", "physical design"],
                "hook": "designing open RISC-V CPUs and next-gen AI accelerator silicon",
            },
            {
                "role_id": "tenstorrent-compilers",
                "title": "ML Compiler Engineer (TT-MLIR / TT-Forge)",
                "family": "ml_compilers",
                "locations": ["Santa Clara, CA", "Austin, TX", "San Jose, CA"],
                "required_skills": ["mlir", "llvm", "compiler", "c++", "pytorch", "xla"],
                "hook": "building open-source MLIR compiler infrastructure for Tenstorrent accelerators",
            },
            {
                "role_id": "tenstorrent-kernels",
                "title": "GPU / Accelerator Kernel & TT-Metal Performance Engineer",
                "family": "gpu_performance",
                "locations": ["Santa Clara, CA", "Austin, TX"],
                "required_skills": ["c++", "cuda", "kernels", "simd", "performance", "gpu"],
                "hook": "writing bare-metal AI compute kernels and low-level accelerator optimizations",
            },
            {
                "role_id": "tenstorrent-sw-fw",
                "title": "Systems Software & Firmware Engineer",
                "family": "software_engineering",
                "locations": ["Santa Clara, CA", "Austin, TX"],
                "required_skills": ["c++", "c", "firmware", "linux", "pcie", "embedded"],
                "hook": "owning accelerator bring-up, firmware, and runtime drivers",
            },
        ],
    },
    {
        "client": "Tensordyne",
        "slug": "tensordyne",
        "aliases": ["tensordyne"],
        "ats_url": "https://job-boards.greenhouse.io/tensordyne",
        "hq_locations": ["San Francisco, CA", "Santa Clara, CA", "Munich, DE"],
        "summary": "Custom low-power generative AI inference silicon (Napier) with clean-slate backend compiler and performance software stack.",
        "roles": [
            {
                "role_id": "tensordyne-compiler",
                "title": "Sr. Compiler Engineer (Napier Inference Silicon)",
                "family": "ml_compilers",
                "locations": ["San Francisco, CA", "Santa Clara, CA", "Munich, DE"],
                "required_skills": ["mlir", "llvm", "compiler", "c++", "codegen", "triton"],
                "hook": "building a clean-slate backend compiler targeting Napier inference silicon",
            },
            {
                "role_id": "tensordyne-inference-perf",
                "title": "Senior Software Engineer, Inference Performance",
                "family": "inference",
                "locations": ["San Francisco, CA", "Santa Clara, CA", "Munich, DE"],
                "required_skills": ["inference", "llm", "c++", "python", "pytorch", "quantization"],
                "hook": "optimizing end-to-end LLM and multimodal inference utilization on custom silicon",
            },
            {
                "role_id": "tensordyne-silicon",
                "title": "Silicon & Inference Hardware Architect / RTL Engineer",
                "family": "hardware_silicon",
                "locations": ["Santa Clara, CA", "San Francisco, CA"],
                "required_skills": ["asic", "rtl", "systemverilog", "silicon", "architecture", "hbm"],
                "hook": "architecting high-efficiency, low-power AI inference silicon",
            },
        ],
    },
]


def get_catalog(client_filter: str = "", family_filter: str = "") -> dict[str, Any]:
    """Return filtered 12-client x 14-job-family catalog."""
    cf = client_filter.strip().lower()
    ff = family_filter.strip().lower()
    clients = []
    total_roles = 0
    for c in CLIENT_CATALOG:
        if cf and cf not in c["client"].lower() and cf not in c["slug"].lower():
            continue
        roles = [
            r for r in c["roles"]
            if not ff or ff == r["family"] or ff in JOB_FAMILIES[r["family"]]["label"].lower()
        ]
        if not roles:
            continue
        total_roles += len(roles)
        clients.append({**c, "roles": roles})
    return {
        "client_count": len(clients),
        "role_count": total_roles,
        "job_families": JOB_FAMILIES,
        "clients": clients,
    }
