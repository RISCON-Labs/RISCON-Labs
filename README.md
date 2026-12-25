# RISCON Labs

Independent multi-domain AI audit, vulnerability research, and software verification.

**Premise:** *One human audits one ASI. What leads is existence, not capability.*  
**Name:** **RISCON** = **R**esearch · **I**ntuition · **S**uperintelligence · **C**o-evolution · **O**rchestration · **N**-of-1 Audit  
**Operator:** RISCON Co., Ltd. (Busan, Republic of Korea) · **Founder & Research Director:** Byung Chul (Alex) Lee  
**Evidence Hub:** [risconlabs.com/evidence](https://risconlabs.com/evidence) · **Portal:** [risconlabs.com](https://risconlabs.com) · **LinkedIn:** [linkedin.com/in/byungchullee](https://www.linkedin.com/in/byungchullee/) · **HackerOne:** [hackerone.com/riscon-labs](https://hackerone.com/riscon-labs)

---

## Check the results yourself

[![recheck every result](https://github.com/RISCON-Labs/RISCON-Labs/actions/workflows/recheck.yml/badge.svg)](https://github.com/RISCON-Labs/RISCON-Labs/actions/workflows/recheck.yml)

```bash
git clone https://github.com/RISCON-Labs/RISCON-Labs && cd RISCON-Labs
python3 check.py              # list the results
python3 check.py pq-verify    # check one
```

`check.py` needs only Python 3 and git, and tells you if a result needs a compiler or another tool. It clones the public repository, runs the listed command and compares the outcome. GitHub's own machines run every check each week, and the badge shows the latest run.

| Result | Name | What a pass proves |
| :--- | :--- | :--- |
| RISCON Labs is credited as finder of CVE-2026-151186 (CVSS 7.1). | `cve` | **accepted.** The CVE record names RISCON Labs as finder and gives a base score of 7.1. |
| A fix for a reset defect in the ML-DSA signing hardware of KU Leuven COSIC was merged upstream. | `ml-dsa-osh` | **accepted.** GitHub's record of pull request 9 in the KU Leuven COSIC repository says it was merged. |
| The C11 verifier agrees with all 2,103 NIST ACVP vectors for ML-KEM, ML-DSA and SLH-DSA. | `pq-verify` | **rerun.** The C11 engine is built from source and gives the expected answer on every one of the 2,103 NIST vectors. |
| Published Vericull evidence bundles carry a valid publisher signature. | `vericull` | **rerun.** The signature and hashes of one published evidence bundle are verified offline. |
| The integer KKT checker hardware matches its reference on all 319 regression vectors. | `corvel-checker` | **rerun.** The hardware description is simulated on all 319 vectors and each output is compared with the reference. |
| The C11, Node.js and Python reference models of the matrix-vector unit agree bit for bit. | `cv-gemv` | **rerun.** Three independent implementations run on the same inputs and every output bit is compared. |
| Core 22 computes derivatives by adjoint differentiation that agree with exact formulas. | `core22` | **rerun.** The library is built and its derivatives are compared with closed-form answers and with finite differences. The speed comparison is not repeated. |
| The clinical audit gates block unsafe results and let clean ones through. | `galenos` | **rerun.** Eleven prepared cases, nine unsafe and two clean, each get the expected verdict, and 12 synthetic ECG records pass the hospital kit. No patient data is involved. |
| The stage-1 decision-benchmark pack passes its own integrity and leak checks. | `simul-eval` | **rerun.** The pack's checksums, counts and leak screens are run again, with its unit tests. |
| A sample evidence bundle verifies offline, with no call to a RISCON server. | `testied` | **rerun.** One synthetic sample bundle is verified with its signature and hash tree, without network access. |
| Testied verifies batches of Ed25519 signatures faster than ed25519consensus, Go and OpenSSL. | `testied-batch` | **rerun.** All four verifiers run on 7,409 new records and 17 kinds of altered records. The check fails if Testied accepts an altered record, disagrees with a verdict or is not the fastest on every block. The records are new, not those of the sealed test. |
| NODALIS certified 35 of 36 unseen power-network cases within the 60-second limit; the best open baseline certified 33. | `nodalis` | **recompute.** The solver is built and solves two small networks, and the 35 of 36 verdict is computed again from the 144 published run records. |
| Entries in the audit ledger carry time stamps from two outside authorities, DigiCert and Certum. | `sillok` | **rerun.** OpenSSL verifies the time stamps of the published ledger entries, and six altered copies are rejected. The text of the entries stays private. |
| Core 21 bit-unpacking met all 12 cells of its sealed comparison with four open implementations. | `core21` | **recompute.** Bit-unpacking round trips run at every bit width, and the published speed ratios are computed again from the published runs. |
| Of 545 judged statements in AI-written oncology summaries, 492 were confirmed errors. | `iatheon` | **recompute.** Every row is counted again and matched between the two file formats, and all 545 rows link to PubMed or ClinicalTrials.gov. The judgments themselves are not repeated. |
| Core 24 QP v6.12 met all 30 cells of its sealed comparison with no false convergence. | `core24` | **recompute.** Both published graders grade all 30 cells again from the 18 published solver logs and agree with each other. The solvers are not run again. |
| Core 24 QP v6.15 solves 122 of the 138 Maros-Meszaros problems to an absolute 1e-9, with no wrong claim. | `core24-mm138` | **rerun.** All 138 public problems are solved again at four tolerances, and a checker that shares no code with the solver judges each answer in exact arithmetic. The problems were also used in development, so this is not an unseen test. PIQP is not run again. |
| pqc-inventory reached F1 0.9319 on its sealed test; the best open tool reached 0.4917. | `pqc-inventory` | **rerun.** The scanner runs on the published 262-file test set and scores 0.9319 again. The other tools are not run again. |
| On groundtruth-pqc, a benchmark written outside RISCON Labs, pqc-inventory has the highest F1 in all four languages. | `pqc-groundtruth` | **rerun.** The scanner runs on the benchmark's 318 programs and the benchmark's own code scores it: 0.8667 in Python, 0.7519 in Java, 0.8099 in Go and 0.7598 in C. The file, line and algorithm family it reports are first moved to the fields that code reads. The other tools are scored from their stored findings, not run again. The Java lead is within the statistical margin. |

**accepted**: an outside body's own public record says so. **rerun**: the work runs again from source against known answers. **recompute**: the published score is computed again from the published run logs. The full list is in [`results.json`](results.json).

---

## Accepted by others

| Record | What was accepted | Date |
| :--- | :--- | :--- |
| [CVE-2026-151186](https://www.cve.org/CVERecord?id=CVE-2026-151186) ([advisory](https://github.com/doobidoo/mcp-memory-service/security/advisories/GHSA-989p-hfjf-q97q)) | RISCON Labs is credited as finder of a store confinement bypass in `doobidoo/mcp-memory-service`. CVSS 7.1, assigned by VulnCheck, fixed in `v12.11.0`. | 2026-12-14 |
| [KULeuven-COSIC/ML-DSA-OSH #9](https://github.com/KULeuven-COSIC/ML-DSA-OSH/pull/9) | A fix for a reset defect in the lab's open-source ML-DSA signing hardware was merged. | 2026-12-21 |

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
| **[`iatheon-verified-errors`](https://github.com/RISCON-Labs/iatheon-verified-errors)** | Source-Linked AI Oncology Summary Error Dataset (`IATHEON`) | **545 judged statements** with **492 confirmed errors** (12 fatal, 181 major, 196 minor), all linked to a PubMed abstract or a ClinicalTrials.gov record, and cross-checked by a separate model family | `CC BY 4.0` · Non-commercial research dataset; not physician-reviewed clinical guidance |

### Additional Public Repositories (CI Green)

- **[`nodalis-public`](https://github.com/RISCON-Labs/nodalis-public)** (`Aeolipile`): Clean-room C++17 AC-OPF solver (`nodalis_v3`), independent KKT verifier, and PGLib-OPF v23.07 unseen 36-case holdout reproduction pack (`35/36` certified at `<= 1e-8`, `0` false convergence vs `Ipopt` `33/36` DC-warm / `32/36` flat; `MIT OR Apache-2.0`). *Limitation: single-period local KKT AC-OPF, open-source baselines only.*
- **[`cv-gemv-public`](https://github.com/RISCON-Labs/cv-gemv-public)** (`Corvel`): Clean-room SystemVerilog RTL (`core_r18`, `core_r18_g32sh`, `nvfp4`/`mxfp4`/`int4` baselines), C11/Node.js/Python bit-exact reference models, Verilator lint, and CBMC harness (`MIT OR Apache-2.0`). *Limitation: SOTA status is `not_met` (pre-lock); research PDKs (`ASAP7`/`Nangate45`) and compute-core energy only.*
- **[`corvel-checker`](https://github.com/RISCON-Labs/corvel-checker)** (`Corvel`): Integer KKT checker hardware with a 319-vector regression and Z3 invariants.
- **[`testied`](https://github.com/RISCON-Labs/testied)** (`Testied`): Evidence bundles that verify offline, with long-term timestamp renewal (`Apache-2.0`).
- **[`galenos-public`](https://github.com/RISCON-Labs/galenos-public)** (`GALENOS`): Clinical-utility audit harness that ships no patient data (`MIT`).
- **[`parallax-verify`](https://github.com/RISCON-Labs/parallax-verify)**: Replay kits for six sealed results, runnable from a fork on GitHub Actions.
- **[`simul-eval`](https://github.com/RISCON-Labs/simul-eval)** (`SIMUL`): Stage-1 verification pack and lexical leak screener for synthetic organizational decision benchmarks (schema, 100-card sample, 15-person roster). *Limitation: published stage-1 cards require leak scrubbing before blind judged runs; no model leaderboard scores are published here.*

---

## Verification & Contact

- **Canonical Evidence Index:** [https://risconlabs.com/evidence](https://risconlabs.com/evidence)
- **General Inquiries:** `hello@risconlabs.com` (AI assistant replies first; every message is read by a human)
- **Privacy & Data Inquiries:** `cpo@risconlabs.com` (human-only)
