"""Check the App Inventor project is complete, then pack it into dist/UTPNS.aia.

Usage: python tools/build.py
"""
import json
import re
import sys
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SCREENS = ROOT / "src/appinventor/ai_afnanbs7/UTPNS"
PARTS = ["youngandroidproject", "src", "assets"]


def load_form(scm):
    """The screen's component tree from a .scm file."""
    text = scm.read_text(encoding="utf-8")
    return json.loads(re.search(r"\$JSON\s*(\{.*\})\s*\|#", text, re.S).group(1))["Properties"]


def check():
    errors = []
    props = dict(
        line.split("=", 1)
        for line in (ROOT / "youngandroidproject/project.properties").read_text().splitlines()
        if "=" in line and not line.startswith("#")
    )
    screens = {p.stem for p in SCREENS.glob("*.scm")}
    if props["main"].rsplit(".", 1)[1] not in screens:
        errors.append(f"main screen {props['main']} missing")

    assets = {p.name for p in (ROOT / "assets").iterdir()}
    used = {props["icon"]}
    for scm in SCREENS.glob("*.scm"):
        stack = [load_form(scm)]
        while stack:
            c = stack.pop()
            used |= {c[k] for k in ("Picture", "Icon", "BackgroundImage", "Image") if k in c}
            stack += c.get("$Components", [])
        bky = scm.with_suffix(".bky")
        if not bky.exists():
            errors.append(f"{bky.name} missing")
            continue
        for target in re.findall(r'<field name="SCREEN">([^<]+)</field>', bky.read_text(encoding="utf-8")):
            if target not in screens:
                errors.append(f"{bky.name} opens unknown screen {target}")
    errors += [f"asset {a} missing" for a in sorted(used - assets)]
    return errors


def pack():
    out = ROOT / "dist/UTPNS.aia"
    out.parent.mkdir(exist_ok=True)
    with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED) as z:
        for part in PARTS:
            for f in sorted((ROOT / part).rglob("*")):
                if f.is_file() and f.name not in ("Thumbs.db", "desktop.ini"):
                    z.write(f, f.relative_to(ROOT).as_posix())  # App Inventor needs forward slashes
    return out


if __name__ == "__main__":
    errs = check()
    if errs:
        sys.exit("\n".join(errs))
    print(f"OK, built {pack().relative_to(ROOT)}")
