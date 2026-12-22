# QGuard-HPC

**HPC-Aware Governed Cyber Defense with Post-Quantum Risk and Hybrid Response Optimization**

> **Repository Scope Note:** This public repository hosts the canonical **QGuard-HPC** engineering specification, research paper, literature review, synopsis, and presentation generation assets. The team's earlier runtime prototype repository (`Niruuu2005/QGuard_QARP`) is currently inaccessible; once mirrored/restored, the Python/Docker source packages can be merged into this repository.

## Overview

QGuard-HPC is an HPC-aware cyber-defense decision and governance framework designed to sit **between threat detection and response execution**. Rather than blindly terminating compute jobs or isolating shared HPC/AI nodes, QGuard-HPC evaluates response disruption alongside threat evidence and cryptographic exposure to select safe, governed containment actions.

## Key Architecture & Research Components

1. **Classical Threat Detection:** Combines Suricata/Zeek network telemetry, deterministic rules, and tabular ML anomaly scoring with abstention/uncertainty handling.
2. **HPC Workload & Asset Context:** Incorporates node role, running job state, priority, checkpointability, and operational criticality.
3. **Cryptographic Exposure Context:** Assesses legacy RSA/ECC/classical-DH posture, certificate/key inventory, data lifetime, and post-quantum (PQC) migration readiness.
4. **4D Decoupled Risk Representation:** Models threat likelihood, operational impact, cryptographic exposure, and response disruption independently.
5. **Constrained Response Optimization:** Encodes defensive actions as binary variables and benchmarks exact classical search, greedy heuristics, and local QUBO/QAOA simulation.
6. **Human-Governed Execution & Auditability:** Enforces human approval gates for high-impact actions, reversible containment/rollback, and SHA-256 hash-chained / Ed25519-signed audit logs.

## Repository Contents

- [`docs/project-3.md`](docs/project-3.md) — Consolidated canonical engineering specification and design review matrix
- [`docs/qguard_paper.pdf`](docs/qguard_paper.pdf) — Research paper
- [`docs/Qguard_literature_review.pdf`](docs/Qguard_literature_review.pdf) — Literature review
- [`docs/QGuard_Synopsis.pdf`](docs/QGuard_Synopsis.pdf) — Project synopsis
- [`docs/QGuard-HPC_Presentation.pptx`](docs/QGuard-HPC_Presentation.pptx) & [`docs/QGuard-HPC_Presentation.pdf`](docs/QGuard-HPC_Presentation.pdf) — Presentation decks
- [`scripts/generate_qguard_ppt.py`](scripts/generate_qguard_ppt.py) & [`scripts/md_to_ppt.py`](scripts/md_to_ppt.py) — Python deck generation utilities

## Credits & Academic Context

- **Institution:** Pimpri Chinchwad College of Engineering (PCCOE), Department of Computer Engineering
- **Team:** Niraj Patil, Atharva Patil, Rupal Patil, Rutuja Jagtap
- **Academic Guide:** Dr. Sonali Patil
- **Industry Association:** Fujitsu Global (Guide: Prakalp Somwanshi)
