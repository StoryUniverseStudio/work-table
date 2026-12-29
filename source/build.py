"""Rebuilds every .blend file in this repository.

Run from the repository folder:
    blender -b --factory-startup --python-exit-code 1 -P source/build.py

It needs these repositories in folders beside this one: forged-iron, metal-fastener, turned-part, wood-oak, wood-pine-aged, wooden-board and wooden-peg.
Change sizes and where things go in work_table.py. Don't edit the .blend files by hand.
"""
import bmesh, bpy, os, sys
from mathutils import Matrix
HERE = os.path.dirname(os.path.abspath(__file__)); OUT = os.environ.get('OUT', os.path.dirname(HERE)); sys.path.insert(0, HERE)
import live
import work_table as model
NAME = model.NAME; BESIDE = os.path.dirname(os.path.dirname(HERE))


def load(path, kind, names, link):
    path = os.path.join(BESIDE, path + '.blend')
    if not os.path.exists(path): sys.exit(f'Missing {os.path.basename(path)}. Get it with asset_tool.py fetch, from the asset-format repository.')
    with bpy.data.libraries.load(path, link=link) as (src, dst):
        lost = set(names) - set(getattr(src, kind))
        if lost: sys.exit(f'{os.path.basename(path)} has no {sorted(lost)}')
        setattr(dst, kind, list(names))
    return dict(zip(names, getattr(dst, kind)))


def fresh(): bpy.ops.wm.read_factory_settings(use_empty=True); s = bpy.context.scene; s.unit_settings.system = 'METRIC'; return s


def materials(level):   # linked, so the pictures are only stored once
    got = {}
    for path, names in model.MATERIALS.items():
        end = {'Hero': '', 'Standard': ' - 4K', 'Background': ' - 1K'}[level]; end = end if os.path.exists(os.path.join(BESIDE, path + end + '.blend')) else ''; got |= load(path + end, 'materials', names, True)
    return got


def groups():
    got = {}
    for path, names in model.GROUPS.items(): got |= load(path, 'node_groups', names, False)
    for own in model.own_groups() if hasattr(model, 'own_groups') else (): got[own.name] = own
    [g.asset_clear() for g in got.values() if g.asset_data]; return got


def modifier(o, group, **k):
    md = o.modifiers.new(group.name, 'NODES'); md.node_group = group; ids = {s.name: s.identifier for s in group.interface.items_tree if s.item_type == 'SOCKET' and s.in_out == 'INPUT'}
    for n, v in k.items():
        v = THINGS[v[1]] if isinstance(v, tuple) and v[0] == 'object' else v
        i = ids[n.replace('_', ' ')]; getattr(md.properties.inputs, i).value = live.number(v)
        if ROOT and isinstance(v, live.Live): live.drive(o, f'modifiers["{md.name}"].properties.inputs.{i}.value', -1, v, ROOT)


def live_limits(e, limits):   # stops a moving part going further than the real one could
    for kind, axis, lo, hi in limits:
        c = e.constraints.new('LIMIT_' + kind); c.owner_space = 'LOCAL'; c.use_transform_limit = True
        for a in 'xyz':
            if kind == 'ROTATION': setattr(c, 'use_limit_' + a, True); setattr(c, 'min_' + a, live.number(lo) if a == axis else 0.); setattr(c, 'max_' + a, live.number(hi) if a == axis else 0.)
            else:
                v = 'xyz'.index(a); [setattr(c, f'use_{s}_{a}', True) for s in ('min', 'max')]; setattr(c, 'min_' + a, e.location[v] + (live.number(lo) if a == axis else 0.)); setattr(c, 'max_' + a, e.location[v] + (live.number(hi) if a == axis else 0.))


THINGS = {}   # the curves that some pieces are made from


