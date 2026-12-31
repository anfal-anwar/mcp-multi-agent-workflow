# MCP Multi-Agent Workflow Architecture (Sanitized Showcase)

A **sanitized reference architecture** demonstrating a **5-level multi-agent AI workflow system** built around the **Model Context Protocol (MCP)**, deterministic rule gates, automated document generation, structured state synchronization, and strict **human-in-the-loop** governance.

> **Privacy Note:** This repository contains **architecture patterns, generalized rubrics, and sanitized utility scripts only**. All personal profiles, private identifiers, credentials, API tokens, and live external sheet IDs are excluded and injected solely via environment variables at runtime.

---

## System Architecture

```mermaid
flowchart TD
    A["Level 1: Multi-Source Discovery<br/>(Structured APIs, Alerts & Search Tools via MCP)"] --> B["Deterministic 7-Gate Filter<br/>(G1-G7 Hard Rejects + 100-pt Rubric)"]
    B -->|"Score >= 90%"| C["Level 2: Automated Document Pipeline<br/>(Python + LaTeX / PDF Builder + Merge)"]
    B -->|"Score 75-89%"| D["Human Review Queue<br/>(Approval Required Before Action)"]
    C --> E["Level 3: Human-in-the-Loop Execution<br/>(Staged Forms & Final User Review Only)"]
    D --> E
    B --> F["Level 4: State Sync & Snapshot Backup<br/>(Structured Tracker + Local XLSX Snapshot)"]
    C --> F
    E --> F
    G["Level 5: Inbox & Feedback Monitor<br/>(Zero-Send Read Monitoring via MCP/CLI)"] --> B
    G --> F
```

---

## Key Design Principles

1. **Tool Governance via MCP:** Every external capability (search, spreadsheet sync, read-only email monitoring, file handling) is isolated behind explicit read vs. write boundaries.
2. **Deterministic Hard Gates Before LLM Scoring:** Fast, auditable pass/fail rules (`G1–G7` in [`docs/governance_rubric.md`](docs/governance_rubric.md)) reject invalid, duplicate, ineligible, or misaligned inputs *before* scoring or downstream generation.
3. **Human-in-the-Loop Safeguards:** Outbound emails, form submissions, and high-impact mutations are strictly gated for human review—never executed autonomously.
4. **Environment-Driven Secrets & Snapshots:** Local backup and sync scripts read identifiers and workspace paths from environment variables (`TRACKER_SPREADSHEET_ID`, `AGENT_BASE_DIR`), preventing accidental leakage in version control.
5. **Reproducible Document Pipelines:** Automated PDF merging (`scripts/merge_pdfs.py`) supports single-slot upload requirements while preserving clean page order and file-size diagnostics.

---

## Repository Structure

```text
mcp-multi-agent-workflow/
├── docs/
│   └── governance_rubric.md   # Generalized G1-G7 hard gates & 100-pt evaluation rubric
├── scripts/
│   ├── backup_sync.py         # Env-configured spreadsheet export & config snapshot utility
│   └── merge_pdfs.py          # Clean CLI tool to merge multiple PDFs into one upload file
├── requirements.txt
├── .gitignore
├── LICENSE                    # MIT License
└── README.md
```

---

## Quick Start

```bash
pip install -r requirements.txt

# 1. Merge two or more PDFs cleanly
python scripts/merge_pdfs.py --out output/merged.pdf doc1.pdf doc2.pdf

# 2. Export a structured tracker & snapshot local config files (via env vars)
export TRACKER_SPREADSHEET_ID="your-spreadsheet-id"
export AGENT_BASE_DIR="/path/to/your/workspace"
python scripts/backup_sync.py
```

---

## Author

**Muhammed Anfal Anwarudeen** — MSc Energy Engineering, Politecnico di Milano  
LinkedIn: [linkedin.com/in/a-muhd-anfal](https://www.linkedin.com/in/a-muhd-anfal)
