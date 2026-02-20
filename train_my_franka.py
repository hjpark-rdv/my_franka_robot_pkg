import os
import runpy
import sys

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
SRC_DIR = os.path.join(SCRIPT_DIR, "src")
if SRC_DIR not in sys.path:
    sys.path.insert(0, SRC_DIR)

import my_franka_tasks  # noqa: F401

REPO_ROOT = os.path.abspath(os.path.join(SCRIPT_DIR, "../.."))
TRAIN_SCRIPT = os.path.join(REPO_ROOT, "scripts", "reinforcement_learning", "rsl_rl", "train.py")
TRAIN_SCRIPT_DIR = os.path.dirname(TRAIN_SCRIPT)
if TRAIN_SCRIPT_DIR not in sys.path:
    sys.path.insert(0, TRAIN_SCRIPT_DIR)

runpy.run_path(TRAIN_SCRIPT, run_name="__main__")