def curves(col):   # outlines from other repositories, and the assembly's own curved lines
    THINGS.clear()
    for path, names in getattr(model, 'OUTLINES', {}).items(): THINGS.update(load(path, 'objects', names, False))
    for name, points in getattr(model, 'CURVES', {}).items():
        c = bpy.data.curves.new(name, 'CURVE'); c.dimensions = '3D'; c.resolution_u = 32; s = c.splines.new('BEZIER'); s.bezier_points.add(len(points) - 1); THINGS[name] = bpy.data.objects.new(name, c)
        for i, (p, point) in enumerate(zip(s.bezier_points, points)):
            for part, place in zip(('co', 'handle_left', 'handle_right'), point):
                setattr(p, part, [live.number(v) for v in place])
                for axis, v in enumerate(place):
                    if ROOT and isinstance(v, live.Live): live.drive(c, f'splines[0].bezier_points[{i}].{part}', axis, v, ROOT)
    for o in THINGS.values(): col.objects.link(o); o.parent = ROOT; o.hide_render = True; o.hide_set(True); o.asset_clear() if o.asset_data else None


ROOT = None   # the control object, in the adjustable file only
spot = lambda p: (p.matrix, p.live) if hasattr(p, 'live') else (p, (0., 0., 0.))


def settle(o, at, up):   # keeps a piece in the right place when the sizes change
    for i, (a, b) in enumerate(zip(at, up)):
        v = a - b
        if ROOT and isinstance(v, live.Live): live.drive(o, 'location', i, v, ROOT)


def lean(o, at):   # keeps a slanted piece pointing at the right place when the sizes change
    if not hasattr(at, 'turns'): return
    o.rotation_mode = 'XYZ'; o.rotation_euler = [live.number(v) for v in at.turns]; [live.drive(o, 'rotation_euler', i, v, ROOT) for i, v in enumerate(at.turns) if ROOT and isinstance(v, live.Live)]


def assemble(s, level, m, g, adjustable=False):
    global ROOT
    col = bpy.data.collections.new(NAME); s.collection.children.link(col); mid = bpy.data.objects.new(NAME, None); mid.empty_display_type = 'PLAIN_AXES'; mid.empty_display_size = .2; col.objects.link(mid); parents = {None: (mid, Matrix(), (0., 0., 0.))}; shared = {}; ROOT = mid if adjustable else None
    if adjustable: live.add_controls(mid)
    curves(col)
    for name, at, limits, path, index, v in model.MOVING:   # an empty that carries the pieces that move together
        e = bpy.data.objects.new(f'{NAME}, {name}', None); e.empty_display_type = 'ARROWS'; e.empty_display_size = .15; col.objects.link(e); e.parent = mid; at, where = spot(at); e.matrix_local = at; parents[name] = (e, at, where); settle(e, [live.number(v) if path == 'location' and i == index else v for i, v in enumerate(where)], (0., 0., 0.))
        if ROOT: live.drive(e, path, index, v, ROOT)
        else: live_limits(e, limits)
    for p in model.pieces():
        o = bpy.data.objects.new(f'{NAME}, {p["name"]}', bpy.data.meshes.new(f'{NAME} {p["name"]}')); col.objects.link(o); up, at, base = parents[p.get('on')]; here, where = spot(p['at']); o.parent = up; o.matrix_local = at.inverted() @ here; settle(o, where, base); lean(o, p['at']); o.scale = p.get('scale', (1, 1, 1)); k = dict(p['set']); fixed = p.get('detail')
        if p['group'] != 'Keyhole cutter': k['Detail'] = level if not fixed or level == 'Background' else fixed
        modifier(o, g[p['group']], **k, **{a: m[b] for a, b in p['mat'].items()}); [modifier(o, g[e], **{b: (mid if c == 'ASSEMBLY' else c) for b, c in w.items()}) for e, w in p.get('then', ())]; shared[o.name] = None if p.get('cut') or p.get('then') else (p['group'], str(sorted(k.items())), str(p['mat']))
        if p['group'] == 'Keyhole cutter': o.hide_render = True; o.display_type = 'WIRE'; o.hide_set(True)
    for p in model.pieces():   # keyholes go right through the wood
        for c in p.get('cut', ()): b = bpy.data.objects[f'{NAME}, {p["name"]}'].modifiers.new('Keyhole', 'BOOLEAN'); b.object = bpy.data.objects[f'{NAME}, {c}']; b.solver = 'EXACT'; b.material_mode = 'TRANSFER'
    return col, shared


