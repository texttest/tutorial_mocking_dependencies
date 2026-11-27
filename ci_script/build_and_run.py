#!/usr/bin/env python
"""Set up this exercise's Python environment with uv, check it, and start TextTest, on Linux or macOS.

Run it from anywhere:

    python build_and_run.py                  # run the tests
    python build_and_run.py -rectraffic 1    # any further arguments go to TextTest, e.g. to record

It needs uv, git and gcc on PATH. TextTest and CaptureMock run through uvx, so nothing else needs installing
first. The program under test runs in this folder's uv environment (see "interpreter" in config.ci),
which is where CaptureMock and the program's own dependencies are installed.

This is the TextTest console: when a test fails it asks whether to view the differences or approve
them. The exit code is TextTest's: 0 when every test passed.
"""

import shutil
import subprocess
import sys
from pathlib import Path

EXERCISE_DIR = Path(__file__).resolve().parent
APP = "ci"
REQUIRED_TOOLS = ["uv", "git", "gcc"]
# The program under test must be able to import these, or CaptureMock can't replay Python calls
REQUIRED_MODULES = ["capturemock", "aiosmtpd"]
TEXTTEST = ["uvx", "--from", "texttest", "--with", "capturemock", "texttestc"]


def check_required_tools() -> None:
    missing = [tool for tool in REQUIRED_TOOLS if shutil.which(tool) is None]
    if missing:
        sys.exit(
            f"Not found on PATH: {', '.join(missing)}. Please install and try again."
            + ("\nTo install uv, see https://docs.astral.sh/uv/getting-started/installation/" if "uv" in missing else "")
        )


def run(command: list[str]) -> int:
    print("$", " ".join(command), flush=True)
    return subprocess.run(command, check=False, cwd=EXERCISE_DIR).returncode


def check_environment() -> bool:
    imports = "import " + ", ".join(REQUIRED_MODULES)
    if run(["uv", "run", "--quiet", "python", "-c", imports]) != 0:
        print(f"The uv environment in {EXERCISE_DIR} can't do '{imports}'.", file=sys.stderr)
        return False
    return True


def main() -> int:
    check_required_tools()
    if run(["uv", "sync", "--quiet"]) != 0 or not check_environment():
        return 1
    return run([*TEXTTEST, "-d", str(EXERCISE_DIR), "-a", APP, "-con", *sys.argv[1:]])


if __name__ == "__main__":
    sys.exit(main())
