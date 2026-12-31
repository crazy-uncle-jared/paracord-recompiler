# Reusable mechanical project starter
Use this structure for subsequent school engineering projects. This document is a reusable checklist, not a GitHub template repository setting.

1. Establish a mission statement, public/private visibility, license, printer and materials, intended learner/operator, non-goals and safety boundary.
2. Create README, AGENTS.md, requirements.md, BOM.csv, docs/{prior-art,decisions,test-results,project-template}.md and docs/approval.json; adapt labels and requirements.
3. Create sketches/, simulations/, cad/parts/, renders/, stl/, scripts/, and .github/workflows/. Make placeholder READMEs rather than speculative CAD.
4. Require competing annotated concepts, select one with owner approval, propose a kinematic sequence and inspect swept clearances.
5. Require owner to approve revision-specific dimensioned geometry before generating CAD. Record evidence in the approval state and decision log.
6. Export only approved top-level CAD entry points via CI. Review the actual results, then seek print approval.
7. Print/test smallest useful component; keep traceable test records. Graduate maturity only with evidence.
8. Review hazards before student operation. Store no participant-identifying information in public repositories.

Use document and drawing revisions tied to commits, and keep open questions in GitHub issues. Include source links and licenses in the prior-art record.
