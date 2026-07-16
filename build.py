#!/usr/bin/env python3
"""
Build Today CLI with PyInstaller.

  python build.py     ->  build/Today.exe

Cleans all build artifacts after compilation, keeps only the exe.
"""

import os
import sys
import shutil
import subprocess
from pathlib import Path


PROJECT_DIR = Path(__file__).resolve().parent
BUILD_DIR = PROJECT_DIR / "build"
DIST_DIR = PROJECT_DIR / "dist"
SPEC_FILE = PROJECT_DIR / "today.spec"
EXE_NAME = "Today.exe"


def clean_build():
    for d in [DIST_DIR]:
        if d.exists():
            shutil.rmtree(d)
    if SPEC_FILE.exists():
        SPEC_FILE.unlink()
    build_work = BUILD_DIR / "build"
    if build_work.exists():
        shutil.rmtree(build_work)


def build_exe():
    print("=== Building Today CLI with PyInstaller ===")
    BUILD_DIR.mkdir(parents=True, exist_ok=True)

    try:
        import PyInstaller
    except ImportError:
        print("Installing PyInstaller...")
        subprocess.check_call([sys.executable, "-m", "pip", "install", "pyinstaller"])

    result = subprocess.run([
        sys.executable, "-m", "PyInstaller",
        "--onefile",
        "--name", "Today",
        "--distpath", str(BUILD_DIR),
        "--workpath", str(DIST_DIR / "build"),
        "--specpath", str(PROJECT_DIR),
        "--add-data", f"config{os.pathsep}config",
        "--add-data", f"core{os.pathsep}core",
        "--add-data", f"cli{os.pathsep}cli",
        "--add-data", f"utils{os.pathsep}utils",
        "--add-data", f"plugins{os.pathsep}plugins",
        "--hidden-import", "art",
        "--hidden-import", "yaml",
        "--hidden-import", "colorama",
        "--hidden-import", "requests",
        "--hidden-import", "lunardate",
        "--hidden-import", "PIL",
        "--collect-all", "art",
        "--collect-all", "lunardate",
        "--clean",
        "--noconfirm",
        str(PROJECT_DIR / "__main__.py"),
    ], cwd=str(PROJECT_DIR))

    if result.returncode != 0:
        print(f"Build failed with code {result.returncode}")
        sys.exit(1)

    exe_path = BUILD_DIR / EXE_NAME
    if not exe_path.exists():
        print(f"Error: {exe_path} not found after build")
        sys.exit(1)

    clean_build()

    print(f"\n=== Build complete: {exe_path} ===")
    print(f"  Size: {exe_path.stat().st_size / 1024 / 1024:.1f} MB")


def main():
    build_exe()


if __name__ == "__main__":
    main()
