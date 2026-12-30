"""Impressao digital de um quadro: resume TUDO o que aparece nele (malhas, posicoes, materiais, luzes, camera, mundo e ajustes de render).
Mesma impressao = mesma imagem. Roda dentro do Blender. O que nao souber resumir devolve None, e o quadro e renderizado.
Registro por cena: _impressoes_K.txt com 'quadro impressao tamanho mtime'. Um quadro so vale se o arquivo for o mesmo que foi registrado."""
import hashlib, os
from pathlib import Path
import bpy
import numpy as np
FORA = {"rna_type", "parent", "name_full", "session_uid", "users", "filepath", "preview", "original", "asset_data", "library", "library_weak_reference", "override_library", "id_data", "animation_data",
        "is_updated", "is_updated_data", "is_evaluated", "tag", "select", "show_expanded", "dimensions", "bound_box", "location_absolute", "internal_links", "is_active_output", "views", "stereo_views", "links", "from_node", "to_node"}
TIPOS = {"BOOLEAN", "INT", "FLOAT", "STRING", "ENUM"}; _props = {}


def props(x):
    c = type(x)
    if c not in _props: _props[c] = [(p.identifier, p.type, getattr(p, "is_array", False)) for p in x.bl_rna.properties if p.identifier not in FORA and not p.identifier.startswith(("select", "show_", "is_runtime"))]
    return _props[c]
def _dentro(x, n, v, vistos, fundo):
    try: return rna(v, vistos, fundo + 1)
    except ValueError as e: raise ValueError(f"{type(x).__name__}.{n} > {e}")
def rna(x, vistos, fundo=0):
    """valores simples e o que estiver dentro deles, em ordem fixa."""
    if fundo > 9: raise ValueError("fundo demais: " + type(x).__name__)
    r = [type(x).__name__]
    for n, t, arr in props(x):
        v = getattr(x, n, None)
        if t in TIPOS: r.append((n, tuple(np.ravel(v).tolist()) if arr else tuple(sorted(v)) if isinstance(v, set) else v))
        elif v is None: continue
        elif t == "POINTER":
            if isinstance(v, bpy.types.ID):
                r.append((n, v.name))
                if v.name_full + type(v).__name__ not in vistos and isinstance(v, bpy.types.NodeTree): vistos.add(v.name_full + type(v).__name__); r.append(rna(v, vistos, fundo + 1))
                elif isinstance(v, bpy.types.Image): raise ValueError("imagem externa")
            elif not isinstance(v, (bpy.types.Node, bpy.types.NodeSocket)): r.append((n, _dentro(x, n, v, vistos, fundo)))
        elif t == "COLLECTION": r.append((n, [_dentro(x, n, i, vistos, fundo) for i in v]))
    if isinstance(x, bpy.types.NodeTree): r.append([(l.from_node.name, l.from_socket.identifier, l.to_node.name, l.to_socket.identifier) for l in x.links])
    return r
def _pega(h, col, campo, n, tipo):
    a = np.empty(n, tipo); col.foreach_get(campo, a); h.update(a.tobytes())
_ATR = {"FLOAT": ("value", 1, "f4"), "INT": ("value", 1, "i4"), "BOOLEAN": ("value", 1, "?"), "FLOAT_VECTOR": ("vector", 3, "f4"), "FLOAT2": ("vector", 2, "f4"), "FLOAT_COLOR": ("color", 4, "f4"), "BYTE_COLOR": ("color", 4, "f4"), "INT8": ("value", 1, "i4"), "INT32_2D": ("value", 2, "i4"), "INT16_2D": ("value", 2, "i4")}
def malha(h, m):
    h.update(f"{len(m.vertices)} {len(m.polygons)} {len(m.loops)}".encode())
    for a in sorted(m.attributes, key=lambda a: a.name):
        if a.name.startswith((".select", ".hide")): continue
        c, k, t = _ATR[a.data_type]; h.update(f"{a.name}{a.domain}".encode()); _pega(h, a.data, c, len(a.data) * k, t)
    _pega(h, m.polygons, "loop_start", len(m.polygons), "i4"); _pega(h, m.loops, "vertex_index", len(m.loops), "i4")
    if m.shape_keys: h.update(repr([(k.name, k.value, k.mute) for k in m.shape_keys.key_blocks]).encode()); [_pega(h, k.data, "co", 3 * len(k.data), "f4") for k in m.shape_keys.key_blocks]
