Fixed both issues: shortened the name, and removed the eight crossing diagonals (layer‑3 nodes reaching back to layer‑2 anchors crossed layer‑2 nodes reaching forward to layer‑3 anchors in the same X‑plane). I replaced them with eight **horizontal ridge ties at z = 0.26** linking each impact node to the node directly behind it in the next layer. These run along y at constant x and z, so they clear every diagonal by ≥ 7.5 cm, keep the member count at 59, and still give every layer‑3 node a non‑coplanar third leg plus a compression load path forward into the layer‑2 struts and their anchors.

```json
{
 "name": "Triple-Layer Crush Anchor",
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
  [23, 10], [23, 11],
  [24, 11], [24, 12],
  [25, 12], [25, 13],
  [26, 13], [26, 14],
  [15, 19], [16, 20], [17, 21], [18, 22],
  [19, 23], [20, 24], [21, 25], [22, 26],
  [27, 15], [27, 16], [27, 19], [27, 28],
  [28, 17], [28, 18], [28, 22],
  [15, 16], [16, 17], [17, 18], [24, 25]
 ],
 "explanation": "Removed the eight back-reaching diagonals that crossed the forward struts; replaced them with horizontal ridge ties at z=0.26 joining each impact node to the node behind. Same 59 members, 7.5cm clearance, and every node keeps a non-coplanar load path into anchors. Three staggered crush layers, uniform strength across x, lid prevents climbing."
}
```