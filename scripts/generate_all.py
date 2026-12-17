#!/usr/bin/env python3
"""一键生成全部主板标注图、系统原理图与方案 B 改装接线图。"""

from pathlib import Path
import subprocess
import sys

SCRIPTS_DIR = Path(__file__).resolve().parent
SCRIPTS = [
    "make_annotated.py",
    "make_schematic_sys.py",
    "make_plan_b.py",
    "make_scope_tp.py",
]

def main() -> None:
    for script in SCRIPTS:
        path = SCRIPTS_DIR / script
        print(f"==> Running {script} ...")
        subprocess.run([sys.executable, str(path)], check=True)
    print("All schematics generated successfully in docs/.")

if __name__ == "__main__":
    main()
