import json
import re
from pathlib import Path


def plain(value):
    text = value.strip()
    if not text or any(c in text for c in ("\n", "\r", "<", ">", "http", "@", "[", "]")):
        raise ValueError("Texte simple requis")
    if re.search(r"\b(?:day\s*\d+|\d{4}-\d{2}-\d{2})\b", text, re.I):
        raise ValueError("Décrire uniquement les étapes du projet")
    return text


root = Path(__file__).resolve().parent
notes = json.loads((root / "notes.json").read_text(encoding="utf-8-sig"))
lines = ["# AED · Journal de développement / Development log", ""]
# Ajouter chaque nouvelle étape à la fin de notes.json.
for note in reversed(notes):
    if set(note) != {"title", "fr", "en"}:
        raise ValueError("Champs attendus : title, fr, en")
    lines.extend(["## " + plain(note["title"]), ""])
    for lang in ("fr", "en"):
        lines.extend([f"**{lang.upper()}** · {plain(note[lang])}", ""])
(root / "README.md").write_bytes("\n".join(lines).encode("utf-8"))
