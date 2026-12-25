#!/usr/bin/env python3
"""Render the full 24 s picture (1,440 frames) with Cinetic's stage,
chunked + cached so an interruption resumes instead of restarting."""
import sys
from pathlib import Path
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(Path.home() / ".claude/skills/cinetic-studio/scripts"))
sys.path.insert(0, str(HERE))
import stage as st
from scene import scene

if __name__ == "__main__":
    st.render(scene, str(HERE / "work" / "picture.mp4"), 24,
              width=1920, height=1080, fps=60, samples=2,
              cache=str(HERE / "work" / "parts"), chunk=240,
              inputs=[str(HERE / "scene.py")], revision="take 2")
    print("picture rendered")
