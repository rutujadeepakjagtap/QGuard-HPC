import collections
import collections.abc
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.enum.text import PP_ALIGN
from pptx.dml.color import RGBColor  # type: ignore

def create_presentation():
    prs = Presentation("Review 1A PPT (1).pptx")
    
    # Delete existing slides from the template
    xml_slides = prs.slides._sldIdLst
    slides = list(xml_slides)
    for slide in slides:
        xml_slides.remove(slide)

    # Define slide layouts
    TITLE_SLIDE = 1
    BULLET_SLIDE = 1
    TWO_COLUMN_SLIDE = 6
    BLANK_SLIDE = 0

    # --------------------------------------------------
    # SLIDE 1 — TITLE
    # --------------------------------------------------
    slide = prs.slides.add_slide(prs.slide_layouts[TITLE_SLIDE])
    title = slide.shapes.title
    subtitle = slide.placeholders[1]

    title.text = "QGuard-HPC"
    title.text_frame.paragraphs[0].font.bold = True
    title.text_frame.paragraphs[0].font.size = Pt(44)
    
    subtitle.text = (
        "HPC-Aware Governed Cyber Defense with Post-Quantum Risk and Hybrid Response Optimization\n\n"
        "[Institute Name]\n"
        "[Department]\n\n"
        "Team Members: [Student Name (PRN)], [Student Name (PRN)]\n"
        "Guide: [Dr. Name]\n\n"
        "\"From threat detection to low-disruption, human-governed response for HPC environments.\""
    )

    # --------------------------------------------------
    # SLIDE 2 — PROBLEM STATEMENT
    # --------------------------------------------------
    slide = prs.slides.add_slide(prs.slide_layouts[BULLET_SLIDE])
    slide.shapes.title.text = "Problem Statement"
    tf = slide.placeholders[1].text_frame
    tf.text = "Modern HPC systems run:"
    
    p = tf.add_paragraph()
    p.text = "Scientific simulations, AI training jobs, GPU-intensive workloads, confidential research, shared storage, long-running compute jobs."
    p.level = 1

    p = tf.add_paragraph()
    p.text = "A security response may stop an attack but may also destroy valuable computation."
    p.level = 0
    p.font.bold = True

    p = tf.add_paragraph()
    p.text = "Example:"
    p.level = 0

    p = tf.add_paragraph()
    p.text = "\"A compute node is running a 30-hour GPU training job. At hour 28, suspicious outbound traffic is detected. Immediately isolating the node may stop the threat, but it may also destroy almost 28 hours of computation.\""
    p.level = 1
    p.font.italic = True

    p = tf.add_paragraph()
    p.text = "Research Problem:"
    p.level = 0
    p.font.bold = True

    p = tf.add_paragraph()
    p.text = "\"How can an HPC environment detect suspicious activity, understand workload and cryptographic context, and choose an effective defense response without unnecessarily disrupting critical computation?\""
    p.level = 1
    p.font.bold = True
    p.font.color.rgb = RGBColor(0, 51, 102)

    # --------------------------------------------------
    # SLIDE 3 — TRADITIONAL APPROACH VS QGUARD
    # --------------------------------------------------
    slide = prs.slides.add_slide(prs.slide_layouts[TWO_COLUMN_SLIDE])
    slide.shapes.title.text = "Traditional Approach vs QGuard"
    
    tf_left = slide.placeholders[1].text_frame
    tf_left.text = "Traditional Approach"
    
    p = tf_left.add_paragraph()
    p.text = "Detection → alert → fixed playbook → isolation/blocking"
    p.level = 1
    p.font.bold = True

    p = tf_left.add_paragraph()
    p.text = "Problems:"
    p.level = 0
    
    for prob in ["Little workload context", "Response may be too disruptive", "Cryptographic exposure separate", "Limited optimization", "Audit/governance may be disconnected"]:
        p = tf_left.add_paragraph()
        p.text = prob
        p.level = 1

    tf_right = slide.placeholders[2].text_frame
    tf_right.text = "QGuard Approach"
    
    p = tf_right.add_paragraph()
    p.text = "Detection → HPC/context enrichment → crypto exposure → risk representation → candidate actions → optimization → policy/approval → controlled execution → audit"
    p.level = 1
    p.font.bold = True

    p = tf_right.add_paragraph()
    p.text = "Note: QGuard investigates an integrated decision workflow not usually evaluated end-to-end in the project’s reviewed systems."
    p.level = 0
    p.font.italic = True

    # --------------------------------------------------
    # SLIDE 4 — WHERE QGUARD LIES
    # --------------------------------------------------
    slide = prs.slides.add_slide(prs.slide_layouts[BLANK_SLIDE])
    txbox = slide.shapes.add_textbox(Inches(0.5), Inches(0.5), Inches(9), Inches(1))
    txbox.text_frame.text = "Where QGuard Lies"
    txbox.text_frame.paragraphs[0].font.size = Pt(36)

    # Add 3 boxes to represent the architecture layers
    top_box = slide.shapes.add_shape(1, Inches(1), Inches(1.5), Inches(8), Inches(1.2))
    top_box.fill.solid()
    top_box.fill.fore_color.rgb = RGBColor(220, 230, 242)
    tf = top_box.text_frame
    tf.text = "EXISTING DETECTION SYSTEMS\nSuricata • Zeek • Rules • ML • Identity logs • HPC scheduler telemetry"
    tf.paragraphs[0].font.bold = True
    tf.paragraphs[0].font.color.rgb = RGBColor(0, 0, 0)
    tf.paragraphs[1].font.color.rgb = RGBColor(0, 0, 0)

    mid_box = slide.shapes.add_shape(1, Inches(1), Inches(3.2), Inches(8), Inches(1.5))
    mid_box.fill.solid()
    mid_box.fill.fore_color.rgb = RGBColor(184, 204, 228)
    tf = mid_box.text_frame
    tf.text = "QGUARD DECISION LAYER\nIncident correlation • HPC context • Crypto exposure\n4D risk representation • Response optimization • Governance"
    tf.paragraphs[0].font.bold = True
    tf.paragraphs[0].font.color.rgb = RGBColor(0, 0, 0)
    tf.paragraphs[1].font.color.rgb = RGBColor(0, 0, 0)
    tf.paragraphs[2].font.color.rgb = RGBColor(0, 0, 0)

    bot_box = slide.shapes.add_shape(1, Inches(1), Inches(5.2), Inches(8), Inches(1.2))
    bot_box.fill.solid()
    bot_box.fill.fore_color.rgb = RGBColor(220, 230, 242)
    tf = bot_box.text_frame
    tf.text = "EXISTING EXECUTION SYSTEMS\nFirewall • IAM • Docker / Kubernetes • Scheduler • Network controls"
    tf.paragraphs[0].font.bold = True
    tf.paragraphs[0].font.color.rgb = RGBColor(0, 0, 0)
    tf.paragraphs[1].font.color.rgb = RGBColor(0, 0, 0)

    txbox = slide.shapes.add_textbox(Inches(0.5), Inches(6.6), Inches(9), Inches(1))
    tf = txbox.text_frame
    tf.text = "Main statement: QGuard does not replace detection or enforcement tools. It connects them through context-aware response planning."
    tf.paragraphs[0].font.bold = True
    tf.paragraphs[0].font.italic = True
    tf.paragraphs[0].alignment = PP_ALIGN.CENTER

    # --------------------------------------------------
    # SLIDE 5 — RESEARCH QUESTION
    # --------------------------------------------------
    slide = prs.slides.add_slide(prs.slide_layouts[BULLET_SLIDE])
    slide.shapes.title.text = "Research Questions"
    tf = slide.placeholders[1].text_frame
    
    p = tf.add_paragraph()
    p.text = "Primary Research Question:"
    p.level = 0
    p.font.bold = True

    p = tf.add_paragraph()
    p.text = "\"Can an HPC-aware cyber-defense framework select effective security responses while minimizing unnecessary disruption to critical workloads?\""
    p.level = 1
    p.font.italic = True

    p = tf.add_paragraph()
    p.text = "Supporting Questions:"
    p.level = 0
    p.font.bold = True

    qs = [
        "RQ1: How can threat evidence be enriched with HPC workload and cryptographic context?",
        "RQ2: How can response actions be selected under security benefit, disruption, conflict, and policy constraints?",
        "RQ3: How do exact, greedy, and QAOA-based solvers compare on the same response-selection problem?"
    ]
    for q in qs:
        p = tf.add_paragraph()
        p.text = q
        p.level = 1

    # --------------------------------------------------
    # SLIDE 6 — OBJECTIVES
    # --------------------------------------------------
    slide = prs.slides.add_slide(prs.slide_layouts[BULLET_SLIDE])
    slide.shapes.title.text = "Objectives"
    tf = slide.placeholders[1].text_frame
    tf.text = "Project Objectives:"
    
    objs = [
        "1. HPC-aware telemetry and threat detection",
        "2. Contextual risk representation",
        "3. Disruption-aware response optimization",
        "4. Governed and auditable containment"
    ]
    for obj in objs:
        p = tf.add_paragraph()
        p.text = obj
        p.level = 1
        p.font.size = Pt(28)

    # --------------------------------------------------
    # SLIDE 7 — SCOPE
    # --------------------------------------------------
    slide = prs.slides.add_slide(prs.slide_layouts[TWO_COLUMN_SLIDE])
    slide.shapes.title.text = "Scope of the Project"
    
    tf_left = slide.placeholders[1].text_frame
    tf_left.text = "IN SCOPE"
    in_scope = [
        "Isolated HPC-inspired cyber-range",
        "Suricata/Zeek telemetry",
        "Classical ML detection",
        "Anomaly / uncertainty evidence",
        "HPC workload metadata",
        "Crypto exposure / CBOM",
        "Constrained QUBO response planning",
        "Exact / greedy / local QAOA comparison",
        "RBAC approval",
        "Reversible Docker containment",
        "Signed audit trail"
    ]
    for item in in_scope:
        p = tf_left.add_paragraph()
        p.text = item
        p.level = 1
        p.font.size = Pt(18)

    tf_right = slide.placeholders[2].text_frame
    tf_right.text = "OUT OF SCOPE"
    out_scope = [
        "Live Internet attack testing",
        "Uncontained malware",
        "Quantum IDS",
        "Quantum supremacy / advantage claims",
        "Production-scale HPC deployment",
        "Autonomous destructive actions",
        "Prediction of a fixed quantum break date"
    ]
    for item in out_scope:
        p = tf_right.add_paragraph()
        p.text = item
        p.level = 1
        p.font.size = Pt(18)

    # --------------------------------------------------
    # SLIDE 8 — LITERATURE + RESEARCH GAP
    # --------------------------------------------------
    slide = prs.slides.add_slide(prs.slide_layouts[BULLET_SLIDE])
    slide.shapes.title.text = "Literature & Research Gap"
    tf = slide.placeholders[1].text_frame
    
    p = tf.add_paragraph()
    p.text = "Foundational Literature:"
    p.level = 0
    p.font.bold = True

    refs = [
        "Sommer & Paxson: Operational challenges of ML-based NIDS",
        "Suricata / Zeek: Network telemetry and rule-based monitoring",
        "Gradient boosting / Conformal prediction: Structured flow detection & uncertainty",
        "NIST FIPS 203/204/205: PQ migration & standards",
        "Glover / Farhi et al.: QUBO formulation and QAOA",
        "NIST SP 800-207: Policy/governance context"
    ]
    for ref in refs:
        p = tf.add_paragraph()
        p.text = ref
        p.level = 1
        p.font.size = Pt(18)

    p = tf.add_paragraph()
    p.text = "Research Gap:"
    p.level = 0
    p.font.bold = True

    p = tf.add_paragraph()
    p.text = "\"Existing work usually studies threat detection, cryptographic migration, optimization, and response governance separately. QGuard-HPC evaluates how these components can be connected into a single HPC-aware response-decision workflow.\""
    p.level = 1
    p.font.italic = True
    p.font.color.rgb = RGBColor(128, 0, 0)

    # --------------------------------------------------
    # SLIDE 9 — SYSTEM ARCHITECTURE
    # --------------------------------------------------
    slide = prs.slides.add_slide(prs.slide_layouts[BULLET_SLIDE])
    slide.shapes.title.text = "System Architecture"
    tf = slide.placeholders[1].text_frame
    
    tf.text = "End-to-End Workflow:"
    
    flow = [
        "HPC Environment",
        "Telemetry Sources & Normalization",
        "Classical Detection & Incident Correlation",
        "HPC + Crypto Context Enrichment",
        "4D Risk Representation",
        "Candidate Response Actions",
        "QUBO Formulation (Exact / Greedy / QAOA solvers)",
        "Governance (Policy Check / RBAC)",
        "Controlled Execution & Audit"
    ]
    for item in flow:
        p = tf.add_paragraph()
        p.text = item
        p.level = 1
        p.font.size = Pt(18)

    p = tf.add_paragraph()
    p.text = "Note: Modules strictly separate Implemented Prototype vs Planned Future elements."
    p.level = 0
    p.font.italic = True
    p.font.size = Pt(16)

    # --------------------------------------------------
    # SLIDE 10 — HPC-SPECIFIC USE CASE
    # --------------------------------------------------
    slide = prs.slides.add_slide(prs.slide_layouts[BULLET_SLIDE])
    slide.shapes.title.text = "HPC-Specific Use Case"
    tf = slide.placeholders[1].text_frame
    
    details = [
        ("Compute node", "node-12"),
        ("Job", "30-hour AI training task (90% complete)"),
        ("Resources", "8 GPUs"),
        ("Security observation", "Suspicious outbound connection + abnormal authentication pattern"),
        ("Crypto", "Legacy RSA/ECC usage detected for a sensitive communication path")
    ]
    for key, val in details:
        p = tf.add_paragraph()
        p.text = f"{key}: {val}"
        p.level = 0
        p.font.size = Pt(18)

    p = tf.add_paragraph()
    p.text = "Traditional response:"
    p.level = 0
    p.font.bold = True
    p = tf.add_paragraph()
    p.text = "Isolate node → High workload disruption."
    p.level = 1
    p.font.size = Pt(18)

    p = tf.add_paragraph()
    p.text = "QGuard evaluates alternatives:"
    p.level = 0
    p.font.bold = True
    p = tf.add_paragraph()
    p.text = "May recommend: block source + revoke credential (keeping node isolation available if necessary)."
    p.level = 1
    p.font.size = Pt(18)

    p = tf.add_paragraph()
    p.text = "\"In this illustrative scenario, a lower-disruption response can be preferred if it satisfies the security and policy constraints.\""
    p.level = 0
    p.font.italic = True
    p.font.size = Pt(18)

    # --------------------------------------------------
    # SLIDE 11 — 4D RISK MODEL
    # --------------------------------------------------
    slide = prs.slides.add_slide(prs.slide_layouts[BULLET_SLIDE])
    slide.shapes.title.text = "Four-Dimensional Decoupled Risk Representation"
    tf = slide.placeholders[1].text_frame
    
    p = tf.add_paragraph()
    p.text = "r(a) = [p_T, I_O, E_Q, D(a)]ᵀ"
    p.level = 0
    p.font.bold = True

    params = [
        ("p_T: Threat likelihood", "How strongly available evidence suggests malicious activity. (Derived from detector outputs)"),
        ("I_O: Operational impact", "How important the affected HPC resource/workload is. (Prototype definition)"),
        ("E_Q: Post-quantum cryptographic exposure", "How exposed the affected asset/session is to cryptographic migration risk. (Prototype definition)"),
        ("D(a): Response disruption", "How much operational disruption would result from candidate action a. (Prototype policy parameter)")
    ]
    for name, desc in params:
        p = tf.add_paragraph()
        p.text = name
        p.level = 0
        p.font.bold = True
        p.font.size = Pt(18)
        p = tf.add_paragraph()
        p.text = desc
        p.level = 1
        p.font.size = Pt(16)

    # --------------------------------------------------
    # SLIDE 12 — EXPLAIN THE RISK MODEL USING THE HPC EXAMPLE
    # --------------------------------------------------
    slide = prs.slides.add_slide(prs.slide_layouts[BULLET_SLIDE])
    slide.shapes.title.text = "Risk Model in Action (HPC Scenario)"
    tf = slide.placeholders[1].text_frame

    scen = [
        "Threat evidence: High",
        "Job: 90% complete",
        "Operational importance: High",
        "Legacy crypto exposure: Moderate/high"
    ]
    for s in scen:
        p = tf.add_paragraph()
        p.text = s
        p.level = 0
        p.font.size = Pt(18)

    p = tf.add_paragraph()
    p.text = "Comparing Disruption D(a):"
    p.level = 0
    p.font.bold = True
    
    actions = [
        "block malicious source: D(a) low",
        "revoke credential: D(a) moderate",
        "isolate node: D(a) high",
        "terminate job: D(a) very high"
    ]
    for a in actions:
        p = tf.add_paragraph()
        p.text = a
        p.level = 1
        p.font.size = Pt(18)

    p = tf.add_paragraph()
    p.text = "\"The four values are not automatically collapsed into one magic score. They are preserved as separate decision inputs so the optimizer and policy layer can reason about trade-offs explicitly.\""
    p.level = 0
    p.font.italic = True
    p.font.size = Pt(18)

    # --------------------------------------------------
    # SLIDE 13 — QUBO RESPONSE PLANNER
    # --------------------------------------------------
    slide = prs.slides.add_slide(prs.slide_layouts[BULLET_SLIDE])
    slide.shapes.title.text = "QUBO Response Planner"
    tf = slide.placeholders[1].text_frame
    
    p = tf.add_paragraph()
    p.text = "Optimization Goal:"
    p.level = 0
    p.font.bold = True
    p = tf.add_paragraph()
    p.text = "\"Choose the combination of actions that reduces threat while minimizing cost and operational disruption, without violating policy constraints.\""
    p.level = 1
    p.font.size = Pt(18)

    p = tf.add_paragraph()
    p.text = "Objective Function:"
    p.level = 0
    p.font.bold = True
    p = tf.add_paragraph()
    p.text = "minimize (Security Residual + Response Cost + Operational Disruption + Conflict Penalties + Constraint Penalties)"
    p.level = 1
    p.font.size = Pt(18)

    p = tf.add_paragraph()
    p.text = "QUBO Form: min xᵀ Q x, x ∈ {0,1}ⁿ"
    p.level = 0
    p.font.bold = True

    p = tf.add_paragraph()
    p.text = "Parameters Used:"
    p.level = 0
    p.font.bold = True
    
    params2 = [
        "C_i (Execution cost), R_i (Threat-reduction benefit), D_i (Disruption)",
        "P_ij (Pairwise conflict penalty), γ (Penalty strength), D_max (Maximum permitted disruption)"
    ]
    for param in params2:
        p = tf.add_paragraph()
        p.text = param
        p.level = 1
        p.font.size = Pt(16)

    # --------------------------------------------------
    # SLIDE 14 — QAOA EXPLAINED SIMPLY
    # --------------------------------------------------
    slide = prs.slides.add_slide(prs.slide_layouts[BULLET_SLIDE])
    slide.shapes.title.text = "QAOA Explained Simply"
    tf = slide.placeholders[1].text_frame

    p = tf.add_paragraph()
    p.text = "QAOA is NOT used to inspect packets. QAOA is tested as one solver for the response-selection optimization problem."
    p.level = 0
    p.font.bold = True
    p.font.size = Pt(20)
    p.font.color.rgb = RGBColor(128, 0, 0)

    p = tf.add_paragraph()
    p.text = "Steps:"
    p.level = 0
    
    steps = [
        "1. Convert actions into binary variables.",
        "2. Encode the response cost as QUBO.",
        "3. QAOA searches for low-cost action combinations.",
        "4. Compare its result with classical baselines."
    ]
    for s in steps:
        p = tf.add_paragraph()
        p.text = s
        p.level = 1
        p.font.size = Pt(18)

    p = tf.add_paragraph()
    p.text = "Equation: |ψ(γ,β)> = U_B(β) U_C(γ) |+>ⁿ"
    p.level = 0
    p.font.bold = True

    p = tf.add_paragraph()
    p.text = "Current experiment uses a LOCAL STATEVECTOR SIMULATOR. Therefore: no hardware noise, no QPU queue latency, no claim of quantum speedup, no claim of quantum advantage."
    p.level = 0
    p.font.italic = True
    p.font.size = Pt(16)

    # --------------------------------------------------
    # SLIDE 15 — GOVERNANCE AND AUDIT
    # --------------------------------------------------
    slide = prs.slides.add_slide(prs.slide_layouts[BULLET_SLIDE])
    slide.shapes.title.text = "Governance and Audit"
    tf = slide.placeholders[1].text_frame

    p = tf.add_paragraph()
    p.text = "Optimization recommendation ≠ automatic execution."
    p.level = 0
    p.font.bold = True
    p.font.size = Pt(24)
    p.font.color.rgb = RGBColor(128, 0, 0)

    p = tf.add_paragraph()
    p.text = "Governance Flow:"
    p.level = 0

    flow2 = [
        "Recommended action",
        "↓",
        "Policy check",
        "↓",
        "If Low impact → Permitted directly",
        "If High impact → PENDING_APPROVAL",
        "↓",
        "Authorized lead approver",
        "↓",
        "Approve / Reject",
        "↓",
        "Execute → Verify / Rollback → Audit"
    ]
    for s in flow2:
        p = tf.add_paragraph()
        p.text = s
        p.level = 1
        p.font.size = Pt(16)

    # --------------------------------------------------
    # SLIDE 16 — CONCLUSION
    # --------------------------------------------------
    slide = prs.slides.add_slide(prs.slide_layouts[BULLET_SLIDE])
    slide.shapes.title.text = "Conclusion"
    tf = slide.placeholders[1].text_frame

    conc = [
        "QGuard-HPC provides a contextual bridge between threat detection and response execution.",
        "By treating threat probability, operational impact, crypto exposure, and response disruption as separate dimensions, the system makes explicit, tunable trade-offs.",
        "Formulating the response selection as a QUBO problem allows evaluation across exact, greedy, and quantum-inspired (QAOA) solvers.",
        "A rigid governance framework ensures that high-disruption actions require human-in-the-loop approval, securing HPC workflows from automated destructive responses."
    ]
    for c in conc:
        p = tf.add_paragraph()
        p.text = c
        p.level = 0
        p.font.size = Pt(20)

    # --------------------------------------------------
    # SLIDE 17 — THANK YOU
    # --------------------------------------------------
    slide = prs.slides.add_slide(prs.slide_layouts[BLANK_SLIDE])
    txbox = slide.shapes.add_textbox(Inches(0.5), Inches(3), Inches(9), Inches(1.5))
    tf = txbox.text_frame
    tf.text = "Thank You\n\nQuestions?"
    tf.paragraphs[0].font.size = Pt(44)
    tf.paragraphs[0].font.bold = True
    tf.paragraphs[0].alignment = PP_ALIGN.CENTER
    tf.paragraphs[2].font.size = Pt(32)
    tf.paragraphs[2].alignment = PP_ALIGN.CENTER

    prs.save('QGuard-HPC_Presentation.pptx')
    print("Presentation generated successfully: QGuard-HPC_Presentation.pptx")

if __name__ == '__main__':
    create_presentation()
