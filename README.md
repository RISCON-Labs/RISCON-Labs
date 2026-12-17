# RISCON Labs

Independent multi-domain AI audit, vulnerability research, and software verification.

**Premise:** *One human audits one ASI. What leads is existence, not capability.*  
**Name:** **RISCON** = **R**esearch · **I**ntuition · **S**uperintelligence · **C**o-evolution · **O**rchestration · **N**-of-1 Audit  
**Operator:** RISCON Co., Ltd. (Busan, Republic of Korea) · **Founder & Research Director:** Byung Chul (Alex) Lee  
**Evidence Hub:** [risconlabs.com/evidence](https://risconlabs.com/evidence) · **Portal:** [risconlabs.com](https://risconlabs.com) · **LinkedIn:** [linkedin.com/in/byungchullee](https://www.linkedin.com/in/byungchullee/) · **HackerOne:** [hackerone.com/riscon-labs](https://hackerone.com/riscon-labs)

---

## Public Vulnerability Disclosure

| Identifier | Target | Severity | Attribution | Fix | Primary Record |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **CVE-2026-151186** | `doobidoo/mcp-memory-service` (store confinement bypass) | CVSS 3.1 / 4.0 **7.1 High** | Finder: `RISCON Labs (RISCON-Labs)` · CNA: VulnCheck | `v12.11.0` | [GHSA-989p-hfjf-q97q](https://github.com/doobidoo/mcp-memory-service/security/advisories/GHSA-989p-hfjf-q97q) |

---

## Featured Public Repositories (6 Pinned)

Every repository listed below is public, inspectable, and carries explicit scope and limitations in its own README.

| Repository | Function (Track) | Verifiable Artifact & Check | Status & Scope |
| :--- | :--- | :--- | :--- |
| **[`vericull`](https://github.com/RISCON-Labs/vericull)** | Deterministic Security Evidence Gate (`Vericull`) | C++17/C11, Python, and JS engines with VCSF-36 classification, SARIF gating, 159 CBMC properties, 7 Z3 theorems, and Ed25519 signed receipts | `v5.0.1` · `MIT OR Apache-2.0` · Dry-lab verification core (not externally accredited) |
| **[`pq-verify`](https://github.com/RISCON-Labs/pq-verify)** | Independent FIPS 203 / 204 / 205 Verifiers (`Vericull / PQC`) | Dual clean-room ISO C11 and pure Go verifiers tested against **2,103 NIST ACVP vectors** (`ML-KEM`, `ML-DSA`, `SLH-DSA`), CBMC bounded model checking, and **35 Lean 4.36.0 theorems** (`0 sorryAx`) in CI | Public CI · No third-party external cryptographic audit yet |
| **[`pqc-inventory`](https://github.com/RISCON-Labs/pqc-inventory)** | Post-Quantum Asset Inventory & CycloneDX 1.6 CBOM (`Vericull / PQC`) | Fail-closed cryptographic scanner emitting CycloneDX v1.6 CBOMs; strictly blocks reading private keys, `.env`, and process memory | Public CI · Static/runtime inspection tool |
| **[`tls-pq-probe`](https://github.com/RISCON-Labs/tls-pq-probe)** | TLS 1.3 Hybrid PQ Key-Exchange Probe (`Vericull / PQC`) | CLI, SSRF-safe local `/api/probe` server, and web checker for `X25519MLKEM768` and certificate chains (`RFC 10024`) | Public CI · Blocks private/loopback/reserved IP ranges |
| **[`wstiger-cpp-kernels-public`](https://github.com/RISCON-Labs/wstiger-cpp-kernels-public)** | Quantitative Finance C++20 Numerical Kernels (`WSTiger`) | Header-only Core 21 (columnar SIMD scan), Core 22 (adjoint AD), and Core 24 (sparse LDLT / ADMM QP) with ~11,200 lines of tests incl. 9,917 lines of negative controls (GCC, Clang, AppleClang, ASan/UBSan/TSan CI) | `MIT OR Apache-2.0` · Refuses `-ffast-math`; Core 23 excluded |
| **[`iatheon-verified-errors`](https://github.com/RISCON-Labs/iatheon-verified-errors)** | Source-Linked AI Oncology Summary Error Dataset (`IATHEON`) | **545 judged statements** with **492 confirmed errors** (12 fatal, 181 major, 196 minor), each linked to stored PubMed abstracts or ClinicalTrials.gov snapshots and cross-checked by a separate model family | `CC BY 4.0` · Non-commercial research dataset; not physician-reviewed clinical guidance |

### Additional Public Repositories (CI Green)

- **[`nodalis-public`](https://github.com/RISCON-Labs/nodalis-public)** (`Aeolipile`): Clean-room C++17 AC-OPF solver (`nodalis_v3`), independent KKT verifier, and PGLib-OPF v23.07 unseen 36-case holdout reproduction pack (`35/36` certified at `<= 1e-8`, `0` false convergence vs `Ipopt` `33/36` DC-warm / `32/36` flat; `MIT OR Apache-2.0`). *Limitation: single-period local KKT AC-OPF, open-source baselines only.*
- **[`cv-gemv-public`](https://github.com/RISCON-Labs/cv-gemv-public)** (`Corvel`): Clean-room SystemVerilog RTL (`core_r18`, `core_r18_g32sh`, `nvfp4`/`mxfp4`/`int4` baselines), C11/Node.js/Python bit-exact reference models, Verilator lint, and CBMC harness (`MIT OR Apache-2.0`). *Limitation: SOTA status is `not_met` (pre-lock); research PDKs (`ASAP7`/`Nangate45`) and compute-core energy only.*
- **[`simul-eval`](https://github.com/RISCON-Labs/simul-eval)** (`SIMUL`): Stage-1 verification pack and lexical leak screener for synthetic organizational decision benchmarks (schema, 100-card sample, 15-person roster). *Limitation: published stage-1 cards require leak scrubbing before blind judged runs; no model leaderboard scores are published here.*

---

## Verification & Contact

- **Canonical Evidence Index:** [https://risconlabs.com/evidence](https://risconlabs.com/evidence)
- **General Inquiries:** `hello@risconlabs.com` (AI assistant replies first; every message is read by a human)
- **Privacy & Data Inquiries:** `cpo@risconlabs.com` (human-only)
