"""Draft assembly preview: battery compartment STL + proposed banana board.

The compartment is drawn as a wireframe overlay so the board and its parts
stay visible.  Part placement follows the current reading of the model:
stick board (~39 x 5.2) slid into the left-end channel (X 4.1..9.7, Y 7..9,
Z 7.5..47), jacks facing -X through the tab holes at Z 22.25 / 32.25, switch /
header / cap standing on the +Y face toward the cavity.
"""

import struct
import numpy as np
from PIL import Image, ImageDraw

STL = r"D:\Work\JwuDesk\电池仓_加厚卡扣_HUB优化_IMU定位_香蕉板优化.stl"
OUT = "hardware/models/banana-assembly-draft.png"
SEG = 20
LIGHT = np.array([0.4, -0.6, 0.7])
LIGHT = LIGHT / np.linalg.norm(LIGHT)


def load_stl(path):
    data = open(path, "rb").read()
    n = struct.unpack_from("<I", data, 80)[0]
    rec = np.frombuffer(
        data, dtype=np.dtype([("n", "<3f4"), ("v", "<9f4"), ("a", "<u2")]),
        count=n, offset=84,
    )
    return rec["v"].reshape(n, 3, 3).astype(float)


def box(x0, x1, y0, y1, z0, z1):
    v = np.array([[x, y, z] for x in (x0, x1) for y in (y0, y1) for z in (z0, z1)])
    f = [(0, 1, 3, 2), (4, 6, 7, 5), (0, 4, 5, 1), (2, 3, 7, 6), (0, 2, 6, 4), (1, 5, 7, 3)]
    return np.array([[v[a], v[b], v[c]] for a, b, c, d in f for a, b, c in ((a, b, c), (a, c, d))])


def cylinder(axis, a0, a1, c1, c2, r, seg=SEG):
    t = np.linspace(0, 2 * np.pi, seg, endpoint=False)
    ring0, ring1 = [], []
    for ang in t:
        p0 = [a0, 0, 0]
        p1 = [a1, 0, 0]
        q0 = [0, c1 + r * np.cos(ang), c2 + r * np.sin(ang)]
        q1 = [0, c1 + r * np.cos(ang), c2 + r * np.sin(ang)]
        if axis == "x":
            ring0.append(np.array([a0, q0[1], q0[2]]))
            ring1.append(np.array([a1, q1[1], q1[2]]))
        elif axis == "y":
            ring0.append(np.array([c1 + r * np.cos(ang), a0, c2 + r * np.sin(ang)]))
            ring1.append(np.array([c1 + r * np.cos(ang), a1, c2 + r * np.sin(ang)]))
        else:  # z axis
            ring0.append(np.array([c1 + r * np.cos(ang), c2 + r * np.sin(ang), a0]))
            ring1.append(np.array([c1 + r * np.cos(ang), c2 + r * np.sin(ang), a1]))
    ring0, ring1 = np.array(ring0), np.array(ring1)
    tris = []
    for i in range(seg):
        j = (i + 1) % seg
        tris += [[ring0[i], ring0[j], ring1[j]], [ring0[i], ring1[j], ring1[i]]]
        if axis == "x":
            center0, center1 = np.array([a0, c1, c2]), np.array([a1, c1, c2])
        elif axis == "y":
            center0, center1 = np.array([c1, a0, c2]), np.array([c1, a1, c2])
        else:
            center0, center1 = np.array([c1, c2, a0]), np.array([c1, c2, a1])
        tris += [[center0, ring0[j], ring0[i]], [center1, ring1[i], ring1[j]]]
    return np.array(tris)


