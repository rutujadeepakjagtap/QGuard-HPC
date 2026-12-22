# QGuard-HPC

## HPC-Aware Governed Cyber Defense with Post-Quantum Risk and Hybrid Response Optimization

> **Canonical revised project specification**  
> This document consolidates the uploaded QGuard proposal, technical overview, research documentation, review deck, prototype evidence, and faculty review feedback into one coherent project definition. Where earlier material contained conflicting or overly strong claims, this document records the corrected position explicitly rather than silently preserving the inconsistency.

---

## 0. Project Metadata

**Project:** QGuard-HPC  
**Expanded name:** QGuard-HPC: HPC-Aware Governed Cyber Defense with Post-Quantum Risk and Hybrid Response Optimization  
**Earlier project name:** QGuard: Quantum-Governed Unified Architecture for Resilient Defense  
**Institution:** Pimpri Chinchwad College of Engineering (PCCOE), Department of Computer Engineering  
**Project type:** Major Project / research prototype  
**Application domain:** High-Performance Computing (HPC), AI/GPU compute environments, research infrastructure  
**Research character:** Hybrid classical-quantum, security decision support, governed response optimization  
**Current quantum role:** Asynchronous response optimization experiment, not packet-path detection  
**Current post-quantum role:** Cryptographic exposure discovery and migration-aware risk context  

**Team listed in the project deck:**

- Niraj Patil
- Atharva Patil
- Rupal Patil
- Rutuja Jagtap

**Academic guide listed in the deck:** Dr. Sonali Patil  
**External association stated in project material:** Fujitsu Global; company guide Prakalp Somwanshi  

> **Repository note:** The repository URL shown in the earlier presentation was reported as inaccessible during review. Before the next presentation, replace it with a tested link, verify access from a signed-out/incognito browser, and pin the demonstrated version using a release/tag or commit hash.

---

# 1. Executive Summary

QGuard-HPC is an **HPC-aware cyber-defense decision and response framework**. It does not attempt to replace existing network sensors, EDR tools, SIEM platforms, firewalls, identity systems, container runtimes, or HPC schedulers. Instead, it sits **between threat detection and response execution**.

Existing security tools can detect suspicious network or host behavior, but a detection does not automatically determine the safest response. In HPC environments, an apparently reasonable automated response such as isolating a compute node or terminating a workload can destroy hours or days of scientific simulation, AI training, or other expensive computation.

QGuard-HPC therefore combines:

1. **Classical low-latency threat detection** from Suricata, Zeek, deterministic rules, tabular ML, anomaly evidence, and uncertainty handling.
2. **HPC workload and asset context**, such as node role, running job state, workload priority, resource usage, checkpointability, dependencies, and operational criticality.
3. **Cryptographic exposure context**, including legacy RSA/ECC/classical-DH usage, certificate/key posture, data-lifetime considerations, and PQC migration readiness.
4. A **four-dimensional decoupled risk representation** that keeps threat likelihood, operational impact, cryptographic exposure, and response disruption as distinct decision dimensions.
5. **Constrained response planning** in which candidate defense actions are encoded as binary choices and optimized under cost, conflict, policy, and disruption constraints.
6. **Solver benchmarking** using exact classical search, greedy heuristics, and local QAOA simulation on the same response-selection problem.
7. **Human-governed execution** in which high-impact actions are held for authorized approval.
8. **Reversible containment and tamper-evident audit evidence**, including rollback verification, SHA-256 hash chaining, and Ed25519 signatures in the current prototype.

The central research goal is **not** to claim a quantum intrusion detector or quantum speedup. The project investigates whether **context-aware, disruption-constrained response selection can make defensive actions safer for critical HPC workloads**, and whether QUBO/QAOA provides a useful experimental formulation for that response-planning problem.

---

# 2. One-Sentence Project Definition

> **QGuard-HPC detects threats using classical security analytics, enriches incidents with HPC workload and cryptographic context, evaluates the disruption of possible defensive actions, optimizes a low-disruption response under explicit constraints, requires human authorization for high-impact actions, and records the complete decision as auditable evidence.**

---

# 3. Where QGuard Lies in the Security Stack

QGuard-HPC should be positioned as a **decision-intelligence and governance layer between detection and enforcement**.

```mermaid
flowchart LR
    A[HPC Infrastructure\nLogin / Compute / GPU / Storage] --> B[Existing Sensors & Security Tools\nSuricata / Zeek / EDR / Auth Logs]
    S[HPC Scheduler & Workload State] --> Q
    C[Crypto Inventory / TLS / Certificates / CBOM] --> Q
    B --> Q[QGuard-HPC\nUnderstand -> Assess -> Plan -> Govern]
    Q --> E[Execution Systems\nFirewall / IAM / Docker / Kubernetes / Scheduler]
    E --> V[Verification / Rollback]
    V --> D[Signed Audit Evidence]
```

### What existing tools answer

> **“Is something suspicious happening?”**

### What QGuard answers

> **“Given the threat evidence, the workload currently running, the asset importance, cryptographic exposure, and the cost of each response, what is the safest permitted action?”**

### What execution systems answer

> **“How is the approved action actually applied?”**

This separation is essential. QGuard should not be presented as a replacement for Suricata, Zeek, SIEM/SOAR, EDR, firewalls, or an HPC scheduler.

---

# 4. Problem Statement

Modern High-Performance Computing environments run scientific simulations, AI training jobs, research workloads, financial or engineering computation, and sensitive datasets on shared compute, GPU, storage, and networking infrastructure. These systems may be targeted by credential abuse, malware, command-and-control activity, exfiltration, insider misuse, ransomware-like behavior, and attacks against cryptographic trust mechanisms.

The difficulty is not only **detecting** malicious behavior. In HPC environments, a wrong response can itself cause major damage. Isolating a compute node, terminating a container, revoking access, or interrupting a network path may stop an attack, but can also destroy valuable computation, invalidate a long-running experiment, waste scarce GPU hours, or affect dependent jobs and services.

At the same time, cryptographic migration risk is often assessed separately from live incident response. An HPC service may still depend on RSA, ECC, or classical Diffie-Hellman while handling data whose confidentiality must survive for many years. That exposure should influence prioritization without pretending that anyone can reliably predict a single date on which quantum computers will “break” classical public-key cryptography.

## Core Research Problem

> **How can an HPC environment detect suspicious or malicious behavior, incorporate workload and cryptographic context, and select an effective low-disruption defense response without unnecessarily interrupting critical HPC workloads?**

## Supporting technical problem

> **Can candidate response actions be formulated as a constrained binary optimization problem and compared fairly across exact, heuristic, and QAOA-based solvers while preserving policy, approval, and audit requirements?**

---

# 5. Why HPC Is Central

HPC must affect the decision logic, not merely appear in the project title.

For each affected node or service, QGuard-HPC should be able to consider context such as:

