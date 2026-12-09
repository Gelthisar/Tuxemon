# SPDX-License-Identifier: GPL-3.0
"""Entry point for the Android SDL2 bootstrap."""
import os
from pathlib import Path

if __name__ == "__main__":
    os.chdir(Path(__file__).resolve().parent)
    from run_tuxemon import launch_game

    launch_game([])