def render_view(stl, tris, colors, axes, sign, size=(720, 540)):
    """Orthographic painter view; axes=(u_axis, v_axis, depth_axis)."""
    u = tris[:, :, axes[0]] * sign[0]
    v = tris[:, :, axes[1]] * sign[1]
    depth = tris[:, :, axes[2]].mean(axis=1) * sign[2]
    order = np.argsort(depth)
    e1 = tris[:, 1] - tris[:, 0]
    e2 = tris[:, 2] - tris[:, 0]
    nrm = np.cross(e1, e2)
    nrm /= np.maximum(np.linalg.norm(nrm, axis=1, keepdims=True), 1e-9)
    shade = np.clip(0.4 + 0.6 * np.abs(nrm @ LIGHT), 0.35, 1.0)

    su_stl = stl[:, :, axes[0]] * sign[0]
    sv_stl = stl[:, :, axes[1]] * sign[1]
    all_u = np.concatenate([u.ravel(), su_stl.ravel()])
    all_v = np.concatenate([v.ravel(), sv_stl.ravel()])
    s = min((size[0] - 20) / (all_u.max() - all_u.min()), (size[1] - 20) / (all_v.max() - all_v.min()))
    ou, ov = all_u.min(), all_v.min()

    def proj(uu, vv):
        return (uu - ou) * s + 10, size[1] - 10 - (vv - ov) * s

    img = Image.new("RGB", size, "white")
    dr = ImageDraw.Draw(img)
    for i in order:
        tri = [proj(u[i, k], v[i, k]) for k in range(3)]
        c = tuple(int(x) for x in (colors[i] * shade[i]).astype(int))
        dr.polygon(tri, fill=c, outline=tuple(max(0, ch - 50) for ch in c))
    for i in range(len(stl)):
        tri = [proj(su_stl[i, k], sv_stl[i, k]) for k in range(3)]
        dr.line([tri[0], tri[1], tri[2], tri[0]], fill=(150, 150, 150))
    return img


def main():
    stl = load_stl(STL)
    # installed pose: model +X is up (banana plugs point down), model Z runs left-right
    stl = stl[:, :, [2, 1, 0]]
    parts = [
        (box(4.3, 5.3, 2.75, 15.25, 8.0, 47.0), (60, 150, 80)),             # 39.2 x 12.5 board standing in channel
        (cylinder("x", 0.4, 4.3, 8.0, 10.0, 3.0), (205, 170, 40)),          # BT1 plug toward -X
        (cylinder("x", 0.4, 4.3, 8.0, 43.8, 3.0), (205, 170, 40)),          # BT2 plug toward -X
        (cylinder("x", 0.4, 1.6, 8.0, 10.0, 1.0), (170, 170, 175)),         # BT1 tip
        (cylinder("x", 0.4, 1.6, 8.0, 43.8, 1.0), (170, 170, 175)),         # BT2 tip
        (cylinder("x", 0.4, 4.3, 8.0, 27.25, 3.0), (200, 40, 40)),          # SW1 button through tab tunnel
    ]
    tris, colors = [], []
    for mesh, color in parts:
        tris.append(mesh)
        colors += [color] * len(mesh)
    tris = np.concatenate(tris)[:, :, [2, 1, 0]]
    colors = np.array(colors)

    views = [
        ("front  (X-Z, from -Y)", (0, 2, 1), (1, 1, -1)),
        ("top    (X-Y, from +Z)", (0, 1, 2), (1, 1, -1)),
        ("side   (Y-Z, from -X)", (1, 2, 0), (1, 1, -1)),
    ]
    panels = [render_view(stl, tris, colors, axes, sign) for _, axes, sign in views]
    w = sum(p.width for p in panels) + 20 * (len(panels) + 1)
    combo = Image.new("RGB", (w, 580), "white")
    dr = ImageDraw.Draw(combo)
    x = 20
    for (label, _, _), panel in zip(views, panels):
        combo.paste(panel, (x, 40))
        dr.text((x + 8, 12), label, fill=(30, 30, 30))
        x += panel.width + 20
    combo.save(OUT.replace(".png", "-views.png"))
    print("saved", OUT.replace(".png", "-views.png"))


if __name__ == "__main__":
    main()