| HPC context | Example meaning |
|---|---|
| Node role | Login node, compute node, GPU node, storage node, management node |
| Workload state | Idle, queued, running, checkpointing, near completion |
| Job priority | Test, normal, high-priority research, deadline-sensitive |
| Runtime investment | Minutes vs. many hours already consumed |
| Checkpoint capability | Can the workload be safely paused/restarted? |
| Resource usage | CPU/GPU count, memory, storage, interconnect usage |
| Service dependency | Number and importance of dependent jobs/services |
| Data sensitivity | Public, internal, sensitive research, regulated |
| User/identity context | Researcher, administrator, service account |
| Scheduler state | Job ownership, queue state, reservation, maintenance window |

### Example

A suspicious outbound connection is detected from a GPU node running a 30-hour AI training job that is 90% complete.

A generic automated response might isolate the entire node.

QGuard-HPC instead compares alternatives:

- block the malicious source/destination,
- throttle suspicious traffic,
- revoke a compromised credential,
- sandbox a process or container,
- checkpoint and then isolate,
- isolate the node immediately,
- terminate the workload,
- defer a disruptive action to a safer operational window,
- escalate for human decision.

The project value is in **selecting the response portfolio that achieves enough threat mitigation while minimizing unnecessary HPC disruption**.

---

# 6. Research Questions

The revised project should use one primary question and three supporting questions.

## Primary Research Question

> **Can an HPC-aware cyber-defense framework improve response selection by jointly considering threat evidence, workload criticality, cryptographic exposure, and response disruption while maintaining governance and operational safety?**

## Supporting Research Questions

### RQ1: Context-aware incident understanding

How can multi-sensor threat evidence be enriched using HPC workload, asset, identity, dependency, and cryptographic context?

### RQ2: Constrained response planning

How can response actions be selected under security-benefit, disruption, conflict, authorization, and policy constraints?

### RQ3: Solver comparison

How do exact, greedy, and QAOA-based solvers compare on the same constrained response-selection instances as the action space scales?

---

# 7. Research Objectives

## Objective 1: HPC-aware telemetry and detection

Design and validate a normalized multi-sensor telemetry pipeline using Suricata EVE, Zeek connection/event logs, and HPC workload/context metadata while ensuring evaluation-only labels do not leak into runtime inference.

## Objective 2: Contextual risk representation

Represent four separate decision dimensions:

- threat likelihood `p_T`,
- HPC operational impact `I_O`,
- cryptographic exposure `E_Q`,
- action disruption `D(a)`.

These dimensions are **decoupled by design**, not claimed to be statistically independent.

## Objective 3: Disruption-aware response optimization

Formulate candidate defensive actions as a constrained binary optimization problem and compare exact, greedy, and local QAOA approaches using identical scenarios and constraints.

## Objective 4: Governed and auditable containment

Require policy/RBAC authorization for high-impact actions, execute reversible containment where possible, verify the resulting state, support rollback, and preserve recommendation, approval, execution, and audit evidence.

---

# 8. Non-Goals and Explicit Boundaries

QGuard-HPC is **not** intended to claim any of the following:

- It is not a “quantum IDS.”
- Quantum computing is not placed on the real-time packet path.
- The project does not currently demonstrate quantum advantage or quantum supremacy.
- The current local QAOA experiment is a statevector simulation, not evidence of physical-QPU performance.
- The project does not predict a fixed year when RSA/ECC will become breakable.
- The four risk variables are not assumed to be statistically independent merely because they are stored separately.
- The project is not a replacement for commercial SIEM, SOAR, EDR, firewall, identity, or HPC management systems.
- The current prototype is not a production-scale deployment.
- Public Internet attack testing and uncontained malware are out of scope.
- Autonomous destructive actions without governance are out of scope.
- A two-person approval claim is out of scope unless the code actually enforces two distinct independent approvers.
- Broad “first ever” or “zero prior work” novelty claims are out of scope unless backed by a reproducible systematic review.

---

# 9. Design Principles

1. **Keep the fast path classical.** Packet/event processing requires predictable latency.
2. **Do not equate detection with decision.** A correct alert does not automatically identify the safest action.
3. **Make HPC context operationally meaningful.** Workload state must affect the response decision.
4. **Separate decision dimensions.** Threat, operational impact, crypto exposure, and response disruption remain distinct inputs.
5. **Treat uncertainty explicitly.** Ambiguous predictions should abstain/escalate instead of silently becoming “benign.”
6. **Use quantum optimization asynchronously.** QAOA is an experimental planner, not a detector.
7. **Benchmark quantum against serious classical baselines.** Exact search is ground truth for small instances; larger work should include MILP/CP-SAT and stronger heuristics.
8. **Policy can override optimization.** Mathematically attractive actions are not automatically authorized actions.
9. **Prefer reversible containment.** Block, throttle, checkpoint, isolate, and rollback are preferred over destructive actions when security objectives permit.
10. **Make every claim auditable.** Repository commit, dataset version, seed, environment, model artifact, solver settings, and test evidence should be recorded.
11. **Use cautious novelty language.** Claim the integrated contribution that is demonstrated, not an unverifiable global first.

---

# 10. System Architecture

```mermaid
flowchart TB
    subgraph P1[1. HPC Environment & Data Sources]
        H1[Login Nodes]
        H2[Compute / GPU Nodes]
        H3[Storage / Filesystem]
        H4[Scheduler / Job Metadata]
        H5[Identity / Auth / Host Logs]
        H6[Suricata / Zeek / Packet-Flow Telemetry]
        H7[CMDB / Asset Inventory]
        H8[CBOM / TLS / Certificate Inventory]
    end

    subgraph P2[2. Telemetry Ingestion & Normalization]
        N1[Collectors]
        N2[Schema Validation]
        N3[Anti-Leakage Label Stripping]
        N4[Normalized Feature / Evidence Store]
    end

    subgraph P3[3. Classical Detection]
        D1[Deterministic Rules]
        D2[HistGradientBoosting]
        D3[Anomaly Evidence]
        D4[Conformal Abstention]
    end

    subgraph P4[4. Incident Correlation]
        C1[Event / Campaign Correlation]
        C2[Entity Linking]
    end

    subgraph P5[5. HPC + Crypto Context]
        X1[HPC Workload Context]
        X2[Asset / Identity Context]
        X3[Cryptographic Exposure]
    end

    subgraph P6[6. 4D Decoupled Risk]
        R1[p_T Threat Likelihood]
        R2[I_O HPC Operational Impact]
        R3[E_Q Crypto Exposure]
        R4[D(a) Action Disruption]
    end

    subgraph P7[7. Response Planning]
        A1[Candidate Actions]
        A2[QUBO / Constrained Binary Model]
        A3[Exact Solver]
        A4[Greedy / Heuristic]
        A5[QAOA Experimental Solver]
        A6[Solver Comparison]
    end

    subgraph P8[8. Governance]
        G1[Policy / RBAC]
        G2[Low-impact Permit]
        G3[High-impact PENDING_APPROVAL]
        G4[Authorized Lead Approval / Rejection]
    end

    subgraph P9[9. Controlled Execution]
        E1[Firewall / Network Control]
        E2[Credential Revocation]
        E3[Container / Node Isolation]
        E4[HPC Scheduler Action]
        E5[Checkpoint / Pause / Defer]
        E6[Verification / Rollback]
    end

    subgraph P10[10. Audit & Learning]
        U1[Evidence Record]
        U2[SHA-256 Hash Chain]
        U3[Ed25519 Signature - Current Prototype]
        U4[Reports / Reproducibility Artifacts]
    end

    P1 --> P2 --> P3 --> P4 --> P5 --> P6 --> P7 --> P8 --> P9 --> P10
```

