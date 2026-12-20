"""Calibrate pisces-deepseek_live.svg astrolabe hands & cartouche to exact local system time."""
import datetime
import os
import re
import sys

MONTHS = ["JAN", "FEB", "MAR", "APR", "MAY", "JUN", "JUL", "AUG", "SEP", "OCT", "NOV", "DEC"]


def calibrate_svg(svg_path: str):
    now = datetime.datetime.now()
    hrs = now.hour
    mins = now.minute
    secs = now.second + now.microsecond / 1_000_000.0

    # 0 deg points to 3 o'clock (+X), -90 deg points to 12 o'clock (-Y)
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
    # Update cartouche HH, MM, and date
    hh_str = f"{hrs:02d}"
    mm_str = f"{mins:02d}"
    date_str = f"{MONTHS[now.month - 1]} · {now.day:02d}"

    svg = re.sub(
        r'(<text x="-24" y="79"[^>]*>)[^<]*(</text>)',
        rf"\g<1>{hh_str}\g<2>",
        svg,
    )
    svg = re.sub(
        r'(<text x="24" y="79"[^>]*>)[^<]*(</text>)',
        rf"\g<1>{mm_str}\g<2>",
        svg,
    )
    svg = re.sub(
        r'(<text x="0" y="102"[^>]*>)[^<]*(</text>)',
        rf"\g<1>{date_str}\g<2>",
        svg,
    )

    with open(svg_path, "w", encoding="utf-8") as f:
        f.write(svg)
    print(f"[CALIBRATED] {svg_path} -> {hh_str}:{mm_str}:{int(secs):02d} ({date_str}) | H={h_deg:.1f} M={m_deg:.1f} S={s_deg:.1f}")


if __name__ == "__main__":
    default_svg = os.path.expanduser(
        os.path.join("~", ".gemini", "config", "plugins", "h5-wallpapers-dynamic", "assets", "pisces-deepseek_live.svg")
    )
    target = sys.argv[1] if len(sys.argv) > 1 else default_svg
    calibrate_svg(target)
