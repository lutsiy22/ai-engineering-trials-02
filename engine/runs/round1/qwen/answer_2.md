## Analysis

**Geometry of the hit:** the ball's leading point arrives at exactly `y = −0.35, z = 0.55`. So I put a *node* at `y = −0.30, z = 0.55` (3.5 cm clearance at rest) — the ball loads a joint, not the middle of a stick, so nothing is asked to resist bending.

**Load path:** every front impact node is tied by three straight compression diagonals to three separate ground anchors, plus a tension path down the front post. All members are two‑force members (triangulated), so the weak‑in‑bending joints are never asked for moment.

**Why it can't be bypassed:** the box is 0.55 m tall while the ball's underside is at 0.35 m — the rigid 6 m arm cannot lift it over. Columns at 0.15 m spacing mean hits at x = 0, ±0.15 all land on a braced column.

**Crossing rule:** every diagonal runs from `(y=−0.3, z=0.55)` to `(y=0.25, z=0)`, so they all cross the plane `y=−0.025` at exactly `z=0.275`. I placed shared nodes at *every* such crossing (Y, X, Z nodes) and ran a continuous mid‑height beam through them. That both satisfies the 5 cm rule and laterally braces all twelve diagonals at mid‑length, roughly quadrupling their buckling load. Minimum clearance between non‑sharing sticks is 7.4 cm.

**Budget:** 19.83 m, 29 nodes, 58 sticks, 10 anchors.

```json
{
  "name": "Cross-Braced Anchor Box",
  "nodes": [
    [-0.30, -0.30, 0.0], [-0.15, -0.30, 0.0], [0.0, -0.30, 0.0], [0.15, -0.30, 0.0], [0.30, -0.30, 0.0],
    [-0.30, -0.30, 0.55], [-0.15, -0.30, 0.55], [0.0, -0.30, 0.55], [0.15, -0.30, 0.55], [0.30, -0.30, 0.55],
    [-0.30, 0.25, 0.0], [-0.15, 0.25, 0.0], [0.0, 0.25, 0.0], [0.15, 0.25, 0.0], [0.30, 0.25, 0.0],
    [-0.30, 0.25, 0.55], [-0.15, 0.25, 0.55], [0.0, 0.25, 0.55], [0.15, 0.25, 0.55], [0.30, 0.25, 0.55],
    [-0.30, -0.025, 0.275], [-0.15, -0.025, 0.275], [0.0, -0.025, 0.275], [0.15, -0.025, 0.275], [0.30, -0.025, 0.275],
    [-0.075, -0.025, 0.275], [0.075, -0.025, 0.275], [-0.225, -0.025, 0.275], [0.225, -0.025, 0.275]
  ],
  "members": [
    [0,5],[1,6],[2,7],[3,8],[4,9],
    [10,15],[11,16],[12,17],[13,18],[14,19],
    [5,6],[6,7],[7,8],[8,9],
    [15,16],[16,17],[17,18],[18,19],
    [0,20],[1,21],[2,22],[3,23],[4,24],
    [20,15],[21,16],[22,17],[23,18],[24,19],
    [5,20],[6,21],[7,22],[8,23],[9,24],
    [20,10],[21,11],[22,12],[23,13],[24,14],
    [6,27],[27,10],[6,25],[25,12],[7,25],[25,11],
    [7,26],[26,13],[8,26],[26,12],[8,28],[28,14],
    [20,27],[27,21],[21,25],[25,22],[22,26],[26,23],[23,28],[28,24]
  ],
  "explanation": "Ball strikes a joint at exactly its centre height, so sticks load axially, never in bending. Each impact node has three compression diagonals to three ground anchors plus a tension post. A mid-height beam braces every diagonal at its midpoint against buckling. Ten anchors, fully triangulated, too tall for the arm-constrained ball to climb over."
}
```