---

# 11. End-to-End Decision Flow

1. **Capture:** Suricata/Zeek and other permitted sensors observe synthetic or isolated-range traffic.
2. **Normalize:** Heterogeneous telemetry is transformed into a strict common schema.
3. **Strip evaluation-only labels:** Ground-truth labels must not enter runtime inference features.
4. **Detect:** Deterministic rules and tabular ML produce explainable threat evidence.
5. **Handle uncertainty:** Ambiguous model outputs are abstained/escalated rather than treated as benign.
6. **Correlate:** Related events are grouped into incident/campaign context.
7. **Add HPC context:** Node role, workload priority/state, dependencies, resource usage, and scheduler information are attached.
8. **Add crypto context:** Certificates, algorithms, protocols, data lifetime, and migration readiness are evaluated.
9. **Compute four decision dimensions:** `p_T`, `I_O`, `E_Q`, and `D(a)`.
10. **Generate candidate actions:** Monitor, block, throttle, revoke credentials, sandbox, isolate, checkpoint, schedule migration work, defer, escalate, or terminate if policy allows.
11. **Build response optimization instance:** Binary variables represent whether actions are selected.
12. **Solve:** Compare exact, greedy, and QAOA on the same instance.
13. **Apply governance:** Policy filters prohibited actions; high-impact actions enter approval state.
14. **Execute:** Approved actions are applied through existing control systems.
15. **Verify:** Confirm state transition and containment outcome.
16. **Rollback if required:** Restore network/container/workload state where supported.
17. **Audit:** Record evidence, recommendation, authorization, execution result, and integrity proof.
18. **Evaluate:** Feed outcomes into analysis, parameter tuning, and future model/policy revision.

---

# 12. Telemetry and Data Model

## 12.1 Source telemetry supported by current material

- Suricata EVE JSON
- Zeek `conn.log` and related protocol/event logs
- TCP / UDP / ICMP flow information
- HTTP / TLS metadata
- Authentication / SSH activity
- Packet/flow timestamps
- Host / identity logs
- Asset inventory / CMDB context
- Certificate / crypto inventory / CBOM context
- Synthetic cyber-range labels for evaluation only

## 12.2 HPC context to integrate into the revised system

- scheduler/job ID,
- node role,
- queue/job state,
- runtime elapsed,
- expected remaining runtime where available,
- checkpointability,
- workload priority,
- CPU/GPU allocation,
- storage/data dependency,
- user/service identity,
- service dependency graph.

## 12.3 Canonical normalized schema

Earlier QGuard material states that Suricata and Zeek are normalized into a **15-field schema**, but the uploaded review material does not provide one authoritative final field-name list that should be treated as canonical.

Therefore:

- the repository schema/Pydantic model must be the source of truth for the exact current 15 fields;
- the presentation should not invent field names that differ from implementation;
- the revised HPC extension should add workload context through a linked context record or versioned schema change rather than silently changing the original data contract.

A practical **recommended** HPC-linked record may include identifiers and context such as flow/session ID, source/destination, ports, protocol, timestamp, entity identity, host/node, job ID, asset criticality, crypto metadata, and related workload/file-access context. Treat this as a design recommendation until matched to code.

---

# 13. Detection Layer

## 13.1 Classical detection path

The canonical project position is that **real-time detection remains classical**.

Current project material uses:

- deterministic rules,
- Suricata/Zeek evidence,
- Tabular HistGradientBoosting as the promoted ML model,
- optional anomaly evidence such as Isolation Forest,
- campaign correlation,
- conformal abstention for uncertain cases.

### Why this is preferred

- predictable latency,
- easier explainability,
- reproducible classical baselines,
- no need for quantum calls on the packet path,
- clearer separation between detection and response optimization.

## 13.2 Deterministic rules

Examples in current material include:

- port-scan thresholding,
- SSH brute-force detection,
- C2/beacon-like behavior,
- known indicator/signature matching.

Rules provide a zero-cold-start baseline and an interpretable fallback when an ML model is unavailable.

## 13.3 HistGradientBoosting

The current prototype promotes a tabular HistGradientBoosting classifier for normalized flow features.

Project-reported evidence includes an internal-range F1 around `0.973` with approximately `0.8 ms` inference latency. These values must continue to be labeled **project-reported** until the repository, dataset split, machine configuration, random seed, and experiment scripts are independently reproduced.

## 13.4 Conformal abstention

The project uses abstention so uncertain predictions are not silently treated as benign.

An earlier implementation uses an ambiguous probability region around `[0.40, 0.65]` and routes such cases to asynchronous analysis/correlation. That interval is a **prototype threshold**, not a universal constant.

The revised project should report:

- calibration dataset,
- nonconformity definition,
- target coverage,
- abstention rate,
- false-positive / false-negative behavior,
- distribution-shift sensitivity.

---

# 14. QML Position

The earlier HPC proposal described a Quantum Kernel SVM, Variational Quantum Classifier, and Quantum Autoencoder for packet-level malware/anomaly detection.

That earlier design should **not** be the central claim of the current project unless those QML models are implemented, reproducible, and fairly benchmarked against strong classical baselines.

## Canonical revised position

- **Classical ML:** production-style detection path.
- **QML:** exploratory / future research extension only.
- **QAOA:** current experimental quantum component for response optimization.
- **PQC:** cryptographic migration and exposure concern, separate from QAOA.

This separation prevents the project from conflating three different “quantum” topics.

---

# 15. Four-Dimensional Decoupled Risk Representation

## 15.1 Canonical terminology

Use:

> **Four-Dimensional Decoupled Risk Representation**

Do **not** use:

- “statistically independent risk dimensions,”
- “orthogonal risk dimensions,”
- “independent by definition.”

Simply storing four quantities separately does not prove statistical independence, zero covariance, mutual-information independence, or mathematical orthogonality.

## 15.2 Representation

For a candidate action `a`:

\[
r(a)=
\begin{bmatrix}
p_T \\
I_O \\
E_Q \\
D(a)
\end{bmatrix}
\]

where:

- `p_T` = estimated threat likelihood,
- `I_O` = HPC operational impact,
- `E_Q` = cryptographic exposure / migration risk,
- `D(a)` = disruption caused by response action `a`.

The research contribution is that these are kept **separately interpretable** before any policy or optimization logic combines them.

---

# 16. Threat Likelihood `p_T`

`p_T` should summarize detector evidence, not pretend to be a perfect probability without calibration evidence.

The current prototype material describes a fused detector score using multiple components and a conformal-abstention penalty. The exact fusion weights currently shown in slides are prototype values and require documented calibration before being called calibrated parameters.

## Recommended revised methodology

