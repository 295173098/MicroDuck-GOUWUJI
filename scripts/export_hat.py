"""Generate the GitHub 3D models and previews for the MicroDuck boards."""

import argparse
import hashlib
import io
from pathlib import Path
import re
import struct
import subprocess
from tempfile import TemporaryDirectory
from urllib.request import urlopen
import xml.etree.ElementTree as ET
from zipfile import ZipFile


SOURCE_REVISION = "4de107991cd1b9ea79f58ba8d56ea1b3dfbf3ac3"
SOURCE_NAME = "ASE01187-B1_elec_RPI_Robot_HAT_STEP"
SOURCE_URL = (
    "https://raw.githubusercontent.com/pollen-robotics/elec_RPI_Robot_HAT/"
    f"{SOURCE_REVISION}/fab/{SOURCE_NAME}.zip"
)
SOURCE_SHA256 = "3c4b0cce3297f59a01d3d0152347c7c1d2964d8904191004a91962b59224f5b4"
PI_REFERENCE = "rasp_pi_zero_2_W_with_40_pin_male_connector v4"
OUTPUT_DIR = Path(__file__).resolve().parents[1] / "hardware" / "models"
REV_A_PROJECT = OUTPUT_DIR.parent / "hat-rev-a"
KICAD_BOARDS = {
    "hat-rev-b": ("elec_RPI_Robot_HAT.kicad_pcb", "gowuji-hat-rev-b", "1.20"),
    "hat-rev-c": ("elec_RPI_Robot_HAT.kicad_pcb", "gowuji-hat-rev-c-layout", "1.20"),
    "imu2dxl-rev-a": ("imu_to_dxl.kicad_pcb", "gowuji-imu2dxl-rev-a", "0.82"),
    "banana-power-rev-a": ("banana_power.kicad_pcb", "gowuji-banana-power-rev-a", "0.90"),
}


def download_step(directory):
    with urlopen(SOURCE_URL, timeout=30) as response:
        archive = response.read()
    if hashlib.sha256(archive).hexdigest() != SOURCE_SHA256:
        raise ValueError("Robot HAT B1 STEP archive did not match the expected SHA-256")

    step = directory / f"{SOURCE_NAME}.step"
    with ZipFile(io.BytesIO(archive)) as source:
        step.write_bytes(source.read(step.name))
    return step


def export_stl(shape, destination, tolerance):
    if not shape.exportStl(
        str(destination), tolerance=tolerance, angularTolerance=0.3, relative=False
    ):
        raise RuntimeError(f"STL export failed for {destination.name}")
    if destination.stat().st_size >= 10_000_000:
        raise RuntimeError(f"{destination.name} exceeds GitHub's 10 MB 3D preview limit")


def render_preview(assembly, destination, *, mask_color=None, print_texture=None):
    import vtk

    renderer = vtk.vtkRenderer()
    background = (0.98, 0.96, 0.92) if mask_color else (0.95, 0.97, 0.98)
    renderer.SetBackground(*background)

    for shape, name, placement, original_color in assembly:
        triangles = vtk.vtkTriangleFilter()
        placed_shape = shape.moved(placement)
        triangles.SetInputData(placed_shape.toVtkPolyData(0.03, 0.3, normals=True))
        triangles.PassLinesOff()
        triangles.PassVertsOff()
        mapper = vtk.vtkPolyDataMapper()
        mapper.SetInputConnection(triangles.GetOutputPort())

        part = name.rsplit("/", 1)[-1]
        color = (0.28, 0.31, 0.34)
        if original_color:
            color = original_color.toTuple()[:3]
        if mask_color:
            # KiCad's STEP exports the PCB laminate without solder mask or ink.
            bounds = placed_shape.BoundingBox()
            if bounds.xlen > 60 and bounds.ylen > 25 and bounds.zlen < 2:
                color = mask_color
                if print_texture is not None:
                    add_print_texture(renderer, bounds, print_texture)
        if part.startswith("J"):
            color = (0.72, 0.75, 0.78)
        if part == "U11":
            color = (1.0, 0.40, 0.06)

        actor = vtk.vtkActor()
        actor.SetMapper(mapper)
        actor.GetProperty().SetColor(*color)
        renderer.AddActor(actor)

    window = vtk.vtkRenderWindow()
    window.SetOffScreenRendering(1)
    window.SetSize(1200, 600)
    window.SetMultiSamples(8)
    window.AddRenderer(renderer)

    camera = renderer.GetActiveCamera()
    camera.ParallelProjectionOn()
    camera.SetPosition(0.30, -0.60, 1.0)
    camera.SetViewUp(0, 1, 0)
    renderer.ResetCamera()
    camera.Zoom(1.48)
    window.Render()

    capture = vtk.vtkWindowToImageFilter()
    capture.SetInput(window)
    capture.ReadFrontBufferOff()
    writer = vtk.vtkPNGWriter()
    writer.SetFileName(str(destination))
    writer.SetInputConnection(capture.GetOutputPort())
    writer.Write()
    window.Finalize()
    if writer.GetErrorCode() or not destination.is_file():
        raise RuntimeError("Robot HAT preview render failed")


