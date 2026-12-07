"""Draw each screen's layout to docs/screens/<Screen>.png using a local Chrome or Edge.

These are previews built from the .scm layout files, not phone screenshots:
fonts, spacing and the status bar are approximate.

Usage: python tools/render_screens.py
"""
import html
import shutil
import subprocess
import tempfile
from pathlib import Path

from build import ROOT, SCREENS, load_form

OUT = ROOT / "docs/screens"
W, H = 360, 640  # App Inventor "Fixed" sizing targets a 320-360dp wide phone
# shortcut: scrollable screens are cut at H; render taller if their content grows past it
BROWSERS = [
    "chrome", "msedge",
    r"C:\Program Files\Google\Chrome\Application\chrome.exe",
    r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe",
]


def color(v, default):
    """&HAARRGGBB -> CSS rgba()."""
    if not v:
        return default
    a, r, g, b = (int(v[i:i + 2], 16) for i in (2, 4, 6, 8))
    return f"rgba({r},{g},{b},{a / 255:.2f})"


def size(v, axis):
    """App Inventor length: -1 auto, -2 fill parent, -10NN percent, else px."""
    if v is None or v == "-1":
        return "auto"
    n = int(v)
    if n == -2:
        return "100%"
    if n <= -1000:
        return f"{(-n - 1000) * (W if axis == 'w' else H) / 100:.0f}px"
    return f"{n}px"


def widget(c):
    t = c["$Type"]
    style = [f"width:{size(c.get('Width'), 'w')}", f"height:{size(c.get('Height'), 'h')}"]
    if t == "Image":
        style.append("object-fit:contain")
        return f'<img src="{(ROOT / "assets" / c["Picture"]).as_uri()}" style="{";".join(style)}">'
    style += [
        f"color:{color(c.get('TextColor'), '#000')}",
        f"font-size:{c.get('FontSize', '14')}px",
        f"font-weight:{'bold' if c.get('FontBold') == 'True' else 'normal'}",
        f"text-align:{['left', 'center', 'right'][int(c.get('TextAlignment', '1' if t in ('Button', 'ListPicker') else '0'))]}",
    ]
    text = html.escape(c.get("Text", ""))
    if t == "Label":
        return f'<div class="label" style="{";".join(style)}">{text or "&nbsp;"}</div>'
    style.append(f"background:{color(c.get('BackgroundColor'), '#ddd')}")
    if c.get("Shape") == "1":
        style.append("border-radius:10px")
    if t in ("TextBox", "PasswordTextBox"):
        kind = "password" if t == "PasswordTextBox" else "text"
        return f'<input type="{kind}" placeholder="{html.escape(c.get("Hint", ""))}" style="{";".join(style)}">'
    if t in ("Button", "ListPicker"):
        style.append(f"opacity:{'0.5' if c.get('Enabled') == 'False' else '1'}")
        return f'<button style="{";".join(style)}">{text}</button>'
    return ""  # non-visible components (ActivityStarter) take no space


def page(form):
    align = {"1": "flex-start", "2": "flex-end", "3": "center"}[form.get("AlignHorizontal", "1")]
    body = "\n".join(widget(c) for c in form.get("$Components", []))
    return f"""<!doctype html><meta charset="utf-8"><style>
body{{margin:0;width:{W}px;height:{H}px;overflow:hidden;font-family:Roboto,Arial,sans-serif;
background:{color(form.get('BackgroundColor'), '#fff')}}}
.bar{{background:#3F51B5;color:#fff;font-size:20px;padding:16px;font-family:Roboto,Arial,sans-serif}}
.status{{background:#303F9F;height:24px}}
.content{{display:flex;flex-direction:column;align-items:{align};padding:0}}
button,input{{border:0;padding:10px 12px;margin:2px 0;font-family:inherit;box-sizing:border-box}}
input::placeholder{{color:rgba(255,255,255,.7)}}
.label{{padding:2px 6px;box-sizing:border-box}}
</style><div class="status"></div><div class="bar">{html.escape(form.get('Title', form['$Name']))}</div>
<div class="content">{body}</div>"""


def main():
    browser = next((b for b in (shutil.which(x) or x for x in BROWSERS) if Path(b).exists()), None)
    if not browser:
        raise SystemExit("Needs Chrome or Edge installed.")
    OUT.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory() as tmp:
        for scm in sorted(SCREENS.glob("*.scm")):
            src = Path(tmp) / f"{scm.stem}.html"
            src.write_text(page(load_form(scm)), encoding="utf-8")
            png = OUT / f"{scm.stem}.png"
            subprocess.run([browser, "--headless", "--hide-scrollbars", f"--user-data-dir={tmp}",
                            f"--window-size={W},{H}",
                            f"--screenshot={png}", src.as_uri()],
                           check=True, capture_output=True, timeout=60)
            print(png.relative_to(ROOT))


if __name__ == "__main__":
    main()
