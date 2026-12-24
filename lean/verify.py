"""Compile the proof and replay it with Lean 4.33.0, without using cached objects."""

import os
from pathlib import Path
import shutil
import subprocess
import tempfile

HERE = Path(__file__).resolve().parent


def main():
    version = (HERE / "lean-toolchain").read_text().strip().split(":v")[1]
    if not all(shutil.which(name) for name in ("lean", "leanchecker")):
        raise SystemExit(f"Put Lean {version} and its leanchecker on PATH.")
    env = dict(os.environ, LEAN_NUM_THREADS="1")
    env.pop("LEAN_PATH", None)
    with tempfile.TemporaryDirectory() as tmp:
        for name in ("lean-toolchain", "Counterexample.lean"):
            shutil.copyfile(HERE / name, Path(tmp) / name)

        def run(*cmd):
            print("+", *cmd, flush=True)
            result = subprocess.run(
                cmd,
                cwd=tmp,
                env=env,
                text=True,
                stdout=subprocess.PIPE,
                stderr=subprocess.STDOUT,
            )
            print(result.stdout, end="", flush=True)
            result.check_returncode()
            return result.stdout

        if f"version {version}," not in run("lean", "--version"):
            raise SystemExit(f"Expected Lean {version}.")
        log = run(
            "lean",
            "-j1",
            "-s131072",
            "--trust=0",
            "-o",
            "Counterexample.olean",
            "Counterexample.lean",
        )
        axioms = "depends on axioms: [propext, Classical.choice, Quot.sound]"
        expected = {
            "'Langton.cells_count' does not depend on any axioms",
            f"'Langton.never_periodic' {axioms}",
            f"'Langton.no_highway' {axioms}",
        }
        if not expected.issubset(log.splitlines()) or "sorry" in log:
            raise SystemExit("Unexpected axiom report or unfinished proof.")
        env["LEAN_PATH"] = tmp
        replay = run("leanchecker", "-v", "--fresh", "Counterexample")
        if "replaying Counterexample" not in replay:
            raise SystemExit("The checker did not report replaying Counterexample.")
    print("PASS. Lean checked the count, nonperiodicity and highway exclusion.")


if __name__ == "__main__":
    main()