def add_print_texture(renderer, bounds, image_path):
    import vtk

    # STEP reverses the PCB drawing's Y direction; VTK reads the PNG bottom-up.
    surface = vtk.vtkPlaneSource()
    z = bounds.zmax + 0.012
    surface.SetOrigin(bounds.xmin, bounds.ymin, z)
    surface.SetPoint1(bounds.xmax, bounds.ymin, z)
    surface.SetPoint2(bounds.xmin, bounds.ymax, z)

    reader = vtk.vtkPNGReader()
    reader.SetFileName(str(image_path))
    texture = vtk.vtkTexture()
    texture.SetInputConnection(reader.GetOutputPort())
    texture.InterpolateOn()

    mapper = vtk.vtkPolyDataMapper()
    mapper.SetInputConnection(surface.GetOutputPort())
    actor = vtk.vtkActor()
    actor.SetMapper(mapper)
    actor.SetTexture(texture)
    actor.GetProperty().LightingOff()
    renderer.AddActor(actor)


def rasterize_print(svg_path, width, height):
    from PIL import Image
    from resvg_py import svg_to_bytes

    artwork = ET.parse(svg_path).getroot()
    artwork.set("width", str(width))
    artwork.set("height", str(height))
    rendered = svg_to_bytes(svg_string=ET.tostring(artwork, encoding="unicode"),
                            dpi=96.0, skip_system_fonts=True)
    with Image.open(io.BytesIO(rendered)) as source:
        return source.convert("RGBA")


def render_front_print(kicad_cli, pcb, destination, print_ink):
    from PIL import Image

    render = destination.with_name("rev-a-kicad-render.png")
    subprocess.run(
        [kicad_cli, "pcb", "render", "--side", "top", "--width", "2160", "--height", "1160",
         "--background", "transparent", "--quality", "high", "--zoom", "1.24",
         "--light-top", "0.70,0.64,0.55", "--light-camera", "0.33,0.30,0.25",
         "--light-side", "0.24", "--output", str(render), str(pcb)],
        check=True,
    )
    with Image.open(render) as source:
        board = source.convert("RGBA")
    # The opaque orthographic silhouette maps to the nominal 65 × 30.9 mm outline.
    opaque_outline = board.getchannel("A").point(lambda alpha: 255 if alpha >= 248 else 0)
    bounds = opaque_outline.getbbox()
    if bounds is None:
        raise RuntimeError("KiCad top render is empty")
    left, top, right, bottom = bounds
    width, height = right - left, bottom - top
    if abs(width / height - 65 / 30.9) > 0.03:
        raise RuntimeError("KiCad top render does not match the Rev A board outline")

    canvas = Image.new("RGBA", board.size, "#F8F3EA")
    canvas.alpha_composite(board)
    canvas.alpha_composite(print_ink.resize((width, height), Image.Resampling.LANCZOS), (left, top))
    canvas.crop((left - 58, top - 54, right + 58, bottom + 62)).convert("RGB").save(destination)


def component_box(size, center):
    import cadquery as cq

    return cq.Workplane("XY").box(*size).translate(center).val()


