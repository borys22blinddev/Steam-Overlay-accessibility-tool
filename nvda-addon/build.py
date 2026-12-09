"""Packs the addon folder into steamOverlayToggle-<version>.nvda-addon next to this script."""
import pathlib
import re
import zipfile

root = pathlib.Path(__file__).parent
src = root / "addon"
version = re.search(r"^version = (\S+)", (src / "manifest.ini").read_text(encoding="utf-8"), re.M).group(1)
out = root / f"steamOverlayToggle-{version}.nvda-addon"
with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED) as z:
	for f in sorted(src.rglob("*")):
		if f.is_file() and "__pycache__" not in f.parts:
			z.write(f, f.relative_to(src).as_posix())
print(out)