1. Collect detector outputs from rules/ML/anomaly/correlation.
2. Calibrate any probabilistic model on a held-out calibration set.
3. Define how rule confidence and correlation evidence enter the score.
4. Report calibration metrics such as reliability curves / Brier score if probability language is used.
5. Treat all current fusion weights as **prototype policy/model parameters** until this process is documented.

---

# 17. HPC Operational Impact `I_O`

`I_O` represents the operational significance of the affected HPC asset/workload.

Potential inputs include:

- asset/node criticality,
- login/compute/storage/management role,
- active-job priority,
- runtime already consumed,
- GPU/CPU cost,
- dependency/blast radius,
- checkpointability,
- data sensitivity,
- number of dependent users/jobs.

A general representation is:

\[
I_O = f(C_{asset}, W_{job}, B_{dependency}, R_{runtime}, C_{checkpoint}, S_{data})
\]

The exact function and coefficients must be justified experimentally or through expert/stakeholder calibration. Do not call them universally calibrated simply because numeric coefficients exist.

---

# 18. Cryptographic Exposure `E_Q`

`E_Q` represents migration/exposure risk associated with cryptographic mechanisms used by an asset or session.

## Relevant evidence sources

- RSA usage,
- ECC/ECDSA/ECDH usage,
- classical Diffie-Hellman,
- certificate/signature algorithm,
- TLS/SSH/VPN configuration,
- key/certificate age,
- cryptographic inventory completeness,
- data confidentiality lifetime,
- migration readiness,
- hybrid/PQC support.

## Critical correction: no fixed quantum break year

Earlier slides used a fixed `T_break = 2030`. That should be removed.

There is no scientifically reliable fixed year at which RSA/ECC should be assumed to “break.” A better model is based on:

- data lifetime,
- exposure sensitivity,
- migration readiness,
- algorithm/key posture,
- long-term confidentiality requirements.

A general revised form can be written as:

\[
E_Q = g(V_{alg}, L_{data}, M_{readiness}, K_{posture}, C_{sensitivity})
\]

where each term is measurable or policy-defined without predicting a single break date.

## PQC references in project scope

The project documentation references NIST-standardized post-quantum primitives:

- ML-KEM,
- ML-DSA,
- SLH-DSA.

The current prototype audit signature uses **Ed25519**, which is strong classical cryptography but is **not post-quantum**. A future long-lived audit mode should evaluate ML-DSA or SLH-DSA where appropriate.

---

# 19. Response Disruption `D(a)`

`D(a)` represents the operational cost caused by a particular defensive action.

This is especially important in HPC.

Possible contributors:

- expected downtime,
- workload termination cost,
- GPU/CPU hours lost,
- number of affected users/jobs,
- checkpoint availability,
- reversibility,
- recovery time,
- service dependency impact,
- deadline impact.

Example ordering:

| Candidate action | Typical relative disruption |
|---|---|
| Monitor | Very low |
| Alert / escalate | Very low |
| Block one malicious source | Low |
| Throttle suspicious traffic | Low |
| Revoke one credential | Low to medium |
| Sandbox one process/container | Medium |
| Checkpoint then isolate node | Medium to high |
| Immediate node isolation | High |
| Terminate critical job | Very high |

These are contextual, not universal constants.

---

# 20. Parameter Calibration Policy

One major weakness of the earlier deck is that several thresholds and weights were presented as if already calibrated without showing a calibration process.

## Revised rule

Every numerical parameter must be classified as one of:

- **measured**, derived from experiment;
- **calibrated**, obtained through a documented calibration procedure;
- **expert/policy-defined**, chosen by stakeholders;
- **prototype heuristic**, used temporarily for demonstration;
- **learned**, estimated from training data.

## Parameters that currently require review

- detector fusion weights,
- abstention penalties/thresholds,
- `I_O` coefficients,
- `E_Q` coefficients,
- disruption values,
- composite score weights,
- approval thresholds such as `D_max = 0.60`,
- impact threshold such as `I_O > 0.75`,
- QUBO penalty coefficients.

## Required experiment: sensitivity analysis

Vary major weights and thresholds over reasonable ranges and record:

- selected response,
- residual risk,
- disruption,
- policy feasibility,
- solver agreement.

This turns an arbitrary-parameter criticism into a measurable research question.

---

# 21. Candidate Response Actions

A canonical action library may include:

1. `monitor`
2. `alert`
3. `block_source`
4. `throttle_traffic`
5. `revoke_credentials`
6. `sandbox_process_or_container`
7. `isolate_container`
8. `checkpoint_and_isolate_node`
9. `isolate_node`
10. `schedule_pqc_migration`
11. `defer_to_safe_window`
12. `terminate_workload` (high impact, policy restricted)

The exact action set used in experiments must be versioned and recorded.

The current QAOA prototype uses **six binary actions**. For `n = 6`, exact enumeration requires only `2^6 = 64` combinations, so exact search remains trivial and is the correct ground-truth solver.

---

# 22. Response Optimization Model

## 22.1 Binary decision variables

For candidate actions `a_i`:

\[
x_i \in \{0,1\}
\]

where `x_i = 1` means action `a_i` is selected.

## 22.2 Conceptual objective

The planner should balance:

- threat reduction,
- operational disruption,
- action cost,
- conflicts between actions,
- policy constraints,
- disruption budget.

A conceptual objective is:

\[
\min_x \; \text{ResidualThreat}(x)
+ \lambda_D \text{Disruption}(x)
+ \lambda_C \text{Cost}(x)
+ \text{ConflictPenalty}(x)
\]

subject to feasibility and governance constraints.

## 22.3 QUBO form

A QUBO uses:

\[
\min_{x\in\{0,1\}^n} x^TQx
\]

The Q matrix encodes linear action preferences and quadratic interaction/conflict penalties.

## 22.4 Important mathematical requirement

Inequality constraints such as a disruption budget must be encoded correctly. The research documentation itself identifies **strict binary inequality encoding with slack variables** as future work that should be validated.

Therefore, the revised project should explicitly prove:

- every intended feasible plan maps to a feasible binary assignment;
- infeasible plans are penalized strongly enough;
- penalty magnitudes do not accidentally dominate the useful objective;
- exact enumeration reproduces the expected optimum on small instances.

---

# 23. Legacy Prototype QUBO Formulation

For traceability, earlier slides used a six-action Q matrix with diagonal/off-diagonal terms combining action cost, disruption, mitigation reward, budget penalties, and pairwise conflicts. This formulation should be treated as the **current prototype implementation**, not as a final mathematically validated universal model.

The next revision should document:

- exact variable definitions,
- unit/normalization choices,
- penalty derivation,
- feasibility proof,
- sensitivity to penalty coefficients,
- comparison with a conventional constrained optimizer such as MILP or CP-SAT.

---

# 24. Solver Layer

## 24.1 Exact solver

For small `n`, exhaustive enumeration gives the true global optimum and should remain the ground-truth oracle.

## 24.2 Greedy solver

Provides a very fast classical heuristic baseline. It may fail under strong conflicts/tight budgets, but it is operationally important because real systems care about latency.

## 24.3 QAOA

