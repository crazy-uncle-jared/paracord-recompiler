# Mechanical engineering protocol

Context: Clown School of Tacticool Wizardry. Jared is product owner and chief engineer. This repository is the source of truth.

## Non-negotiable workflow
1. Read README, requirements, decisions, and approval state before doing design work.
2. Research prior art and commodity components; link sources and distinguish evidence from guesses. Respect third-party licenses; do not copy designs without permission.
3. Propose competing **2D concept sketches**. Identify stationary guides, moving parts, feed direction, active-loop retention, and assumptions. Ask owner to select a concept. Do not skip this gate.
4. For the selected concept, document a complete operating cycle: cord capture, retention, pull-through, release, new-loop retention, tension/feed and reset. Model kinematics where useful; establish collision/clearance and timing checks. Do not claim the flexible cord is simulated by rigid-link diagrams.
5. Present dimensioned orthographic drawings, critical clearances, interfaces, measurement assumptions, BOM and prototype test plan. Ask explicitly for CAD authorization. General project approval, a concept selection, or a request to research does NOT authorize CAD.
6. Record the actual owner approval and approved revision in docs/approval.json and docs/decisions.md. Until then, do not generate .scad, STLs, 3MF files or fabrication-ready CAD geometry. If the scope/geometry materially changes, return to the approval gate.
7. After approval: create parametric, modular OpenSCAD. Centralize dimensions (mm), use meaningful names, and separate assemblies from printable parts. Avoid hardcoded duplicate dimensions.
8. Render actual CAD geometry (assembled, exploded, orthographic and cross-section where useful), inspect it, and obtain owner approval before printing. Automated exports are evidence of compilation only; they do not certify function or safety.
9. Print the smallest coupon/fixture necessary, measure, test, log failures and iterate. Do not advance maturity without evidence. Never mark physically tested unless the owner provides physical test results.

## Defaults and boundaries
- Bambu A1 Mini; nominal 180 × 180 × 180 mm envelope (leave space for brim and fixtures). Measure actual tolerance with coupons.
- Printed first, inexpensive commodity hardware second; use metal where printed parts are unreliable, wear-prone or unsafe.
- Nominal 4 mm / 550 paracord; measure actual diameter and bend behavior. Start with single strand chain sinnet, but compare alternatives.
- Hand crank first; motorization only after reliable manual operation.
- Minimize pinch points, sharp edges and stored energy. Provide guards/clearance, stall recovery, adult-supervised testing, and non-life-safety labeling.
- No student operation without physical testing and explicit adult safety review. Do not treat a wearable cord loop as harmless, especially for young children.
- Keep public repo free of personal data, credentials, unpublished personal photos, and school participant identities.
- Keep work incremental, reproducible, and documented. Avoid speculative architecture and generated binary files in Git. Export via CI artifacts.
- Make no unsupported claims about performance, safety or compatibility.

## Maturity
L0 concept; L1 owner-approved concept; L2 dimensioned design and kinematics reviewed (record limitations); L3 actual CAD rendered and inspected; L4 physical part printed; L5 functional tests passed; L6 adult-reviewed student-use approval. Approval to generate CAD is a separate named gate between L2 and L3. A maturity level is earned, not asserted.
