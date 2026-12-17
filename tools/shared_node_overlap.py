"""The rule gap shown in the video: sticks that share a joint are never checked for crossing.

validate.py keeps sticks at least 5 cm apart only when they do NOT share a node. Two sticks that meet at a
joint can lie almost on top of each other. Sticks are 3 cm thick, so where the centre lines of two such
sticks are closer than 3 cm, the sticks overlap — impossible in real wood.

For every pair of sticks with a shared node, this script finds how much of the shorter stick lies within
3 cm of the other one, measured from the shared node, and counts the pairs where that is more than half
its length. This was not part of the locked rules; it was written after the contest, for the video.

Run from the repository root:  python tools/shared_node_overlap.py
"""
import glob, json, math, os

STICK = 0.03


def sub(a, b): return [x - y for x, y in zip(a, b)]
def norm(a): return math.sqrt(sum(x * x for x in a))


for path in sorted(glob.glob(os.path.join('engine', 'designs', 'round*', '*.json'))):
    d = json.load(open(path, encoding='utf-8')); N, M = d['nodes'], d['members']
    pairs, worst = 0, 0.0
    for i in range(len(M)):
        for j in range(i + 1, len(M)):
            shared = set(M[i]) & set(M[j])
            if len(shared) != 1: continue
            c = shared.pop()
            a = M[i][0] if M[i][1] == c else M[i][1]; b = M[j][0] if M[j][1] == c else M[j][1]
            u, v = sub(N[a], N[c]), sub(N[b], N[c]); lu, lv = norm(u), norm(v)
            cos = max(-1.0, min(1.0, sum(x * y for x, y in zip(u, v)) / (lu * lv)))
            ang = math.acos(cos)
            reach = STICK / (2 * math.sin(ang / 2)) if ang > 1e-9 else float('inf')   # distance from the joint where the axes are 3 cm apart
            frac = min(1.0, reach / min(lu, lv))
            if frac > 0.5: pairs += 1; worst = max(worst, frac)
    rnd, model = path.split(os.sep)[-2], os.path.basename(path)[:-5]
    print(f'{rnd} {model:9} pairs overlapping over more than half their length: {pairs:3}   worst: {worst:.0%}')
