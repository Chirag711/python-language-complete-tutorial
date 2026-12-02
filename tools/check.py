"""Run all tutorial examples, solution tests, and capstone cases."""
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile

from linear_guide import EXPECTED as LINEAR_OUTPUT, TEST_MODULE as LINEAR_TESTS

ROOT = Path(__file__).resolve().parent.parent


def invoke(arguments, directory, expected=None, error=None):
    result = subprocess.run(
        [str(value) for value in arguments],
        cwd=directory,
        text=True,
        encoding="utf-8",
        errors="replace",
        capture_output=True,
        timeout=60,
        check=False,
    )
    if error is None:
        correct = result.returncode == 0 and not result.stderr
        if expected is not None:
            correct = correct and result.stdout == expected
    else:
        correct = result.returncode != 0 and error in result.stderr and not result.stdout
    if not correct:
        raise RuntimeError(
            f"{arguments!r} returned {result.returncode}\n"
            f"Expected: {expected or error!r}\nstdout: {result.stdout!r}\nstderr: {result.stderr!r}"
        )


def compile_program(meta, source, work):
    language = meta["language"]
    if language == "python":
        return [sys.executable, source]
    if language == "cpp":
        executable = work / ("example.exe" if os.name == "nt" else "example")
        invoke(
            [os.environ.get("CXX", "g++"), "-std=c++20", "-Wall", "-Wextra", "-Wpedantic",
             "-Werror", "-pthread", source, "-o", executable],
            work,
        )
        return [executable]
    java_home = os.environ.get("JAVA_HOME")
    java_bin = Path(java_home) / "bin" if java_home else None
    javac = java_bin / "javac" if java_bin else "javac"
    java = java_bin / "java" if java_bin else "java"
    invoke([javac, "--release", "17", "-Xlint:all", "-Werror", "-d", work, source], work)
    return [java, "-ea", "-cp", work, source.stem]


def main():
    content = ROOT / "content"
    meta = json.loads((content / "course.json").read_text(encoding="utf-8"))
    lesson_specs = [
        lesson for file in sorted(content.glob("lessons-*.json"))
        for lesson in json.loads(file.read_text(encoding="utf-8"))
    ]
    project = json.loads((content / "project.json").read_text(encoding="utf-8"))
    with tempfile.TemporaryDirectory(prefix="course-check-") as directory:
        work = Path(directory)
        sources = sorted((ROOT / "examples").glob("*"))
        for lesson, source in zip(lesson_specs, sources, strict=True):
            program = compile_program(meta, source, work)
            invoke(program, work, expected=lesson["out"].rstrip("\n") + "\n")
        program = compile_program(meta, ROOT / meta["solution"], work)
        invoke(program, work, expected=meta["solution_output"] + "\n")
        program = compile_program(meta, ROOT / project["file"], work)
        for case in project["tests"]:
            if "file" in case:
                file = work / case["file"]["name"]
                file.write_text(case["file"]["content"], encoding="utf-8", newline="\n")
            invoke(program + case["args"], work, expected=case.get("stdout"), error=case.get("stderr"))
    invoke([sys.executable, "-m", "guides.linear_structures"], ROOT, expected=LINEAR_OUTPUT)
    invoke([sys.executable, "-m", LINEAR_TESTS], ROOT)
    invoke([sys.executable, ROOT / "tools/build_site.py", "--check"], ROOT)
    invoke([sys.executable, ROOT / "tools/check_site.py"], ROOT)
    print(f"Passed {len(lesson_specs)} examples, the worked solutions, capstone cases, linear structures tests, and generated content checks.")


if __name__ == "__main__":
    main()
