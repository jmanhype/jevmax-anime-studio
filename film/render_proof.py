#!/usr/bin/env python3
"""Render the Beat 1->2 moving proof (frames 0-479) with Cinetic's stage."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path.home() / ".claude/skills/cinetic-studio/scripts"))
sys.path.insert(0, str(Path(__file__).resolve().parent))
import stage as st
from scene import scene

if __name__ == "__main__":
    st.render(scene, str(Path(__file__).parent / "work" / "proof-b1b2.mp4"),
              8, width=1920, height=1080, fps=60, samples=2, start=0, stop=480)
    print("proof rendered")
