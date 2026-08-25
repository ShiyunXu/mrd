from __future__ import annotations

import os
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
BACKEND_ROOT = ROOT / "mrd-viz" / "backend"
EXTENSION_ROOT = ROOT / "mrd-viz" / "extension" / "mrd-viz"
MEDIA_ROOT = EXTENSION_ROOT / "media" / "backend"
ENTRYPOINT = BACKEND_ROOT / "packaging" / "mrd_viz_entry.py"
SRC_ROOT = BACKEND_ROOT / "src"
DIST_ROOT = MEDIA_ROOT
WORK_ROOT = ROOT / "mrd-viz" / ".build" / "pyinstaller"


def run(command: list[str], *, cwd: Path | None = None) -> None:
    print("+", " ".join(command))
    subprocess.run(command, cwd=cwd, check=True)


def main() -> None:
    print(f"Building bundled MRD Viz backend into {MEDIA_ROOT}")
    MEDIA_ROOT.mkdir(parents=True, exist_ok=True)
    if WORK_ROOT.exists():
        shutil.rmtree(WORK_ROOT)
    if DIST_ROOT.exists():
        shutil.rmtree(DIST_ROOT)
    MEDIA_ROOT.mkdir(parents=True, exist_ok=True)

    run([sys.executable, "-m", "pip", "install", "--upgrade", "pip", "pyinstaller"])
    try:
        run([
            sys.executable,
            "-m",
            "pip",
            "install",
            "mrd-python==2.2.1",
            "numpy>=2.2.6",
            "pillow>=11.1.0",
        ])
    except subprocess.CalledProcessError:
        run([
            sys.executable,
            "-m",
            "pip",
            "install",
            "mrd-python==2.1.1",
            "numpy>=2.2.6",
            "pillow>=11.1.0",
        ])

    build_command = [
        sys.executable,
        "-m",
        "PyInstaller",
        "--noconfirm",
        "--clean",
        "--distpath",
        str(DIST_ROOT),
        "--workpath",
        str(WORK_ROOT),
        "--paths",
        str(SRC_ROOT),
        "--name",
        "mrd-viz",
        "--onedir",
        str(ENTRYPOINT),
    ]
    run(build_command, cwd=BACKEND_ROOT)

    binary_name = "mrd-viz.exe" if os.name == "nt" else "mrd-viz"
    bundled_dir = DIST_ROOT / "mrd-viz"
    bundled_binary = bundled_dir / binary_name
    if not bundled_binary.exists():
        raise FileNotFoundError(f"Expected bundled backend at {bundled_binary}")

    print(f"Bundled backend created at {bundled_binary}")


if __name__ == "__main__":
    main()