QAOA is the experimental quantum optimization path.

Current prototype characteristics:

- QAOA depth `p = 1`,
- local statevector simulation,
- classical outer-loop optimization using COBYLA in current material,
- asynchronous execution outside the packet path.

## 24.4 Correct claim

> The current experiment tests whether the QUBO formulation can be approximately optimized by a QAOA simulation and compares its result to classical baselines.

## 24.5 Incorrect claims to avoid

- “QAOA is faster than classical optimization.”
- “Quantum advantage is demonstrated.”
- “Quantum supremacy is demonstrated.”
- “The quantum solver is required for real-time detection.”

---

# 25. Governance and Authorization

## 25.1 Canonical current authorization model

Use:

> **Human-in-the-loop RBAC approval with an authorized lead approver for high-impact actions.**

Do not call the current implementation “two-person authorization” unless the code requires two distinct authorized people and independently verifies both approvals.

## 25.2 Governance states

Possible action states:

- `AUTO_PERMITTED`
- `PENDING_APPROVAL`
- `APPROVED`
- `REJECTED`
- `EXECUTED`
- `FAILED`
- `ROLLED_BACK`
- `DEFERRED`

## 25.3 Policy sequence

```mermaid
flowchart LR
    P[Optimizer Recommendation] --> C{Policy Check}
    C -->|Low impact / permitted| A[Auto-Permit]
    C -->|High impact / critical asset| H[PENDING_APPROVAL]
    H --> L[Authorized Lead Approver]
    L -->|Approve| E[Execute]
    L -->|Reject| R[Reject / Re-plan]
    A --> E
    E --> V[Verify Result]
    V --> U[Audit]
```

## 25.4 Thresholds

Earlier slides use thresholds such as `D(a) > 0.60` or `I_O > 0.75` to trigger approval. These must be labeled **prototype policy thresholds** unless calibrated with domain experts and operational experiments.

---

# 26. Controlled Execution

Execution should occur only through bounded connectors in an isolated test environment.

Current/relevant actions include:

- Docker network disconnect/reconnect,
- firewall/network blocking,
- credential revocation,
- sandbox/container isolation,
- scheduler-aware pause/defer/checkpoint actions as the HPC extension matures.

## Required execution properties

- fail closed when provider/control connection fails,
- verify post-action state,
- support rollback where technically possible,
- preserve action/response timestamps,
- log who authorized the action,
- never let the optimization layer bypass governance.

---

# 27. Audit and Evidence

The current prototype uses:

- SHA-256 hash chaining,
- Ed25519 signatures,
- exportable JSON/audit bundles,
- links among detector evidence, risk values, selected actions, approval, and execution outcome.

## Audit record should include

- incident/event ID,
- timestamps,
- detector evidence,
- model/rule version,
- risk-dimension values,
- parameter version,
- action candidates,
- optimizer/solver name and settings,
- selected action portfolio,
- policy decision,
- approver identity/reference,
- execution result,
- rollback result if any,
- previous audit hash,
- current hash,
- digital signature.

## PQC note

Ed25519 is not post-quantum. Future long-term audit assurance should evaluate standardized post-quantum signatures such as ML-DSA or SLH-DSA when operationally appropriate.

---

# 28. Cyber-Range and Safety Boundary

The current project material defines an isolated Docker-based cyber range using private RFC1918 networking and denies public egress.

Relevant current boundaries include:

- synthetic/controlled traffic,
- no public Internet attack generation,
- no uncontained malware,
- no weaponized payload generation,
- dummy credentials / simulated sensitive data,
- containment against Docker/container targets,
- explicit fail-closed behavior for unavailable external quantum backends.

These boundaries should remain visible in the report and presentation.

---

# 29. Threat / Experiment Scenarios

## Scenario A: SSH brute force on login node

**Detection:** repeated authentication failures.  
**HPC context:** login node, many users depend on it.  
**Candidate responses:** block source, rate-limit, revoke compromised account, isolate login node.  
**Expected behavior:** prefer targeted source/account controls over isolating the shared login service unless evidence requires stronger action.

## Scenario B: Suspected exfiltration from GPU compute node

**Detection:** unusual encrypted outbound traffic.  
**HPC context:** critical 30-hour training job, 90% complete.  
**Crypto context:** legacy public-key configuration and long-lived sensitive research data.  
**Candidate responses:** block external destination, revoke credential, throttle, sandbox, checkpoint+isolate, immediate node isolation, terminate job.  
**Research question:** can the planner mitigate the threat without destroying the valuable job?

## Scenario C: C2-like beacon from sandbox workload

**Detection:** periodic suspicious outbound behavior.  
**HPC context:** low-criticality test container.  
**Expected response:** isolation may have low disruption, allowing more aggressive containment.

## Scenario D: High crypto exposure without active compromise

**Detection:** no active malicious flow.  
**Crypto context:** RSA/ECC-heavy service protecting long-lived sensitive data.  
**Expected response:** create/schedule migration work rather than disruptive emergency isolation. `E_Q` influences prioritization but does not manufacture an attack.

---

# 30. Prototype Evidence Currently Reported

> **Evidence status:** The values below are **project-reported prototype measurements from the uploaded material**. They should not be presented as independently reproduced facts until the repository, datasets, scripts, environment, and logs are rerun and preserved.

| Component | Project-reported result | Correct interpretation |
|---|---:|---|
| Deterministic rules | Precision 100%, recall 72.4%, F1 0.840, `<0.2 ms` on project range | Fast precise known-pattern baseline; misses attacks outside rule coverage |
| HistGradientBoosting | F1 `0.973`, ~`0.8 ms` on QGuard range | Strong internal prototype result, reproduction required |
| Conformal gate | ~`12.3%` abstention, ~`78%` false-alert reduction | Indicates selective prediction potential; calibration protocol must be documented |
| Greedy solver | Energy `-3.42`, ~`1.4 ms` | Fast heuristic on current six-action instance |
| Exact solver | Energy `-4.18`, ~`18.6 ms` | Ground truth for 64 combinations at `n=6` |
| Local QAOA `p=1` | Energy `-4.12`, approximation ratio ~`0.985`, ~`22.4 ms` | Near exact on tiny simulated instance; not quantum speedup |
| Audit | signature valid / tamper test reported | Implementation evidence if fixtures/scripts are reproducible |

### Important internal inconsistency to resolve

Different presentation passages report QAOA constraint/budget adherence differently (for example, one table reports `98.7%` constraint adherence while another statement describes `100%` budget adherence). Re-run the benchmark and publish **one authoritative metric with a precise definition**.

---

# 31. Verification Gates

The research documentation defines the following useful proof gates.

| Gate | Subsystem | Minimum proof artifact |
|---|---|---|
| A | Core API + normalizer | Unit tests, schema fixtures, throughput sample |
| B | Anti-leakage | Tests proving prohibited labels are rejected/stripped before features |
| C | Rules + GBT | Versioned model, test set, metrics, rule fixtures |
| D | Correlation + 4D risk | Known multi-stage scenario with expected graph/risk outputs |
| E | QUBO/QAOA | Q matrix, exact optimum, QAOA seed/settings, approximation, feasibility/constraints |
| F | Audit chain | Known keypair fixture, valid verification, tamper-negative test |
| G | Full composed range | Reproducible end-to-end Docker run with evidence and rollback |

