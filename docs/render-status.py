"""Run `failover.ps1 status` (read-only) and render its output as docs/status.png.

Usage: python docs/render-status.py
Adapter names, speeds and metrics are not personal; the script prints no SSIDs, MACs or IPs.
"""
import subprocess, pathlib
from PIL import Image, ImageDraw, ImageFont

root = pathlib.Path(__file__).resolve().parent.parent
out = subprocess.run(
    ["powershell", "-NoProfile", "-File", str(root / "failover.ps1"), "status"],
    capture_output=True, text=True, check=True).stdout.rstrip().splitlines()
lines = [l.rstrip() for l in out]

font = ImageFont.truetype(r"C:\Windows\Fonts\CascadiaMono.ttf", 18)
lh, pad, bar = 26, 22, 36
w = max(font.getlength(l) for l in lines) + pad * 2
w = max(w, 640)
h = bar + pad + lh * len(lines) + pad
img = Image.new("RGB", (int(w), h), "#0c0c0c")
d = ImageDraw.Draw(img)
d.rectangle([0, 0, w, bar], fill="#1f1f1f")
d.text((14, 8), "PowerShell - failover.ps1 status", font=ImageFont.truetype(r"C:\Windows\Fonts\segoeui.ttf", 15), fill="#cccccc")
y = bar + pad
for l in lines:
    color = "#cccccc"
    if l.startswith("Policy"): color = "#13a10e"
    elif l.startswith("Internet"): color = "#3b78ff"
    elif l.startswith("wifi-ethernet"): color = "#f9f1a5"
    d.text((pad, y), l, font=font, fill=color)
    y += lh
img.save(root / "docs" / "status.png", optimize=True)
