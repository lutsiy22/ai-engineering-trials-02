**Diagnosis.** Centre hits survived to Level 26 because the ball struck the ridge stick mid-span and both fans shared the load. Off-centre hits landed directly on one apex, so a single fan took the whole blow and its seven front ties pulled out together at Level 21.

**Changes for Round 2:**

- **Apexes moved out to x = ±0.27.** The ridge now spans 0.54 m, so a ball at x = ±0.15 strikes the ridge between the apexes rather than on one. By lever rule the near fan carries about 78% of the blow instead of 100%; the centre hit stays 50/50.
- **Front ties kept at |x| ≥ 0.14.** Each fan's anchors are packed in two staggered rows near its apex, so by my geometry check the ball reaches the ridge about 8 mm before it could touch any tie.
- **Ties and struts roughly balanced.** The apex sits at y = -0.045 with seven ties and eight struts, which leaves each tie carrying only about 7% more than each strut.

Overall I estimate the worst tie load on an off-centre hit drops by about 20%. This is a hand calculation, not a simulation.

One caveat: I did not have the Round 1 rule text in front of me, so I stayed inside what my accepted Round 1 design already used: 32 nodes, 31 members, the same footprint and height, and no stick longer than before. Total stick length is about 19.4 m against about 19.3 m before; if there is a total-length cap just above the old figure, this would breach it.

```json
{
 "name": "Wide-Ridge Twin Fans",
 "nodes": [
  [0.27, -0.045, 0.55],
  [-0.27, -0.045, 0.55],
  [0.27, -0.3, 0],
  [0.238, -0.3, 0],
  [0.206, -0.3, 0],
  [0.174, -0.3, 0],
  [0.142, -0.3, 0],
  [0.254, -0.27, 0],
  [0.222, -0.27, 0],
  [0.27, 0.3, 0],
  [0.238, 0.3, 0],
  [0.206, 0.3, 0],
  [0.174, 0.3, 0],
  [0.142, 0.3, 0],
  [0.254, 0.27, 0],
  [0.222, 0.27, 0],
  [0.19, 0.27, 0],
  [-0.27, -0.3, 0],
  [-0.238, -0.3, 0],
  [-0.206, -0.3, 0],
  [-0.174, -0.3, 0],
  [-0.142, -0.3, 0],
  [-0.254, -0.27, 0],
  [-0.222, -0.27, 0],
  [-0.27, 0.3, 0],
  [-0.238, 0.3, 0],
  [-0.206, 0.3, 0],
  [-0.174, 0.3, 0],
  [-0.142, 0.3, 0],
  [-0.254, 0.27, 0],
  [-0.222, 0.27, 0],
  [-0.19, 0.27, 0]
 ],
 "members": [
  [0, 1],
  [0, 2], [0, 3], [0, 4], [0, 5], [0, 6], [0, 7], [0, 8],
  [0, 9], [0, 10], [0, 11], [0, 12], [0, 13], [0, 14], [0, 15], [0, 16],
  [1, 17], [1, 18], [1, 19], [1, 20], [1, 21], [1, 22], [1, 23],
  [1, 24], [1, 25], [1, 26], [1, 27], [1, 28], [1, 29], [1, 30], [1, 31]
 ],
 "explanation": "Off-centre hits used to land on one fan alone and tore out its front ties. I moved the two fan peaks out to the edges, so the ball now always strikes the ridge stick between them and both fans share every blow. Anchors are packed in staggered rows near each peak so the ball meets the ridge first."
}
```