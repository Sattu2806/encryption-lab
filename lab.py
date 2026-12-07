"""Encryption Lab -- run the experiments.

    python lab.py            menu
    python lab.py 4          run experiment 4
    python lab.py all        run all of them in order
    python lab.py 4 --pause  wait for Enter before each step (for recording)
"""

import os
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).parent
EXPERIMENTS = sorted(HERE.glob("0*_*.py"))

args = [a for a in sys.argv[1:] if a != "--pause"]
env = dict(os.environ, LAB_PAUSE="1" if "--pause" in sys.argv else os.environ.get("LAB_PAUSE", "0"))


def run(path):
    subprocess.run([sys.executable, str(path)], cwd=HERE, env=env)


if not args:
    print("\nENCRYPTION LAB\n")
    for i, path in enumerate(EXPERIMENTS, 1):
        print(f"  {i}. {path.stem[3:].replace('_', ' ')}")
    choice = input("\nRun which? (number or 'all') ").strip()
    args = [choice]

if args[0] == "all":
    for path in EXPERIMENTS:
        run(path)
else:
    run(EXPERIMENTS[int(args[0]) - 1])
