from __future__ import annotations

import os
import platform
import shutil
import subprocess
import sys
from pathlib import Path


REQUIRED_DIRECTORIES = [
    "agents",
    "brain",
    "memory",
    "emotion",
    "perception",
    "motion",
    "simulation",
    "robot_description",
    "ros2",
    "hardware",
    "infra",
    "tests",
    "scripts",
    "docs",
    "docs/decisions",
    "src/doraemon",
    "src/doraemon/core",
    "src/doraemon/interfaces",
    "src/doraemon/perception",
    "src/doraemon/motion",
    "src/doraemon/adapters",
]


def project_root() -> Path:
    return Path(__file__).resolve().parents[1]


def run_command(command: list[str]) -> tuple[bool, str]:
    try:
        result = subprocess.run(
            command,
            check=False,
            capture_output=True,
            text=True,
            timeout=5,
        )
    except (OSError, subprocess.SubprocessError) as exc:
        return False, str(exc)

    output = (result.stdout or result.stderr).strip()
    first_line = output.splitlines()[0] if output else ""
    return result.returncode == 0, first_line


def print_check(name: str, status: str, detail: str = "") -> None:
    if detail:
        print(f"{name:<34} {status:<10} {detail}")
    else:
        print(f"{name:<34} {status}")


def check_nvidia_gpu() -> None:
    if shutil.which("nvidia-smi") is None:
        print_check("NVIDIA GPU", "OPTIONAL", "NOT FOUND")
        return

    ok, detail = run_command(["nvidia-smi", "--query-gpu=name", "--format=csv,noheader"])
    if ok and detail:
        print_check("NVIDIA GPU", "FOUND", detail)
    else:
        print_check("NVIDIA GPU", "OPTIONAL", "nvidia-smi present but no GPU reported")


def check_ros2() -> None:
    if shutil.which("ros2") is None:
        print_check("ROS2", "OPTIONAL", "NOT FOUND")
        return

    ok, detail = run_command(["ros2", "--help"])
    print_check("ROS2", "FOUND" if ok else "OPTIONAL", detail or "ros2 command detected")


def check_isaac() -> None:
    hints = [
        os.environ.get("ISAACSIM_PATH"),
        os.environ.get("ISAAC_SIM_PATH"),
        os.environ.get("ISAACLAB_PATH"),
        os.environ.get("ISAAC_LAB_PATH"),
    ]
    existing_hints = [Path(value) for value in hints if value and Path(value).exists()]

    python_modules = ["isaacsim", "omni.isaac.kit", "isaaclab"]
    found_modules: list[str] = []
    for module in python_modules:
        ok, _ = run_command([sys.executable, "-c", f"import {module}"])
        if ok:
            found_modules.append(module)

    if existing_hints or found_modules:
        details = []
        details.extend(str(path) for path in existing_hints)
        details.extend(found_modules)
        print_check("Isaac Sim / Isaac Lab", "POSSIBLE", ", ".join(details))
    else:
        print_check("Isaac Sim / Isaac Lab", "OPTIONAL", "NOT FOUND")


def main() -> int:
    root = project_root()

    print("Doraemon Robot Doctor")
    print("=" * 22)
    print_check("OS", "OK", f"{platform.system()} {platform.release()} ({platform.platform()})")
    print_check("Python Version", "OK", sys.version.split()[0])

    git_path = shutil.which("git")
    if git_path is None:
        print_check("Git", "NOT FOUND", "Install Git before using the full workflow")
    else:
        ok, detail = run_command(["git", "--version"])
        print_check("Git", "OK" if ok else "FOUND", detail or git_path)

    print_check("Project Root", "OK" if root.exists() else "NOT FOUND", str(root))

    for directory in REQUIRED_DIRECTORIES:
        path = root / directory
        print_check(f"Directory: {directory}", "OK" if path.is_dir() else "MISSING")

    check_nvidia_gpu()
    check_ros2()
    check_isaac()

    print()
    print("Optional robotics dependencies may be absent during Windows Phase 0 development.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