def build_amp_model(destination):
    """Model the CJT A2007WV-3P envelope and pin positions for assembly review."""
    import cadquery as cq

    plastic = cq.Color(0.88, 0.86, 0.80)
    metal = cq.Color(0.72, 0.68, 0.52)
    # The model's +Y maps to -Y in the KiCad footprint drawing.
    base = component_box((7.96, 3.6, 1.7), (0, -0.2, 0.85))
    back = component_box((7.96, 0.55, 5.1), (0, 1.325, 4.25))
    back = back.cut(component_box((1.3, 0.75, 1.0), (0, 1.325, 6.55)))
    connector = cq.Assembly(base.fuse(back), name="CJT-A2007WV-3P", color=plastic)
    for side in (-1, 1):
        sidewall = component_box((0.6, 2.6, 5.1), (side * 3.68, 0.3, 4.25))
        connector.add(sidewall, color=plastic)
    for x in (-2, 0, 2):
        pin = cq.Workplane("XY").circle(0.30).extrude(9.3).translate((x, 0, -3.2))
        connector.add(pin, color=metal)
    connector.export(str(destination))


def build_audio_model(destination):
    """Model the CJT A1251WV-2P vertical connector from its dimensional drawing."""
    import cadquery as cq

    housing = component_box((4.30, 3.20, 4.70), (0, -0.4, 2.35))
    cavity = component_box((3.55, 2.38, 4.4), (0, -0.4, 3.55))
    key_slot = component_box((1.1, 0.65, 1.25), (0, 1.02, 4.30))
    pins = [component_box((0.30, 0.30, 6.3), (x, 0, 0.85)) for x in (-0.625, 0.625)]
    # A single solid lets CadQuery import both KiCad occurrences of the shared STEP model.
    connector = housing.cut(cavity).cut(key_slot).fuse(*pins)
    cq.exporters.export(connector, str(destination))


def prepare_rev_a_models(scratch, b1_step):
    import cadquery as cq

    models = REV_A_PROJECT / "models"
    models.mkdir(exist_ok=True)
    amp = models / "cjt-a2007wv-3p.step"
    if not amp.is_file():
        build_amp_model(amp)
    audio = models / "cjt-a1251wv-2p.step"
    if not audio.is_file():
        build_audio_model(audio)

    legacy = {"J4": "b1-j4-header.step", "MK1": "b1-mk1-microphone.step"}
    missing = {ref: models / filename for ref, filename in legacy.items()
               if not (models / filename).is_file()}
    if missing:
        original = cq.Assembly.importStep(str(b1_step or download_step(scratch)))
        for ref, path in missing.items():
            cq.exporters.export(original.objects[ref].obj, str(path))


def export_rev_a(scratch, kicad_cli, b1_step):
    import cadquery as cq

    prepare_rev_a_models(scratch, b1_step)
    pcb = REV_A_PROJECT / "elec_RPI_Robot_HAT.kicad_pcb"
    step = scratch / "gowuji-hat-rev-a.step"
    subprocess.run(
        [kicad_cli, "pcb", "export", "step", "--subst-models", "--no-dnp", "--output", str(step),
         str(pcb)],
        check=True,
    )
    # KiCad writes reference designators on the occurrences, even for shared models.
    placed = set(re.findall(r"NEXT_ASSEMBLY_USAGE_OCCURRENCE\('[^']+',\s*'([^']+)'",
                            step.read_text(encoding="utf-8", errors="replace")))
    missing = {"J1", "J2", "J4", "J15", "MK1", "U11"} - placed
    if missing:
        raise RuntimeError(f"KiCad STEP export is missing models for {', '.join(sorted(missing))}")
    board = cq.Assembly.importStep(str(step))
    export_stl(board.toCompound(), scratch / "gowuji-hat-rev-a.stl", tolerance=0.07)
    stackup_mask = re.search(
        r'\(layer "F\.Mask"\s+\(type "Top Solder Mask"\)\s+\(thickness [^()]+\)\s+\(color "#([0-9A-Fa-f]{6})',
        pcb.read_text(encoding="utf-8"),
    )
    if not stackup_mask:
        raise RuntimeError("Rev A must specify an RGB solder-mask color in the KiCad stackup")
    rgb = tuple(channel / 255 for channel in bytes.fromhex(stackup_mask[1]))

    print_ink = rasterize_print(pcb.with_name("microduck-color-print.svg"), 1950, 927)
    texture = scratch / "rev-a-print.png"
    print_ink.save(texture)
    render_preview(board, scratch / "gowuji-hat-rev-a.png", mask_color=rgb, print_texture=texture)

    front = scratch / "gowuji-hat-rev-a-front.png"
    render_front_print(kicad_cli, pcb, front, print_ink)
    return ("gowuji-hat-rev-a.stl", "gowuji-hat-rev-a.png", front.name)



