"""Dependency-free structural checks for the public skill collection."""
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[1]
EXPECTED = {
    "jfg-redaccion", "jfg-organizacion-documental",
    "jfg-investigacion-cientifica", "jfg-analisis-estadistico",
    "jfg-informes-institucionales", "jfg-docencia-y-libros",
    "jfg-identidad-visual", "jfg-excel", "jfg-actualizar",
}

def check():
    skills = ROOT / "skills"
    folders = {p.name for p in skills.iterdir() if p.is_dir()}
    assert folders == EXPECTED, f"Unexpected skill folders: {folders ^ EXPECTED}"
    readme = (ROOT / "README.md").read_text(encoding="utf-8")
    for name in sorted(EXPECTED):
        folder = skills / name
        assert {p.name for p in folder.iterdir()} == {"SKILL.md"}, name
        text = (folder / "SKILL.md").read_text(encoding="utf-8")
        assert text.startswith("---\n"), name
        _, header, body = text.split("---\n", 2)
        assert re.search(rf"^name: {re.escape(name)}$", header, re.M), name
        assert re.search(r"^description: \S.+$", header, re.M), name
        assert body.strip().startswith("# "), name
        assert f"skills/{name}/SKILL.md" in readme, name
        assert (ROOT / "examples" / "README.md").read_text(encoding="utf-8").count(name) == 1, name
        # Generic leakage heuristics; not a substitute for editorial review.
        assert not re.search(r"(?i)(/home/|/Users/|~/.codex/|skill-[a-f0-9]{24,}|-----BEGIN [A-Z ]*PRIVATE KEY-----)", text), name
        assert not re.search(r"\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}\b", text), name
    version = (ROOT / "VERSION").read_text().strip()
    assert re.fullmatch(r"\d+\.\d+\.\d+", version)
    assert f"## {version}" in (ROOT / "CHANGELOG.md").read_text()
    assert (ROOT / "LICENSE").read_text().startswith("MIT License\n")
    print(f"PASS: {len(EXPECTED)} skills, version {version}, metadata, links and privacy heuristics.")

if __name__ == "__main__":
    check()