Earlier project material reports Gates A-F as verified and Gate G as implemented/live-pending. These remain **project-reported statuses** until independently rerun.

---

# 32. Reproducibility Requirements

Every benchmark must record:

- repository commit hash,
- Python version,
- package/library versions,
- CPU/GPU hardware,
- operating system/container image,
- random seeds,
- dataset hash,
- train/validation/test split identifiers,
- feature schema version,
- model artifact checksum,
- QUBO instance/action-set version,
- QAOA simulator/backend,
- QAOA depth,
- optimizer settings,
- shots if sampled,
- exact/greedy solver configuration,
- wall-clock timing method,
- number of repeated runs,
- approval/policy configuration,
- audit key/test fixture identifier.

A result without this metadata should be treated as demonstration evidence, not publication-quality evidence.

---

# 33. Evaluation Plan

## 33.1 Detection metrics

- precision,
- recall,
- F1,
- false-positive rate,
- false-negative rate,
- latency,
- probability calibration,
- abstention rate,
- post-abstention error rate,
- cross-dataset/generalization performance.

## 33.2 HPC-aware response metrics

- residual threat score,
- workload disruption avoided,
- GPU/CPU hours preserved,
- number of high-value jobs unnecessarily terminated,
- mean response decision time,
- rollback success rate,
- policy violations,
- human-approval latency,
- action reversibility.

## 33.3 Optimization metrics

- objective value,
- feasibility rate,
- exact-optimum gap,
- approximation ratio,
- runtime,
- stability across seeds,
- sensitivity to action-space size,
- sensitivity to penalty parameters,
- solver agreement/disagreement.

## 33.4 Cryptographic migration metrics

- number of RSA/ECC/classical-DH exposures found,
- percentage of inventoried services,
- percentage migration-ready,
- data-lifetime risk category,
- certificate/key posture,
- number of migration tickets/actions generated.

## 33.5 Governance/audit metrics

- percentage of high-impact actions correctly held,
- unauthorized-action rate,
- approval latency,
- signature verification success,
- tamper-detection success,
- audit completeness,
- rollback evidence completeness.

---

# 34. Baseline Comparisons

For a convincing evaluation, compare QGuard-HPC against progressively stronger baselines.

## Response-policy baselines

1. **Alert only** - no automated action.
2. **Fixed playbook** - predefined action for each alert category.
3. **Threat-only response** - choose strongest mitigation without HPC context.
4. **HPC-aware rule policy** - heuristic response based on job criticality.
5. **QGuard constrained optimization** - uses full context and explicit disruption budget.

## Solver baselines

1. Exact enumeration for small `n`.
2. Greedy heuristic.
3. MILP or CP-SAT.
4. Simulated annealing / tabu / advanced QUBO heuristic.
5. QAOA simulation.
6. Optional hardware QPU test when authorized and scientifically useful.

The project becomes stronger when QAOA is compared against good classical optimization, not just a weak straw-man baseline.

---

# 35. Literature Review Strategy

The earlier presentation claimed analysis of 122 papers and devoted multiple slides to detailed bibliometrics. Faculty review correctly identified this as difficult to defend at student-project level unless there is a complete, auditable review protocol.

## Revised approach

Use a small, traceable set of foundational works and state exactly **one learning per source**.

| Foundation | One learning for QGuard-HPC |
|---|---|
| Sommer & Paxson | Closed-world ML accuracy can be misleading for operational intrusion detection; keep open-world limitations visible |
| CIC-IDS2017 / benchmark dataset work | Useful for controlled evaluation, but evaluation labels must not enter runtime features |
| NetFlow standardization / leakage studies | Normalize telemetry and guard against dataset-specific artifacts |
| Kitsune / anomaly detection work | Anomaly evidence is useful but should not be sole response authority |
| Conformal prediction work | Uncertain predictions can abstain rather than being forced into benign/malicious labels |
| Farhi et al. QAOA | QAOA is a variational method for combinatorial optimization, suitable here only for response planning experiments |
| Glover et al. QUBO | Binary decisions/conflicts can be represented using QUBO-style formulations |
| NIST FIPS 203/204/205 | Standardized PQC primitives guide migration thinking; they are not malware detectors |
| NIST Zero Trust guidance | Identity/asset context and explicit authorization support governed containment |
| Shor's algorithm | Motivates future exposure of RSA/ECC families without implying a fixed break date |

## Literature count rule

Do not claim “122 papers analyzed” in the next review unless the team can provide:

- search databases,
- search query,
- date range,
- inclusion/exclusion criteria,
- de-duplication method,
- title/abstract screening record,
- full-text review record,
- extraction sheet,
- final bibliography matching the claimed count.

A safer statement is:

> “We performed a focused literature review across network telemetry, ML uncertainty, PQC migration, and combinatorial response optimization, and selected the most relevant foundational works for design traceability.”

---

# 36. Research Contribution / Novelty Positioning

## Defensible contribution

> **QGuard-HPC integrates classical threat evidence, HPC workload context, cryptographic exposure, disruption-aware response optimization, human authorization, reversible containment, and tamper-evident audit into one experimental decision workflow.**

Supporting contributions:

1. **HPC-aware decision context:** workload/job state influences containment choice.
2. **4D separation:** threat, operational impact, cryptographic exposure, and response disruption are kept distinct.
3. **Unified optimization formulation:** exact, heuristic, and QAOA solvers are evaluated on the same response problem.
4. **Governed action boundary:** optimization cannot directly bypass policy/approval.
5. **Auditability:** recommendation, authorization, execution, and integrity evidence are linked.
6. **Quantum realism:** PQC and QAOA are treated as separate quantum-related concerns; the project avoids a “quantum IDS” claim.

## Claims to avoid

- “first in the world,”
- “zero prior works,”
- “novel because nobody else combines these technologies,”
- “quantum advantage,”
- “statistically independent 4D risk,”
- “guaranteed zero catastrophic interruption.”

The project should earn credibility by being precise rather than enormous.

---

# 37. Current Implementation vs Planned Architecture

The architecture should visibly distinguish three statuses.

## A. Implemented / prototype-tested in current material

- Suricata/Zeek ingest concepts,
- normalization and schema/label-leakage tests,
- deterministic detection,
- HistGradientBoosting detection,
- conformal abstention prototype,
- correlation / risk pipeline,
- six-action QUBO,
- exact/greedy/local-QAOA comparison,
- human approval hold,
- Docker isolation/rollback concepts,
- SHA-256 hash chain,
- Ed25519 signatures.

## B. HPC integration to make explicit in the revised project

- scheduler/job metadata,
- workload progress and priority,
- GPU/CPU allocation,
- checkpoint capability,
- job/service dependency graph,
- HPC-specific disruption cost,
- scheduler-aware defer/checkpoint actions.

## C. Future / research extensions

