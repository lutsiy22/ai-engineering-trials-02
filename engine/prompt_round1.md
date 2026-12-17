You are one of several AI models competing in an engineering challenge. Every model receives exactly this message. Your design will be built automatically from your answer — exactly as written, with no human corrections — and tested in a physics simulation. The results will be shown publicly in a video.

# The challenge: a barrier that stops a wrecking ball

Design a barrier made of wooden sticks. It stands in front of a parked car. A wrecking ball swings into it, harder and harder, until the ball gets through and touches the car. The barrier that holds against the hardest swing wins.

## Materials and rules

- **Sticks:** pine, square cross-section 3 cm × 3 cm, density 500 kg/m³. Every stick is a straight member between two nodes.
- **Stick length:** each stick must be between 0.05 m and 0.80 m long.
- **Material budget:** the total length of all sticks must be at most 20.0 m.
- **Barrier zone:** every node must satisfy −0.60 ≤ x ≤ 0.60, −0.30 ≤ y ≤ 0.30 and 0 ≤ z ≤ 1.20 (metres). The ground is z = 0.
- **Anchors:** nodes at exactly z = 0 are anchored to the ground. You need at least 3 of them. An anchor is three times as strong as a glued joint, but it can be torn out.
- **Joints:** sticks are connected only at shared nodes. At a node, every pair of sticks meeting there is glued. Glued joints are strong in tension, compression and shear, but **weak in bending**: a joint resists only a small bending moment before it cracks and starts to behave like a pin (hinge). A joint that is pulled or sheared too hard breaks completely.
- **No crossing sticks:** two sticks that do not share a node must stay at least 5 cm apart (centre line to centre line). If you want two sticks to cross, split them with a shared node at the crossing point.
- **Limits:** at most 300 nodes and 400 sticks.

## The test

- **The ball:** 5 kg, diameter 0.40 m, on a rigid 6 m arm. It swings along the **+y direction**. At the bottom of its swing its centre is at y = −0.55 m, z = 0.55 m, just in front of the barrier zone, so it hits the barrier moving almost horizontally.
- **The car:** a box 1.0 m wide (x from −0.5 to 0.5), 0.6 m tall, whose front face is at y = +0.85 m. It is not part of your design and you cannot touch it.
- **Levels:** at Level N the ball is released from 0.12 + 0.04·N m above the bottom of its swing (Level 1 ≈ 8 J of impact energy, Level 30 ≈ 65 J). Without a barrier, the ball reaches the car at every level.
- Every level is a fresh swing against a fresh, undamaged barrier.
- **Fail:** the ball touches the car, or debris pushes the car by more than 2 cm.
- **Score:** the number of levels survived before the first fail (0–30). Each barrier is tested three times: the ball hits at x = 0, x = −0.15 m and x = +0.15 m. The median counts.
- **Tie-break:** less total stick length wins.

## What to send back

Think it through as carefully as you like, then end your answer with **one** JSON object in a ```json code block, in exactly this format:

```json
{
  "name": "short name for your barrier, max 30 characters",
  "nodes": [[x, y, z], ...],
  "members": [[i, j], ...],
  "explanation": "why your barrier will hold, max 60 words, plain English"
}
```

- `nodes`: coordinates in metres.
- `members`: each stick as a pair of node indices (0-based, into `nodes`).

Only the last ```json block in your answer is used. If it breaks a rule, you will be told which rule and get **one** chance to send a corrected JSON; a second invalid answer is disqualified.
