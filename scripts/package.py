"""Make one zip per skill in dist/, ready to add to Claude:  python3 scripts/package.py"""
import zipfile
from pathlib import Path

root = Path(__file__).resolve().parent.parent
dist = root / "dist"
dist.mkdir(exist_ok=True)
for skill in sorted(root.glob("skills/*/SKILL.md")):
    folder = skill.parent
    with zipfile.ZipFile(dist / f"{folder.name}.zip", "w", zipfile.ZIP_DEFLATED) as z:
        for f in folder.rglob("*"):
            z.write(f, f"{folder.name}/{f.relative_to(folder)}")
print(f"{len(list(dist.glob('*.zip')))} skills packaged in dist/")
