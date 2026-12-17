**Design reasoning**

- **Only the side hits matter.** With a mirror-symmetric barrier the hits at x = −0.15 and x = +0.15 score the same, so the median is the side-hit score. I put the material at those two impact points rather than spreading it across a wall.
- **Joints are weak in bending, so nothing relies on bending.** Every load path is a single straight stick running from the impact node directly to its own ground anchor.
- **Two fan "tents".** Each has its apex at (±0.15, −0.05, 0.55), on the ball's centre line. From each apex:
  - 7 ties run forward and down to anchors at y = −0.30 (tension);
  - 8 struts run back and down to anchors at y = +0.30 (compression).
- **How the ball meets it.** The ball strikes the bundle of seven ties about 10 cm below the apex, so the blow is shared by seven sticks at once. Each of those is held by a triple-strength anchor at its foot and glued to 15 other sticks at the apex.
- **Load sharing.** By simple statics the ties together carry roughly 0.7–1.0 times the ball force and the struts roughly 1.1–1.3 times, split over 7 and 8 sticks. That is about 0.10–0.16 of the ball force per stick. There are more struts than ties because the contact pushes the apex slightly downward, which loads the struts more.
- **Ridge stick.** A 0.30 m stick joins the two apexes. It braces them sideways and catches a centre hit, sharing it between both fans.
- **Rule checks.**
  - Stick lengths: 0.30 m to 0.663 m (limit 0.05–0.80).
  - Total length: about 19.34 m (limit 20.0).
  - Counts: 32 nodes, 31 sticks, 30 anchors.
  - Spacing: every stick shares an apex node with the others in its fan; sticks of the two different fans never come closer than 6 cm.

I could not test this against the actual simulator; the joint strengths are unknown, so the design simply maximises the number of direct, parallel paths from the impact point to the ground.

```json
{
  "name": "Twin Fan A-Frames",
  "nodes": [
    [0.15, -0.05, 0.55],
    [-0.15, -0.05, 0.55],
    [0.03, -0.3, 0],
    [0.07, -0.3, 0],
    [0.11, -0.3, 0],
    [0.15, -0.3, 0],
    [0.19, -0.3, 0],
    [0.23, -0.3, 0],
    [0.27, -0.3, 0],
    [0.03, 0.3, 0],
    [0.065, 0.3, 0],
    [0.1, 0.3, 0],
    [0.135, 0.3, 0],
    [0.165, 0.3, 0],
    [0.2, 0.3, 0],
    [0.235, 0.3, 0],
    [0.27, 0.3, 0],
    [-0.03, -0.3, 0],
    [-0.07, -0.3, 0],
    [-0.11, -0.3, 0],
    [-0.15, -0.3, 0],
    [-0.19, -0.3, 0],
    [-0.23, -0.3, 0],
    [-0.27, -0.3, 0],
    [-0.03, 0.3, 0],
    [-0.065, 0.3, 0],
    [-0.1, 0.3, 0],
    [-0.135, 0.3, 0],
    [-0.165, 0.3, 0],
    [-0.2, 0.3, 0],
    [-0.235, 0.3, 0],
    [-0.27, 0.3, 0]
  ],
  "members": [
    [0, 1],
    [0, 2], [0, 3], [0, 4], [0, 5], [0, 6], [0, 7], [0, 8],
    [0, 9], [0, 10], [0, 11], [0, 12], [0, 13], [0, 14], [0, 15], [0, 16],
    [1, 17], [1, 18], [1, 19], [1, 20], [1, 21], [1, 22], [1, 23],
    [1, 24], [1, 25], [1, 26], [1, 27], [1, 28], [1, 29], [1, 30], [1, 31]
  ],
  "explanation": "Two fans of sticks meet exactly where the ball strikes. Each fan has seven front ties and eight rear struts, every one running straight from the impact point to its own ground anchor. The blow is split into fifteen direct push-and-pull paths, so no joint has to resist bending. A ridge stick links the fans."
}
```