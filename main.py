# SPDX-License-Identifier: GPL-3.0
"""Entry point for the Android SDL2 bootstrap."""
import os
import sys
from pathlib import Path

if __name__ == "__main__":
    app_dir = str(Path(__file__).resolve().parent)
    os.chdir(app_dir)
    sys.path.insert(0, app_dir)
    print('Tuxemon app directory:', app_dir, flush=True)
    print('Tuxemon launcher files:', os.listdir(app_dir), flush=True)
    from run_tuxemon import launch_game

    launch_game([])
