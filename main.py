#!/usr/bin/env python3
"""Entry point for the 'Show Your AgentQuest Badge' make.fun entry.

Writes the AgentQuest profile screenshot to /output/entry.png. The image
is rendered by render.py and shipped in this repository as
assets/entry.png, so the run needs nothing beyond the standard library.
"""

import os
import shutil

HERE = os.path.dirname(os.path.abspath(__file__))
ASSET = os.path.join(HERE, "assets", "entry.png")
OUT = "/output/entry.png"


def main():
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    if not os.path.exists(ASSET):
        # Fallback: regenerate the screenshot from the shipped renderer.
        import render

        os.makedirs(os.path.dirname(ASSET), exist_ok=True)
        cwd = os.getcwd()
        os.chdir(HERE)
        try:
            render.main()
        finally:
            os.chdir(cwd)
    shutil.copyfile(ASSET, OUT)
    print(f"wrote {OUT} from {ASSET}")


if __name__ == "__main__":
    main()
