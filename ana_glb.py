
import json, struct
path = r"Atlas\CAD\Source files\Atlas.glb"
data = open(path, "rb").read()
magic, ver, length = struct.unpack_from("<III", data, 0)
off = 12; chunks = []
while off < length:
    clen, ctype = struct.unpack_from("<II", data, off)
    chunks.append((ctype, data[off+8:off+8+clen])); off += 8 + clen
js = json.loads(chunks[0][1].decode("utf-8"))
bin_chunk = chunks[1][1]
acc = js["accessors"]; bvs = js["bufferViews"]

def read_pos(acc_idx):
    a = acc[acc_idx]; bv = bvs[a["bufferView"]]
    start = bv.get("byteOffset", 0) + a.get("byteOffset", 0)
    stride = bv.get("byteStride") or 12
    n = a["count"]
    out = []
    for i in range(n):
        o = start + i*stride
        out.append(struct.unpack_from("<fff", bin_chunk, o))
    return out

def node_by_name(name):
    for i, n in enumerate(js["nodes"]):
        if n.get("name") == name: return n
    return None

for name in ("NACA25111", "NACA25111.001"):
    n = node_by_name(name)
    mesh = js["meshes"][n["mesh"]]
    pts = []
    for prim in mesh["primitives"]:
        pts += read_pos(prim["attributes"]["POSITION"])
    xs = [p[0] for p in pts]; zs = [p[2] for p in pts]; ys = [p[1] for p in pts]
    span = max(xs) - min(xs)
    print("== %s  points=%d  span=%.3f  x[%.3f..%.3f]" % (name, len(pts), span, min(xs), max(xs)))
    half = max(abs(min(xs)), abs(max(xs)))
    for frac in (0.0, 0.05, 0.25, 0.5, 0.75, 0.95, 1.0):
        x0 = frac * half - 0.02 * span
        x1 = frac * half + 0.02 * span
        sl = [p for p in pts if x0 <= abs(p[0]) <= x1]
        if not sl: continue
        z_sl = [p[2] for p in sl]; y_sl = [p[1] for p in sl]
        print("   x/half=%.2f  chord=%.4f  LE z=%.4f  TE z=%.4f  y=%.4f..%.4f" % (frac, max(z_sl)-min(z_sl), min(z_sl), max(z_sl), min(y_sl), max(y_sl)))
