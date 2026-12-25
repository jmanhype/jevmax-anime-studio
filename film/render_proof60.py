import sys
sys.path.insert(0, "/home/hatch/.claude/skills/cinetic-studio/scripts")
import stage as st
import scene60

a, b, name = int(sys.argv[1]), int(sys.argv[2]), sys.argv[3]
st.render(scene60.scene, f"work/{name}.mp4", 60, fps=60, start=a, stop=b,
          samples=2, cache=f"work/parts-{name}", chunk=120,
          inputs=["scene60.py"], revision=name)
print("done", name)
