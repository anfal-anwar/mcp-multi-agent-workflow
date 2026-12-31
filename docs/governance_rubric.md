# Governance & Evaluation Rubric (Generalized Framework)

This document illustrates the **deterministic hard-gate + weighted scoring** pattern used to keep multi-agent automation accurate, auditable, and safe from hallucinated or low-value outputs.

---

## 1. Seven Deterministic Hard Gates (Instant Reject)

Every candidate record entering the pipeline must pass **all 7 gates** before scoring or downstream document generation:

| Gate | Purpose | Fail Condition |
| :--- | :--- | :--- |
| **G1 — Valid Source Link** | Confirm verifiable, active primary record | Generic landing page, HTTP 404, closed/inactive state |
| **G2 — Zero Duplicates** | Enforce idempotency against persisted state | Exact URL, record ID, or entity+title already tracked |
| **G3 — Language Compatibility** | Match verified working language constraints | Mandatory fluency outside configured user profile |
| **G4 — Eligibility & Authorization** | Filter explicit policy/access exclusions | Explicit disqualifiers in full text fine print |
| **G5 — Scope & Level Fit** | Match target seniority/complexity band | Out-of-band requirements (e.g., mismatched years/role class) |
| **G6 — Active Window** | Confirm timeliness | Past deadline or explicitly expired record |
| **G7 — Timing & Probability Realism** | Enforce realistic schedule & success odds | Start-date conflict or low-probability structural mismatch |

---

## 2. Weighted 100-Point Scoring Rubric (Applied Only After G1–G7 Pass)

| Dimension | Max Points | Evaluation Basis |
| :--- | :---: | :--- |
| **Realistic Success Probability** | **35** | Alignment of timeline, eligibility friction, and pool competitiveness |
| **Technical & Domain Overlap** | **30** | Verified overlap between requirements and structured profile facts |
| **Timing & Horizon Fit** | **15** | Alignment with target availability window and duration |
| **Lower-Competition Advantage** | **10** | Niche technical match or smaller/high-signal target cohort |
| **Strategic Alignment** | **10** | Direct stepping stone toward long-term target domain |
| **Total** | **100** | Threshold: **≥ 75** to log; **≥ 90** to trigger automated draft generation |

---

## 3. Operational Safety Controls

- **Human Approval Required:** Final submissions, outbound communications, and destructive edits are always paused for human confirmation.
- **No Unverified Claims:** Automated text generation is grounded strictly against a verified structured profile and full fetched source text.
- **Audit Trail:** Every run records per-gate rejection counts, exact source URLs, and self-audit rubric scores (`/10.0`).