def bake(o):   # swaps an object for the mesh its modifiers make
    dg = bpy.context.evaluated_depsgraph_get(); me = bpy.data.meshes.new_from_object(o.evaluated_get(dg), preserve_all_data_layers=True, depsgraph=dg); me.name = o.data.name + ' mesh'
    bm = bmesh.new(); bm.from_mesh(me); gaps = sum(len(e.link_faces) != 2 for e in bm.edges); vol = bm.calc_volume(signed=True); bm.free()
    if gaps or vol <= 0 or not len(me.polygons): sys.exit(f'{o.name} is not a closed surface: {gaps} gaps')
    used = sorted({f.material_index for f in me.polygons})
    if any(i >= len(me.materials) or not me.materials[i] for i in used): sys.exit(f'{o.name} has faces with no material')
    keep = []; [keep.append(me.materials[i]) for i in used if me.materials[i] not in keep]; to = {i: keep.index(me.materials[i]) for i in used}; idx = [to[f.material_index] for f in me.polygons]; me.materials.clear(); [me.materials.append(x) for x in keep]; me.polygons.foreach_set('material_index', idx); return me


def save(name): bpy.context.preferences.filepaths.save_version = 0; bpy.ops.wm.save_as_mainfile(filepath=os.path.join(OUT, name + '.blend'), compress=True, relative_remap=True)


def tidy(): [bpy.data.materials.remove(x) for x in list(bpy.data.materials) if not x.library]


if 'Master' in os.environ.get('LEVELS', 'Master'): s = fresh(); col, _ = assemble(s, 'Standard', materials('Standard'), groups(), True); col.asset_mark(); bpy.context.view_layer.update(); wrong = [o.name for o in bpy.data.objects if o.animation_data for f in o.animation_data.drivers if not f.driver.is_valid or not f.driver.is_simple_expression]; sys.exit(f'Broken controls: {wrong}') if wrong else None; tidy(); save(NAME); print('BUILT', NAME, len(col.objects), 'objects')   # every piece keeps its own settings
for level in ('Hero', 'Standard', 'Background'):   # the light ones: fixed shapes
    if level not in os.environ.get('LEVELS', 'Hero Standard Background'): continue
    s = fresh(); col, shared = assemble(s, level, materials(level), groups()); bpy.context.view_layer.update(); made = {}; swaps = []
    for o in [o for o in col.objects if o.type == 'MESH' and o.modifiers and o.display_type != 'WIRE']:   # identical pieces, such as nails, share one mesh
        key = shared[o.name] or o.name
        if key not in made: made[key] = bake(o)
        swaps.append((o, made[key]))
    for o, me in swaps: old = o.data; o.modifiers.clear(); o.data = me; bpy.data.meshes.remove(old) if not old.users else None
    [bpy.data.objects.remove(o) for o in [o for o in col.objects if o.display_type == 'WIRE' and o.type == 'MESH']]
    for x in [x for x in bpy.data.node_groups if not x.library]: bpy.data.node_groups.remove(x)
    for o in list(THINGS.values()): c = o.data; bpy.data.objects.remove(o); bpy.data.curves.remove(c)
    THINGS.clear(); tidy(); bpy.data.orphans_purge(do_recursive=True); col.asset_mark(); mesh = [o for o in col.objects if o.type == 'MESH']; print('BUILT', level, NAME, '|', len(mesh), 'pieces,', len({o.data.name for o in mesh}), 'different shapes,', sum(len(d.polygons) for d in {o.data for o in mesh}), 'faces stored,', sum(len(o.data.polygons) for o in mesh), 'shown'); save(f'{NAME} - {level}')