def curva(h, c):
    h.update(repr([(n, getattr(c, n)) for n in ("dimensions", "resolution_u", "render_resolution_u", "bevel_depth", "bevel_resolution", "extrude", "offset", "fill_mode", "use_fill_caps", "twist_mode", "twist_smooth", "bevel_mode", "bevel_factor_start", "bevel_factor_end", "use_radius")] + [c.bevel_object and c.bevel_object.name, c.taper_object and c.taper_object.name]).encode())
    if c.bevel_object or c.taper_object: raise ValueError("perfil externo")
    for s in c.splines:
        P = s.bezier_points if s.type == "BEZIER" else s.points; h.update(repr((s.type, len(P), s.use_cyclic_u, s.order_u, s.resolution_u, s.use_smooth, s.use_endpoint_u, s.material_index)).encode())
        for n, k in ((("co", 3), ("handle_left", 3), ("handle_right", 3)) if s.type == "BEZIER" else (("co", 4),)) + (("tilt", 1), ("radius", 1)): _pega(h, P, n, k * len(P), "f4")


def fixo():
    """ajustes de render, composicao e versao: iguais em todos os quadros da cena."""
    c = bpy.context.scene; v = set(); return repr([bpy.app.version_string, rna(c.render, v), rna(c.eevee, v), rna(c.view_settings, v), rna(c.display_settings, v), c.frame_current, c.use_nodes if hasattr(c, "use_nodes") else 0, rna(c.compositing_node_group, v) if c.compositing_node_group else 0]).encode()
def quadro(base):
    c = bpy.context.scene; h = hashlib.blake2b(base, digest_size=16); mats = {}; v = set()
    for o in sorted((o for o in c.objects if not o.hide_render), key=lambda o: o.name):
        if o.type == "EMPTY" and o.instance_type == "NONE": continue
        h.update(repr((o.name, o.type, o.instance_type, o.visible_camera, o.visible_diffuse, o.visible_glossy, o.visible_transmission, o.visible_volume_scatter, o.visible_shadow, o.is_holdout, o.is_shadow_catcher, o.color[:], o.pass_index, o.hide_viewport, sorted((k, str(x)) for k, x in o.items()), [s.material and s.material.name for s in o.material_slots])).encode())
        h.update(np.array(o.matrix_world, "f4").tobytes())
        if o.instance_type != "NONE" or o.particle_systems: raise ValueError("instancias")
        for m in o.modifiers:
            if m.type not in ("SUBSURF", "DECIMATE", "BEVEL", "SOLIDIFY", "WEIGHTED_NORMAL", "EDGE_SPLIT", "TRIANGULATE", "SMOOTH"): raise ValueError(f"modificador {m.type}")
            h.update(repr(rna(m, v)).encode())
        if o.type == "MESH": malha(h, o.data)
        elif o.type == "CURVE": curva(h, o.data)
        elif o.type in ("LIGHT", "CAMERA"): h.update(repr(rna(o.data, v)).encode())
        else: raise ValueError(o.type)
        for s in o.material_slots:
            if s.material: mats[s.material.name] = s.material
    for n in sorted(mats): h.update(repr(rna(mats[n], v)).encode())
    if c.world: h.update(repr(rna(c.world, v)).encode())
    cam = c.camera; h.update(np.array(cam.matrix_world, "f4").tobytes()); h.update(repr(rna(cam.data, v)).encode()); return h.hexdigest()


# ------------------------------------------------------------ registro
def le(d):
    """{quadro: impressao} dos arquivos que continuam iguais ao que foi registrado."""
    r = {}
    for a in Path(d).glob("_impressoes_*.txt"):
        for l in a.read_text().splitlines():
            p = l.split()
            if len(p) != 4: continue
            try: s = (Path(d) / f"{p[0]}.png").stat()
            except OSError: continue
            if (s.st_size, s.st_mtime_ns) == (int(p[2]), int(p[3])): r[p[0]] = p[1]
    return r
def anota(d, k, f, imp):
    s = (d / f"{f:04d}.png").stat()
    with (d / f"_impressoes_{k}.txt").open("a") as a: a.write(f"{f:04d} {imp} {s.st_size} {s.st_mtime_ns}\n")
def doadores(d):
    """{impressao: arquivo} das versoes anteriores da mesma cena, a mais nova por ultimo."""
    r = {}
    for v in sorted(d.parent.parent.glob(f"{d.parent.name}_antigo_*")): r.update({i: v / d.name / f"{f}.png" for f, i in le(v / d.name).items()})
    r.update({i: d / f"{f}.png" for f, i in le(d).items()}); return r