- larger action/resource spaces,
- strong MILP/CP-SAT baselines,
- hardware QPU experiments,
- error mitigation,
- continuous crypto discovery,
- ML-KEM integration experiments,
- ML-DSA/SLH-DSA audit options,
- stakeholder-calibrated governance thresholds,
- QML detector exploration only if justified by strong baselines,
- production HPC scheduler integration.

---

# 38. Recommended Repository Organization

The deck references code paths such as `qguard_core/governance.py`, `qguard_quantum/qaoa.py`, detection modules, audit modules, and test suites. A clean repository should make those responsibilities obvious.

```text
qguard-hpc/
├── README.md
├── project.md
├── pyproject.toml
├── docker-compose.yml
├── config/
│   ├── policy/
│   ├── actions/
│   └── experiments/
├── packages/
│   ├── qguard-core/
│   │   └── qguard_core/
│   │       ├── app.py
│   │       ├── schemas.py
│   │       ├── risk.py
│   │       ├── governance.py
│   │       └── audit.py
│   ├── qguard-detection/
│   │   └── qguard_detection/
│   │       ├── rules.py
│   │       ├── ml_baseline.py
│   │       ├── abstention.py
│   │       └── correlation.py
│   ├── qguard-hpc-context/
│   │   └── qguard_hpc_context/
│   │       ├── scheduler.py
│   │       ├── workload.py
│   │       └── disruption.py
│   ├── qguard-crypto/
│   │   └── qguard_crypto/
│   │       ├── inventory.py
│   │       └── exposure.py
│   └── qguard-quantum/
│       └── qguard_quantum/
│           ├── qubo.py
│           └── qaoa.py
├── tests/
│   ├── unit/
│   ├── security/
│   ├── integration/
│   └── quantum/
├── experiments/
│   ├── detection/
│   ├── risk_sensitivity/
│   ├── solver_scaling/
│   └── hpc_scenarios/
├── scripts/
│   └── verify_qguard_live_evidence.py
├── evidence/
│   ├── metrics/
│   ├── screenshots/
│   ├── audit_bundles/
│   └── reproducibility/
└── docs/
    ├── architecture/
    ├── literature/
    └── review/
```

This tree is partly based on code paths named in the project deck and partly a recommended cleanup. Match it to the actual repository before publishing it as factual implementation structure.

---

# 39. Review Feedback Resolution Matrix

| Faculty feedback | Required project correction |
|---|---|
| Earlier proposal was HPC-focused, current deck is generic | Restore HPC as the explicit application domain and make workload state affect `I_O` and `D(a)` |
| Slides appear heavily AI-generated | Reduce prose/marketing language; show code, data contracts, experiments, screenshots, and personally defensible explanations |
| Too many literature slides | Collapse to 1-2 slides; one learning per key paper; move details to appendix |
| Two-person vs lead approver inconsistency | Use one model: lead approver HITL unless two independent approvals are truly enforced |
| Code link inaccessible | Fix repository access, test link signed-out, include commit/tag and QR/link |
| Four variables do not prove independence | Rename to 4D decoupled representation; remove statistical-independence/orthogonality claims |
| Risk parameters arbitrary | Label prototype heuristics; add calibration/sensitivity methodology |
| Quantum break date 2030 is a red flag | Remove fixed date; base `E_Q` on data lifetime, algorithm posture, and migration readiness |
| 100,000 alerts/day needs source | Remove the number or add a verified source; no unsupported headline statistic |
| Architecture bigger than validated system | Visually separate implemented, partial, and future components |
| 122-paper review claim is implausible | Use a focused review or provide complete review protocol and extraction evidence |
| Novelty must be reviewed carefully | Use “project contribution” and bounded claims; avoid unverifiable global-first statements |

---

# 40. Recommended Presentation Story

The next deck should tell one coherent story in roughly 16-18 main slides:

1. Title + one-sentence project definition
2. HPC security problem
3. Why detection alone is insufficient
4. Core research question and objectives
5. Focused literature learning / research gap
6. Where QGuard sits between detection and execution
7. Implemented vs planned architecture
8. HPC telemetry + detection pipeline
9. HPC workload/context model
10. 4D decoupled risk representation
11. Candidate actions and disruption model
12. QUBO response formulation
13. Exact vs greedy vs QAOA experimental design
14. Governance + approval + rollback
15. Prototype evidence and limitations
16. HPC-specific demonstration scenario
17. Reproducibility / repository evidence
18. Contribution, limitations, and roadmap

Detailed UML, literature tables, full mathematics, benchmark tables, and references should move to an appendix.

---

# 41. Current Limitations

1. The current QAOA experiment uses only six response variables; exact enumeration is trivial.
2. Statevector simulation does not model physical QPU noise, queue latency, topology, calibration drift, or sampling error.
3. No quantum advantage has been demonstrated.
4. Current risk weights and approval thresholds are heuristic unless a calibration protocol is produced.
5. A fixed quantum break year is scientifically unreliable and has been removed from the revised design.
6. Ed25519 is not post-quantum.
7. Public intrusion datasets may contain artifacts and may not represent modern HPC traffic.
8. Conformal behavior can degrade under distribution shift and requires recalibration/adaptation.
9. Human approval improves safety but may add response latency.
10. HPC scheduler/workload integration must be made more explicit and experimentally validated.
11. The earlier project architecture is broader than the currently demonstrated system.
12. Some project-reported performance values require reproducible reruns and unified definitions.
13. Earlier literature counts and novelty statements require audit before academic publication.

---

# 42. Future Research Roadmap

## Stage 1: Mathematical correctness

- validate QUBO matrix construction,
- encode inequality constraints rigorously,
- test all feasible/infeasible plans against exact search,
- publish unit tests for known toy instances.

## Stage 2: HPC context integration

- integrate scheduler/job metadata,
- add checkpoint-aware disruption costs,
- implement job-progress-sensitive action selection,
- create repeatable HPC-inspired attack scenarios.

## Stage 3: Parameter calibration

- run sensitivity analysis,
- hold tabletop exercises with security/HPC stakeholders,
- replace heuristic thresholds with documented policy/calibration values.

## Stage 4: Scale optimization

- increase to 20-50+ binary decisions,
- add resource/action dependencies,
- measure exact-search infeasibility onset,
- compare MILP/CP-SAT, advanced heuristics, annealing, and QAOA.

## Stage 5: Hardware-aware quantum testing

When authorized and useful:

- run small instances on available quantum hardware/cloud paths,
- measure queue time, shots, topology constraints, noise, feasible-solution rate,
- test error mitigation,
- make no speedup claim without rigorous matched baselines.

## Stage 6: PQC migration experiments

- continuous crypto inventory,
- migration-readiness scoring,
- ML-KEM service/key-establishment prototype,
- ML-DSA/SLH-DSA audit-signature experiments,
- measure latency, message size, key/certificate management cost.

## Stage 7: Production-oriented hardening

- production HPC scheduler connector,
- least-privilege service identities,
- policy versioning,
- secrets management,
- observability,
- disaster/rollback testing,
- signed release artifacts.

---

# 43. Ethics and Safety

