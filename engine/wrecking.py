# Выпуск 02: шар-баба бьёт по барьеру из реек, за барьером — «машина». Параметры — по prompt_round1.md, менять только новой фиксацией.
# DESIGN=файл.json LEVEL=N HIT=0|1|2 blender -b --factory-startup -P wrecking.py -- <out_dir>
# Проект: {"name", "nodes": [[x,y,z],...], "members": [[i,j],...]}; узлы на z = 0 — анкеры (в 3 раза прочнее узла, разрушимы).
# Зона барьера: |x| ≤ 0.60, −0.30 ≤ y ≤ 0.30, 0 ≤ z ≤ 1.20. Шар летит в +y. Машина — коробка за барьером.
# Ступень N: шар отпускают с высоты h_N над нижней точкой дуги; удар каждой ступени — по целому барьеру (новый прогон).
# Провал: шар коснулся машины или машину сдвинуло больше чем на 2 см (обломками).
import bpy, json, math, os, sys
from mathutils import Vector

ARGS = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else []
OUT = os.path.abspath(ARGS[0] if ARGS else 'out'); os.makedirs(OUT, exist_ok=True)
E = os.environ
P = dict(fps=60, substeps=20, iters=60, stick=0.03, density=500.0,
         thr=0.15, thr_m=0.01, anchor=3.0,        # как в пилоте
         ball_r=0.20, ball_m=5.0, rope=6.0, rest=(0.0, -0.55, 0.55),
         h0=0.12, h_step=0.04, hits=[0.0, -0.15, 0.15],
         car=dict(size=(1.0, 0.5, 0.6), at=(0.0, 1.10, 0.30), mass=400.0), after=1.5, move=0.02)
LEVEL = int(E.get('LEVEL', 1)); HIT = int(E.get('HIT', 0))
h = P['h0'] + P['h_step'] * LEVEL                 # ступень 1: 0.16 м (7.8 Дж), ступень 30: 1.32 м (64.7 Дж)

bpy.ops.wm.read_factory_settings(use_empty=True)
sc = bpy.context.scene; sc.render.fps = P['fps']; bpy.ops.rigidbody.world_add()

def box(name, size, loc):
    bpy.ops.mesh.primitive_cube_add(size=1, location=loc); o = bpy.context.active_object; o.name = name
    o.scale = size; bpy.ops.object.transform_apply(location=False, rotation=False, scale=True); return o

def rb(o, kind='ACTIVE', mass=1.0, shape='BOX'):
    bpy.context.view_layer.objects.active = o; o.select_set(True); bpy.ops.rigidbody.object_add(type=kind)
    r = o.rigid_body; r.collision_shape = shape; r.use_margin = True; r.collision_margin = 0.001
    r.friction = 0.6; r.restitution = 0.0; r.linear_damping = 0.0; r.angular_damping = 0.05
    if kind == 'ACTIVE': r.mass = mass
    o.select_set(False); return r

def con(a, b, at, kind, thr, tag):
    e = bpy.data.objects.new(f'{tag}_{a.name}_{b.name}', None); bpy.context.collection.objects.link(e); e.location = at
    bpy.context.view_layer.objects.active = e; e.select_set(True); bpy.ops.rigidbody.constraint_add(type=kind)
    c = e.rigid_body_constraint; c.object1, c.object2 = a, b; c.disable_collisions = True
    c.use_override_solver_iterations = True; c.solver_iterations = 80
    if thr is not None: c.use_breaking = True; c.breaking_threshold = thr
    e.select_set(False); return e

def joint(a, b, at, thr):
    if thr is None: return con(a, b, at, 'FIXED', None, 'JF')
    con(a, b, at, 'FIXED', P['thr_m'], 'JM'); return con(a, b, at, 'POINT', thr, 'JP')

spec = json.load(open(E['DESIGN'], encoding='utf-8'))
N = [Vector(n) for n in spec['nodes']]
# Земля: верх на z = −GZ, чтобы углы реек у анкеров (до s/2 ниже узла) не начинали внутри неё.
# Анкеры крепятся к отдельному телу без столкновений: связь отключает столкновения пары,
# и если бы анкер держал за саму землю, оторванная рейка проваливалась бы сквозь неё.
GZ = P['stick'] / 2 + 0.0005
ground = box('Ground', (20, 20, 1), (0, 0, -0.5 - GZ)); rb(ground, 'PASSIVE')
base = box('AnchorBase', (0.1, 0.1, 0.1), (0, 0, -3)); rb(base, 'PASSIVE')
base.rigid_body.collision_collections = [k == 19 for k in range(20)]
car_at = Vector(P['car']['at']) - Vector((0, 0, GZ))
car = box('Car', P['car']['size'], car_at); rb(car, 'ACTIVE', P['car']['mass'])
s = P['stick']; at = {i: [] for i in range(len(N))}; sticks = []; total = 0
for k, (i, j) in enumerate(spec['members']):
    p, q = N[i], N[j]; d = q - p; L = d.length; total += L
    o = box(f'm{k:03d}', (s, s, max(L - s, 0.01)), (p + q) / 2)
    o.rotation_mode = 'QUATERNION'; o.rotation_quaternion = Vector((0, 0, 1)).rotation_difference(d.normalized())
    rb(o, 'ACTIVE', P['density'] * s * s * L); sticks.append(o); at[i].append(o); at[j].append(o)
