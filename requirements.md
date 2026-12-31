# Requirements & acceptance criteria

Status: baseline settings approved 2026-12-30; proposed numeric targets below are **not yet validated or owner-approved**.

## Approved design inputs
| ID | Input |
|---|---|
| R01 | OpenSCAD, predominantly printed, commodity hardware where justified. |
| R02 | Reference printer: Bambu A1 Mini. |
| R03 | Hand-cranked first; optional motorization is deferred. |
| R04 | Nominal 4 mm / 550 paracord, continuous line; measure actual samples. |
| R05 | A single release action followed by a pull should cause progressive unraveling without cutting, tools, or individual knot manipulation. |
| R06 | Explicit owner approval before generating CAD. |

## Provisional acceptance criteria
| ID | Test | Proposed target |
|---|---|---|
| AC01 | Bench mechanism: capture a bight, pull it through an existing loop, release only the old loop, retain the new active loop, repeat. | 20 consecutive correct cycles at a deliberate hand-crank speed. |
| AC02 | Inspect actual output and unravel from the correct end. | One continuous piece restored without tangles or manual knot picking. |
| AC03 | Time full deployment after opening/undoing the closure on the intended bracelet-length sample. | ≤5 seconds in 3 consecutive trials; report sample dimensions and length. |
| AC04 | Measure amount of cord stored vs. finished storage length. | Record ratio; target TBD after comparing designs. |
| AC05 | Inspect cord and mechanism after repeated cycles (including stall/jam response). | No visible sheath damage, persistent jams or trapped fingers in supervised bench trials. |
| AC06 | Reference-machine fabrication. | All individual printed parts fit actual build volume, allowing brim; record print orientation and fit. |
| AC07 | Closure does not self-unravel during ordinary handling. | Proposed: 30 handling/flex cycles without inadvertent release; closure must be deliberately releasable. |
| AC08 | Repair and reload. | No special tools for clearing a jam or reloading the cord path; document process. |

## Scope decisions
- MVP = single-loop-forming test mechanism. No full housing, crank transmission, clasp, automatic length counter or motor until the loop operation is proven.
- Hand crank is the eventual initial drive; manual hand-actuated test jig is allowed for the first isolated test.
- Wearable storage eventually requires a safe closure, ease of removal and entanglement review. Never use it as a safety-rated rope product.
- No claim that the nominal 550 rating applies to a knotted, worn or modified cord.

## Open measurements
Actual cord diameter, minimum practical bend radius, braid stiffness, feed tension, hook throat size, loop opening, load, crank effort, compactness, clasp fit, desired cord length and student-use criteria.