QGuard-HPC is a defensive research project.

Required principles:

- use isolated RFC1918 ranges,
- deny public egress during attack simulation,
- use synthetic/dummy credentials and data,
- do not create weaponized payloads,
- keep high-impact actions governed,
- do not fabricate benchmark results,
- label simulator results as simulation,
- preserve negative results,
- distinguish project-reported evidence from external literature,
- record model and policy versions,
- avoid unjustified claims about physical quantum systems.

---

# 44. Terminology Guide

| Preferred term | Avoid |
|---|---|
| 4D decoupled risk representation | 4D statistically independent/orthogonal risk |
| Project-reported prototype result | Proven production performance |
| Local QAOA statevector simulation | Quantum speedup |
| Experimental quantum response optimizer | Quantum IDS |
| Cryptographic exposure / migration risk | Quantum break in 2030 |
| Human-in-the-loop lead approval | Two-person authorization, unless actually enforced |
| Project contribution | First-ever / zero prior work |
| HPC-inspired isolated cyber-range | Production HPC deployment, unless actually deployed |
| Policy/prototype threshold | Calibrated threshold, unless calibration is documented |

---

# 45. Final Demonstration Narrative

A strong demo should follow one incident end to end.

### Incident

Suspicious outbound traffic is detected from an HPC GPU compute node.

### Detection

Suricata/Zeek and the classical ML layer produce high-confidence threat evidence.

### HPC context

The node is running a high-priority long-duration training workload that is almost complete and has consumed significant GPU time.

### Crypto context

The session/service uses legacy public-key cryptography and handles research data with a long confidentiality lifetime.

### Candidate actions

- block malicious source/destination,
- throttle traffic,
- revoke compromised credential,
- sandbox/isolate process,
- checkpoint then isolate node,
- immediate node isolation,
- terminate workload.

### Decision

The planner compares mitigation against disruption and may prefer a targeted combination such as:

> `block_source + revoke_credentials`

rather than immediately terminating or isolating the whole compute node.

### Governance

If a selected action exceeds the configured high-impact threshold, the plan becomes `PENDING_APPROVAL`.

### Execution

The authorized action is executed through the appropriate connector, then verified.

### Audit

QGuard records:

- evidence,
- context,
- risk values,
- candidate actions,
- solver result,
- policy decision,
- approver,
- execution result,
- hash-chain state,
- digital signature.

This one scenario explains the complete project more clearly than a long generic architecture description.

---

# 46. Viva-Ready Answer: “What Exactly Is QGuard-HPC?”

> **QGuard-HPC is an HPC-aware cybersecurity response framework. Real-time threat detection stays classical using network telemetry, rules, and machine learning. After a threat is detected, QGuard adds HPC workload context and cryptographic exposure, keeps threat probability, operational impact, crypto exposure, and response disruption as separate decision dimensions, and formulates candidate responses as a constrained optimization problem. We compare exact, greedy, and experimental QAOA solvers. High-impact actions require human approval before controlled execution, and the complete decision is recorded in a tamper-evident audit trail. The project does not claim quantum intrusion detection or quantum speedup; its research focus is low-disruption, context-aware response selection for HPC environments.**

---

# 47. Immediate Action Items Before the Next Review

- [ ] Rename/reframe the project consistently as HPC-aware governed response.
- [ ] Make HPC scheduler/job/workload context visible in architecture and experiments.
- [ ] Replace “independent/orthogonal” with “decoupled/separate” risk dimensions.
- [ ] Remove `T_break = 2030` from all slides, code comments, diagrams, and formulas.
- [ ] Replace “calibrated” labels unless calibration evidence exists.
- [ ] Add parameter sensitivity experiments.
- [ ] Resolve single-approver vs two-person authorization in code and slides.
- [ ] Fix and independently test repository access.
- [ ] Add commit/tag to all demonstrated evidence.
- [ ] Reduce literature review to focused traceable sources.
- [ ] Audit any “122 papers” claim and remove it if not fully defensible.
- [ ] Remove unsupported “100,000 alerts/day” unless a verified citation is shown.
- [ ] Visually mark architecture components as implemented / partial / future.
- [ ] Re-run solver benchmark and resolve inconsistent constraint-adherence numbers.
- [ ] Re-run model metrics with saved dataset hashes and split IDs.
- [ ] Add one HPC-specific end-to-end demo scenario.
- [ ] Add stronger classical optimization baseline (MILP/CP-SAT) for the next research stage.
- [ ] Update README, project.md, slides, poster, and report so they tell the same story.

---

# 48. Source Alignment Notes

This specification was consolidated from the uploaded project materials:

1. **QGuard Technical & Market Overview** - classical fast path, 4D risk, QUBO/QAOA optimization, governance, market positioning, evidence boundaries.
2. **QGuard Major Project Review deck** - research questions, objectives, architecture, algorithms, prototype metrics, verification gates, repository-path claims.
3. **QGuard Research & Quantum Documentation** - evidence interpretation, quantum/PQC separation, defensible contribution, limitations, verification and future roadmap.
4. **QGuard QML-Based Packet-Level Malware Detection and Post-Quantum Defense Simulation for HPC Systems** - original HPC motivation, HPC target environment, workload-aware context, packet-to-decision framing, earlier QML proposal.
5. **QGuard BTech presentation PDF** - condensed review content, mathematical formulas, metrics, gate status, solver comparison.
6. **Faculty review feedback** - HPC scope drift, AI-heavy deck, excessive literature detail, approval inconsistency, inaccessible code link, invalid independence claim, arbitrary parameters, fixed break-date issue, unsupported alert-volume claim, oversized architecture, 122-paper concern, and novelty caution.

## Important distinction

Where earlier source material conflicts with the revised specification, the corrections are intentional and explicit. In particular:

- HPC is restored as the application domain.
- QML detection is moved to exploratory/future work rather than the main current path.
- the 4D model is described as decoupled, not statistically independent.
- the fixed 2030 quantum break date is removed.
- current weights/thresholds are treated as prototype parameters pending calibration.
- human authorization is described as lead-approver HITL unless two-person enforcement is actually implemented.
- small-statevector QAOA evidence is not presented as quantum advantage.
- literature and novelty claims are bounded to what can be reproduced and defended.

---

# 49. Project Status Label

The most accurate current label is:

> **Research prototype: classical HPC-aware threat detection and context enrichment with constrained response optimization, experimental local-QAOA benchmarking, governed containment, and tamper-evident audit; broader HPC integration and production validation remain in progress.**

---

# 50. Final Positioning

The project should no longer be described as:

> “A quantum AI system that detects cyberattacks and protects everything.”

The technically coherent positioning is:

> **QGuard-HPC is a governed decision layer for HPC cyber defense. Existing sensors detect suspicious activity; QGuard adds workload and cryptographic context, estimates the disruption of candidate responses, uses constrained optimization to select a safer action portfolio, requires authorization when impact is high, and records the result as auditable evidence. Quantum computing is used only as an experimental asynchronous solver for the response-planning problem.**

That statement should remain consistent across the repository, presentation, poster, report, viva, and future paper.