for i, objs in at.items():
    for a in range(len(objs)):
        for b in range(a + 1, len(objs)): joint(objs[a], objs[b], N[i], P['thr'])
    if N[i].z < 1e-6:
        for o in objs: joint(base, o, N[i], P['thr'] * P['anchor'])   # анкер: прочнее узла, но разрушим

# маятник: опора над точкой покоя, шар отпускают с высоты h над нижней точкой, со стороны −y
rest = Vector(P['rest']) + Vector((P['hits'][HIT], 0, 0)); piv = rest + Vector((0, 0, P['rope']))
th = math.acos(max(-1.0, 1 - h / P['rope']))
start = piv + Vector((0, -P['rope'] * math.sin(th), -P['rope'] * math.cos(th)))
bpy.ops.mesh.primitive_uv_sphere_add(radius=P['ball_r'], location=start, segments=24, ring_count=12)
ball = bpy.context.active_object; ball.name = 'Ball'; rb(ball, 'ACTIVE', P['ball_m'], 'SPHERE')
anchor = bpy.data.objects.new('Anchor', None); sc.collection.objects.link(anchor); anchor.location = piv
bpy.ops.mesh.primitive_cube_add(size=0.05, location=piv); pv = bpy.context.active_object; pv.name = 'Pivot'; rb(pv, 'PASSIVE')
rope = con(pv, ball, piv, 'POINT', None, 'ROPE')

t_swing = 0.5 * math.pi * math.sqrt(P['rope'] / 9.81) * 1.1      # четверть периода до нижней точки (+запас)
frames = int((t_swing + P['after']) * P['fps'])
sc.frame_start, sc.frame_end = 1, frames
S0 = [o.matrix_world.translation.copy() for o in sticks]
w = sc.rigidbody_world; w.substeps_per_frame = P['substeps']; w.solver_iterations = P['iters']
w.point_cache.frame_start, w.point_cache.frame_end = 1, frames
car0 = car.matrix_world.translation.copy()
ends = {i: [(o, o.matrix_world.inverted() @ N[i]) for o in objs] for i, objs in at.items()}
broken = {}
def check_breaks(t):
    for i, lst in ends.items():
        if i in broken: continue
        pts = [o.matrix_world @ loc for o, loc in lst]
        spread = max(((a - b).length for a in pts for b in pts), default=0)
        if spread > 0.01 or (N[i].z < 1e-6 and max((p - N[i]).length for p in pts) > 0.01):
            broken[i] = dict(t=round(t, 2), node=i, xyz=[round(v, 3) for v in N[i]], anchor=N[i].z < 1e-6)
fail = None; vmax = 0; prev = ball.matrix_world.translation.copy(); maxmove = 0; ball_y_max = -9
for f in range(1, frames + 1):
    sc.frame_set(f)
    b = ball.matrix_world.translation.copy(); v = (b - prev).length * P['fps']; prev = b; vmax = max(vmax, v)
    ball_y_max = max(ball_y_max, b.y)
    if E.get('DBG') == '1' and f % 6 == 0: print('DBG', round((f - 1) / P['fps'], 2), 'ball', [round(v, 3) for v in b], 'v', round(v, 2), 'car', [round(v, 3) for v in car.matrix_world.translation], 'st0', [round(v, 2) for v in sticks[0].matrix_world.translation])
    # расстояние от центра шара до коробки машины (машина почти неподвижна — берём текущее положение)
    c = car.matrix_world.translation; half = Vector(P['car']['size']) / 2
    q = Vector([max(c[k] - half[k], min(c[k] + half[k], b[k])) for k in range(3)])
    touch = (b - q).length <= P['ball_r'] + 0.005
    mv = (c - car0).length; maxmove = max(maxmove, mv)
    check_breaks((f - 1) / P['fps'])
    if fail is None and (touch or mv > P['move']):
        fail = dict(t=round((f - 1) / P['fps'], 3), why='ball' if touch else 'debris')
moved = sorted(((o.matrix_world.translation - S0[k]).length for k, o in enumerate(sticks)), reverse=True)
res = dict(stick_moved_max_m=[round(v, 3) for v in moved[:3]], name=spec['name'], level=LEVEL, h=h, hit=P['hits'][HIT], v_impact_max=round(vmax, 2),
           energy_J=round(P['ball_m'] * 9.81 * h, 1), fail=fail, car_move_mm=round(maxmove * 1000, 1),
           ball_y_max=round(ball_y_max, 3), broken_nodes=len(broken), nodes=len(N),
           first_breaks=sorted(broken.values(), key=lambda b: b['t'])[:8], members=len(spec['members']), length_m=round(total, 2),
           params={k: v for k, v in P.items()})
json.dump(res, open(os.path.join(OUT, f"res_L{LEVEL:02d}_h{HIT}.json"), 'w'), indent=1)
print('RES', json.dumps(res))
