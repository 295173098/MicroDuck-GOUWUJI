"""Generate the VRML button model for the SW1 latching power switch.

The switch stands on the board top face: origin at the board surface, +Z up.
Parts (mm): hex nut and threaded bushing in silver, round button cap with a
slight dome in red.  Dimensions follow a common 6 mm round latching switch and
are placeholders until the real part is measured.  KiCad's VRML loader renders
these files ~5.08x oversized, so the footprint model block scales the file by
0.19685 to compensate.
"""

from pathlib import Path
import math

SEGMENTS = 48
SILVER = (0.72, 0.73, 0.75)
RED = (0.82, 0.07, 0.07)


def cylinder(points, faces, radius, z0, z1, segments=SEGMENTS):
    base = len(points)
    for i in range(segments):
        a = 2 * math.pi * i / segments
        points.append((radius * math.cos(a), radius * math.sin(a), z0))
        points.append((radius * math.cos(a), radius * math.sin(a), z1))
    for i in range(segments):
        j = (i + 1) % segments
        faces.append((base + 2 * i, base + 2 * j, base + 2 * j + 1, base + 2 * i + 1))
    for z, ring, reverse in ((z0, 0, True), (z1, 1, False)):
        points.append((0.0, 0.0, z))
        center = len(points) - 1
        for i in range(segments):
            j = (i + 1) % segments
            a, b = base + 2 * i + ring, base + 2 * j + ring
            faces.append((center, a, b) if reverse else (center, b, a))


def dome(points, faces, radius, height, z_base, segments=SEGMENTS, rings=4):
    sphere = (radius * radius + height * height) / (2 * height)
    center_z = z_base + height - sphere
    max_tan = math.asin(radius / sphere)
    points.append((0.0, 0.0, z_base + height))
    pole = len(points) - 1
    rings_points = []
    for r in range(1, rings + 1):
        theta = max_tan * r / rings
        ring = []
        for i in range(segments):
            a = 2 * math.pi * i / segments
            points.append(
                (
                    sphere * math.sin(theta) * math.cos(a),
                    sphere * math.sin(theta) * math.sin(a),
                    center_z + sphere * math.cos(theta),
                )
            )
            ring.append(len(points) - 1)
        rings_points.append(ring)
    for i in range(segments):
        j = (i + 1) % segments
        faces.append((pole, rings_points[0][i], rings_points[0][j]))
    for r in range(rings - 1):
        for i in range(segments):
            j = (i + 1) % segments
            faces.append(
                (rings_points[r][i], rings_points[r + 1][j], rings_points[r + 1][i])
            )
            faces.append(
                (rings_points[r][i], rings_points[r][j], rings_points[r + 1][j])
            )


def shape(color, points, faces):
    coords = ",\n    ".join(f"{x:.3f} {y:.3f} {z:.3f}" for x, y, z in points)
    index = ", ".join(str(v) for face in faces for v in (*face, -1))
    return (
        "Shape {\n"
        "  appearance Appearance { material Material { diffuseColor "
        f"{color[0]:.2f} {color[1]:.2f} {color[2]:.2f} }}}}\n"
        "  geometry IndexedFaceSet {\n"
        f"    coord Coordinate {{ point [\n    {coords}\n    ] }}\n"
        f"    coordIndex [ {index} ]\n"
        "    solid FALSE\n  }\n}"
    )


def main():
    destination = Path(__file__).resolve().parents[1] / "hardware" / "banana-power-rev-a" / "models" / "SW_Latch_2P_6mm.wrl"
    silver_points, silver_faces = [], []
    cylinder(silver_points, silver_faces, 4.75, 0.0, 1.8)  # nut
    cylinder(silver_points, silver_faces, 3.1, 0.0, 4.0)  # threaded bushing
    red_points, red_faces = [], []
    cylinder(red_points, red_faces, 4.0, 4.0, 7.8)  # button cap
    dome(red_points, red_faces, 4.0, 0.6, 7.8)  # cap dome
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(
        "#VRML V2.0 utf8\n# 6 mm round latching power switch placeholder.\n"
        "Transform { children [\n"
        + shape(SILVER, silver_points, silver_faces)
        + "\n"
        + shape(RED, red_points, red_faces)
        + "\n] }\n",
        encoding="ascii",
    )
    print(f"Generated {destination}")


if __name__ == "__main__":
    main()
