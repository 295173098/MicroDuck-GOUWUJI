"""Generate the GitHub STL views and README preview from the Robot HAT B1 STEP."""

import argparse
import hashlib
import io
from pathlib import Path
from tempfile import TemporaryDirectory
from urllib.request import urlopen
from zipfile import ZipFile

import cadquery as cq
import vtk


SOURCE_REVISION = "4de107991cd1b9ea79f58ba8d56ea1b3dfbf3ac3"
SOURCE_NAME = "ASE01187-B1_elec_RPI_Robot_HAT_STEP"
SOURCE_URL = (
    "https://raw.githubusercontent.com/pollen-robotics/elec_RPI_Robot_HAT/"
    f"{SOURCE_REVISION}/fab/{SOURCE_NAME}.zip"
)
SOURCE_SHA256 = "3c4b0cce3297f59a01d3d0152347c7c1d2964d8904191004a91962b59224f5b4"
PI_REFERENCE = "rasp_pi_zero_2_W_with_40_pin_male_connector v4"
OUTPUT_DIR = Path(__file__).resolve().parents[1] / "hardware" / "models"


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


def render_preview(assembly, destination):
    renderer = vtk.vtkRenderer()
    renderer.SetBackground(0.95, 0.97, 0.98)

    for shape, name, placement, original_color in assembly:
        triangles = vtk.vtkTriangleFilter()
        triangles.SetInputData(shape.moved(placement).toVtkPolyData(0.03, 0.3, normals=True))
        triangles.PassLinesOff()
        triangles.PassVertsOff()
        mapper = vtk.vtkPolyDataMapper()
        mapper.SetInputConnection(triangles.GetOutputPort())

        part = name.rsplit("/", 1)[-1]
        color = (0.28, 0.31, 0.34)
        if original_color:
            color = original_color.toTuple()[:3]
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


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--step", type=Path, help="use an extracted B1 STEP file")
    args = parser.parse_args()

    with TemporaryDirectory() as scratch:
        scratch = Path(scratch)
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
