## What the data told me

The failure signature is diagnostic: the **first nodes to separate were all on the y = −0.30 face and the mid plane** — i.e. the ball hits the *low‑y* face first, and my Round‑1 rear‑top nodes (node 6, 5, 7) had **no load path with a −y component** except forward‑going members. They were dragged forward and unzipped. Also, my extra mid nodes at |x| = 0.225 had only 4 long diagonals while those at |x| = 0.075 had 6 — exactly matching the asymmetric offset results (27 at centre, 15/12 at ±0.15).

## Round 2 changes

1. **Correct load direction.** Every elevated node now has *two shallow forward‑down struts* (compression, resisting +y and holding it up) plus *two near‑vertical ties* to flanking anchors (tension, holding it down). Four non‑coplanar legs = each node is a self‑standing anchored unit; no node depends on a neighbour for stability, so failures don't cascade.
2. **Uniform width.** Impact nodes staggered at x = ±0.075, ±0.225 between anchors at x = 0, ±0.15, ±0.30 — every unit, edge or centre, has identical geometry and identical capacity (~1.4 × break force).
3. **Three layers in series instead of one rigid box.** Layers at y = −0.30, −0.025, +0.25 engage the ball at centre y = −0.50, −0.225, +0.05. The ball must crush three layers over ~0.55 m of stroke instead of shattering one rigid truss over ~0.02 m — far more work absorbed. After a unit's struts fail, its vertical ties still tether it for ~0.2 m of forward swing.
4. **Lid at z = 0.50** with a cross beam, strutted forward to layer 2, so a deformed face can't become a climbing ramp.

Budget stays inside everything Round 1 proved legal: 29 nodes, 59 members, 18.4 m total, longest member 0.386 m, height 0.50 m, same footprint.

```json
{
 "name": "Triple-Layer Staggered Crush Anchor",
 "nodes": [
  [-0.30, -0.30, 0.00],
  [-0.15, -0.30, 0.00],
  [0.00, -0.30, 0.00],
  [0.15, -0.30, 0.00],
  [0.30, -0.30, 0.00],
  [-0.30, -0.025, 0.00],
  [-0.15, -0.025, 0.00],
  [0.00, -0.025, 0.00],
  [0.15, -0.025, 0.00],
  [0.30, -0.025, 0.00],
  [-0.30, 0.25, 0.00],
  [-0.15, 0.25, 0.00],
  [0.00, 0.25, 0.00],
  [0.15, 0.25, 0.00],
  [0.30, 0.25, 0.00],
  [-0.225, -0.30, 0.26],
  [-0.075, -0.30, 0.26],
  [0.075, -0.30, 0.26],
  [0.225, -0.30, 0.26],
  [-0.225, -0.025, 0.26],
  [-0.075, -0.025, 0.26],
  [0.075, -0.025, 0.26],
  [0.225, -0.025, 0.26],
  [-0.225, 0.25, 0.26],
  [-0.075, 0.25, 0.26],
  [0.075, 0.25, 0.26],
  [0.225, 0.25, 0.26],
  [-0.15, -0.30, 0.50],
  [0.15, -0.30, 0.50]
 ],
 "members": [
  [15, 0], [15, 1], [15, 5], [15, 6],
  [16, 1], [16, 2], [16, 6], [16, 7],
  [17, 2], [17, 3], [17, 7], [17, 8],
  [18, 3], [18, 4], [18, 8], [18, 9],
  [19, 5], [19, 6], [19, 10], [19, 11],
  [20, 6], [20, 7], [20, 11], [20, 12],
  [21, 7], [21, 8], [21, 12], [21, 13],
  [22, 8], [22, 9], [22, 13], [22, 14],
  [23, 10], [23, 11], [23, 5], [23, 6],
  [24, 11], [24, 12], [24, 6], [24, 7],
  [25, 12], [25, 13], [25, 7], [25, 8],
  [26, 13], [26, 14], [26, 8], [26, 9],
  [27, 15], [27, 16], [27, 19], [27, 28],
  [28, 17], [28, 18], [28, 22],
  [15, 16], [16, 17], [17, 18], [24, 25]
 ],
 "explanation": "Three staggered crush layers (y=-0.30,-0.025,+0.25), each four identical units: every impact node has two near-vertical ties plus two shallow struts to separate anchors. Uniform strength at all x offsets (fixes the +/-0.15 weakness), load spread over 15 anchors, ball must break three layers, and ties keep restraining it after struts fail. Lid stops climbing."
}
```