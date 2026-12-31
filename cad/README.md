# CAD — intentionally empty
No .scad or fabrication geometry is authorized yet.

After the owner approves a revision-specific dimensioned design:
- Use parameters.scad for shared measured inputs (mm), independent files in parts/, and assembly.scad for fit review.
- Use top-level entry points (one per printable part and assembly preview) and register them in exports.tsv.
- exports.tsv is tab-delimited: kind (part or assembly), source (relative path under cad/ ending .scad), output (safe basename without extension).
- Each part produces STL and PNG; each assembly produces PNG only. Source files can include reusable modules.
- Record explicit approval with revision and evidence in docs/approval.json and decisions.md. The gate checker is a documentation check, not authentication of human approval.
- Review actual render, fit and collision checks; seek explicit print authorization.

CI exports are transient artifacts. Never treat a successful export as proof of mechanical function.
