"""Run any project file with Django already set up, so its `if __name__ == "__main__":` block works.

Used by the "Django: Debug current file" launch config: python .vscode/django_run.py <file>
"""

import os
import runpy
import sys
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PROJECT_ROOT))
os.environ.setdefault("DJANGO_SETTINGS_MODULE", "core.settings")

import django  # noqa: E402

django.setup()

target = sys.argv[1]
sys.argv = sys.argv[1:]  # the target file sees itself as argv[0]
runpy.run_path(target, run_name="__main__")
