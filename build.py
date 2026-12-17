from pathlib import Path
from datetime import date
import json

root = Path(__file__).resolve().parent
notes = json.loads((root / "notes.json").read_text(encoding="utf-8-sig"))
lines = ["# AED · Journal de développement / Development log", ""]
for note in sorted(notes, key=lambda x: x["date"], reverse=True):
    if set(note) != {"date", "fr", "en"}:
        raise ValueError("Champs attendus : date, fr, en")
    day = date.fromisoformat(note["date"])
    lines.extend(["## " + day.isoformat(), ""])
    for lang in ("fr", "en"):
        value = note[lang].strip()
        if not value or any(c in value for c in ("\n", "<", ">", "http", "@", "[", "]")):
            raise ValueError("Texte simple requis")
        lines.extend([f"**{lang.upper()}** · {value}", ""])
(root / "README.md").write_bytes("\n".join(lines).encode("utf-8"))
