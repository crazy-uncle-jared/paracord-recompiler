# Initial prior-art scan
Research snapshot: 2026-12-30. These are reference mechanisms, not licensed assets incorporated into this project.

| Reference | Relevant finding | Gap / engineering implication |
|---|---|---|
| [Animated Knots: Chain Sinnet](https://www.animatedknots.com/chain-sinnet-knot) | Repeatedly draw a fresh bight into the active loop; a terminal lock stops progressive unravelling. | Validate with actual 550 cord, including the correct release end and storage ratio. |
| [Fraens: 3D Printed Cord Knitting Machine](https://www.instructables.com/3D-Printed-Cord-Knitting-Machine/) · [demonstration](https://www.youtube.com/watch?v=cNhdQJakSGE) | Printed cord-knitting machinery demonstrates a compact repeated needle operation and adjustable yarn feed. | A multi-needle knit tube is not the same as a one-loop chain. No evidence yet that this machine can process 4 mm paracord or unravel as desired. |
| [Daisy chain storage description](https://www.knotsandclimbing.com/en/knot/19/daisy_chain_knot) | Releasing the end permits progressive undoing. | Determine practical closure, load-free handling and deployment times. |
| [Bambu A1 mini quick-start / specifications](https://cdn1.bambulab.com/documentation/quick-start-f507128172bdf/Quick%20start%20guide%20-%20A1%20mini-EN.pdf#page=14) | Published build envelope 180 × 180 × 180 mm, stock 0.4 mm nozzle. | Use physical clearance coupons; nominal volume is not a guarantee of printable fit. |
| [OpenSCAD command-line manual](https://files.openscad.org/documentation/manual/Using_OpenSCAD_in_a_command_line_environment.html) | Supports CLI export of mesh and image outputs. | CI can detect compile failures and produce render evidence; geometry and mechanical function still require inspection. |

## Next research
- Investigate coarse latch-hook sizes and whether throat / latch clear a doubled 4 mm bight.
- Compare a smooth open hook plus independent stripper to a latch or sliding gate.
- Make a sample chain from loose paracord and measure the cord-to-chain ratio, loop forces, sticking points and deployment.
- Evaluate terminal locking that cannot accidentally jam, while avoiding a rigid nonbreakaway closure for any student-use wearable.

No verified chain machine for nominal 4 mm paracord identified in this initial scan. Do not assume yarn-machine success transfers directly to stiff, braided cord.
