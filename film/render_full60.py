import sys
sys.path.insert(0, "/home/hatch/.claude/skills/cinetic-studio/scripts")
import stage as st
import scene60

st.render(scene60.scene, "work/master60.mp4", 60, fps=60, samples=3,
          cache="work/final-parts", chunk=300,
          inputs=["scene60.py"], revision="final60 take2")
print("done master60")
