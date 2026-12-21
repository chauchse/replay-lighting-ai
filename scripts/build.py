from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
parts=["prompts/system.md","references/constraints.md","schemas/scene.schema.json","examples/static.json","examples/reactive-drums.json"]
text="\n\n".join("## "+x+"\n\n"+(ROOT/x).read_text(encoding="utf-8").strip() for x in parts)+"\n"
(ROOT/"dist/REPLAY-LIGHTING-PROMPT.md").write_text(text,encoding="utf-8")