def compact_stl(source, destination):
    """Keep KiCad's mesh geometry and write it in binary STL for GitHub."""
    with source.open("rb") as stream:
        header = stream.read(84)
    if len(header) == 84 and source.stat().st_size == 84 + 50 * struct.unpack_from("<I", header, 80)[0]:
        destination.write_bytes(source.read_bytes())
    else:
        triangle = struct.Struct("<12fH")
        count = 0
        facet = []
        with source.open(encoding="ascii") as stream, destination.open("wb") as output:
            output.write(b"KiCad STL".ljust(84, b"\0"))
            for line in stream:
                tokens = line.split()
                if tokens[:2] == ["facet", "normal"]:
                    facet = [float(value) for value in tokens[2:]]
                elif tokens[:1] == ["vertex"]:
                    facet.extend(float(value) for value in tokens[1:])
                elif tokens == ["endfacet"]:
                    output.write(triangle.pack(*facet, 0))
                    count += 1
            if not count:
                raise RuntimeError(f"No triangles in {source.name}")
            output.seek(80)
            output.write(struct.pack("<I", count))

    if destination.stat().st_size >= 10_000_000:
        raise RuntimeError(f"{destination.name} exceeds GitHub's 10 MB 3D preview limit")


def export_kicad_board(scratch, kicad_cli, board_key):
    filename, stem, preview_zoom = KICAD_BOARDS[board_key]
    pcb = OUTPUT_DIR.parent / board_key / filename
    native_stl = scratch / "native.stl"
    model = scratch / f"{stem}.stl"
    subprocess.run(
        [kicad_cli, "pcb", "export", "stl", "--subst-models", "--no-dnp",
         "--output", str(native_stl), str(pcb)],
        check=True,
    )
    compact_stl(native_stl, model)
    previews = {"top": f"{stem}.png"}
    if board_key == "hat-rev-c":
        previews["bottom"] = f"{stem}-back.png"
    for side, preview in previews.items():
        subprocess.run(
            [kicad_cli, "pcb", "render", "--side", side, "--width", "1400", "--height", "860",
             "--background", "opaque", "--quality", "high", "--zoom", preview_zoom,
             "--output", str(scratch / preview), str(pcb)],
            check=True,
        )
    return model.name, *previews.values()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--step", type=Path, help="use an extracted B1 STEP file")
    board = parser.add_mutually_exclusive_group()
    board.add_argument("--rev-a", action="store_true", help="export the Rev A HAT")
    board.add_argument("--board", choices=KICAD_BOARDS, help="export a revised KiCad board")
    parser.add_argument("--kicad-cli", default="kicad-cli", help="KiCad CLI executable")
    args = parser.parse_args()

    with TemporaryDirectory() as scratch:
        scratch = Path(scratch)
        if args.board:
            outputs = export_kicad_board(scratch, args.kicad_cli, args.board)
        elif args.rev_a:
            outputs = export_rev_a(scratch, args.kicad_cli, args.step)
        else:
            import cadquery as cq

            step = args.step or download_step(scratch)
            board = cq.Assembly.importStep(str(step))
            board.remove(PI_REFERENCE)
            imu = board.objects["U11"].obj

            outputs = ("robot-hat-b1.stl", "bmi088-u11.stl", "robot-hat-b1.png")
            export_stl(board.toCompound(), scratch / outputs[0], tolerance=0.06)
            export_stl(imu, scratch / outputs[1], tolerance=0.01)
            render_preview(board, scratch / outputs[2])

        OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
        for name in outputs:
            (OUTPUT_DIR / name).write_bytes((scratch / name).read_bytes())
            print(f"Generated {name}")


if __name__ == "__main__":
    main()
