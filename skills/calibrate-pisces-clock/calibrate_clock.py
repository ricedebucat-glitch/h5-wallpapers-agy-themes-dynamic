"""Calibrate Pisces astrolabe clock hands & Carbon C-06 60-second hex sweep dials to exact local system time."""
import datetime
import os
import re
import sys

MONTHS = ["JAN", "FEB", "MAR", "APR", "MAY", "JUN", "JUL", "AUG", "SEP", "OCT", "NOV", "DEC"]


def calibrate_pisces(svg_path: str, now: datetime.datetime):
    if not os.path.exists(svg_path):
        return
    hrs, mins = now.hour, now.minute
    secs = now.second + now.microsecond / 1_000_000.0
    h_deg = (((hrs % 12) + mins / 60.0) / 12.0) * 360.0 - 90.0
    m_deg = ((mins + secs / 60.0) / 60.0) * 360.0 - 90.0
    s_deg = (secs / 60.0) * 360.0 - 90.0

    with open(svg_path, "r", encoding="utf-8") as f:
        svg = f.read()

    svg = re.sub(
        r"@keyframes hourSweep\s*\{[^}]*\}\s*to\s*\{[^}]*\}\s*\}",
        f"@keyframes hourSweep {{ from {{ transform: rotate({h_deg:.2f}deg); }} to {{ transform: rotate({h_deg+360:.2f}deg); }} }}",
        svg,
    )
    svg = re.sub(
        r"@keyframes minSweep\s*\{[^}]*\}\s*to\s*\{[^}]*\}\s*\}",
        f"@keyframes minSweep {{ from {{ transform: rotate({m_deg:.2f}deg); }} to {{ transform: rotate({m_deg+360:.2f}deg); }} }}",
        svg,
    )
    svg = re.sub(
        r"@keyframes secSweep\s*\{[^}]*\}\s*to\s*\{[^}]*\}\s*\}",
        f"@keyframes secSweep {{ from {{ transform: rotate({s_deg:.2f}deg); }} to {{ transform: rotate({s_deg+360:.2f}deg); }} }}",
        svg,
    )
    hh_str, mm_str = f"{hrs:02d}", f"{mins:02d}"
    date_str = f"{MONTHS[now.month - 1]} · {now.day:02d}"
    svg = re.sub(r'(<text x="-24" y="79"[^>]*>)[^<]*(</text>)', rf"\g<1>{hh_str}\g<2>", svg)
    svg = re.sub(r'(<text x="24" y="79"[^>]*>)[^<]*(</text>)', rf"\g<1>{mm_str}\g<2>", svg)
    svg = re.sub(r'(<text x="0" y="102"[^>]*>)[^<]*(</text>)', rf"\g<1>{date_str}\g<2>", svg)

    with open(svg_path, "w", encoding="utf-8") as f:
        f.write(svg)
    print(f"[CALIBRATED PISCES] {os.path.basename(svg_path)} -> {hh_str}:{mm_str}:{int(secs):02d} ({date_str})")


def calibrate_carbon(svg_path: str, now: datetime.datetime):
    if not os.path.exists(svg_path):
        return
    secs = now.second + now.microsecond / 1_000_000.0
    with open(svg_path, "r", encoding="utf-8") as f:
        svg = f.read()

    # Negative animation-delay starts the 60s clockwise sweep at the exact current second!
    svg = re.sub(
        r"(\.secHand\s*\{[^}]*animation:\s*spinCW\s+60s\s+linear)(?:\s+-[0-9.]+s)?(\s+infinite;)",
        rf"\g<1> -{secs:.2f}s\g<2>",
        svg,
    )
    with open(svg_path, "w", encoding="utf-8") as f:
        f.write(svg)
    print(f"[CALIBRATED CARBON] {os.path.basename(svg_path)} -> secHand offset -{secs:.2f}s")


def main():
    assets_dir = sys.argv[1] if len(sys.argv) > 1 else os.path.expanduser(
        os.path.join("~", ".gemini", "config", "plugins", "h5-wallpapers-dynamic", "assets")
    )
    now = datetime.datetime.now()
    calibrate_pisces(os.path.join(assets_dir, "pisces-deepseek_live.svg"), now)
    calibrate_carbon(os.path.join(assets_dir, "carbon-c06-graphite_live.svg"), now)
    calibrate_carbon(os.path.join(assets_dir, "carbon-c06-diamond_live.svg"), now)


if __name__ == "__main__":
    main()
