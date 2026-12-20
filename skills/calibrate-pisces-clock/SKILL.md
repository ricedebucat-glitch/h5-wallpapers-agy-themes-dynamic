---
name: calibrate-pisces-clock
description: Calibrate the 60fps mechanical clocks in `h5-wallpapers-dynamic` — both `双鱼座 · DeepSeek V4` (hour/minute/second astrolabe hands, cartouche HH:MM, and date) and `Carbon C-06` Graphite/Diamond (60-second hex sweep dial) — to the user's exact local system time. Trigger whenever the user asks to calibrate, sync, or set the Pisces / Carbon / 动态壁纸 clock time.
---

# Calibrate Pisces Astrolabe Clock (`双鱼座 · DeepSeek V4`)

Because Antigravity renders `/theme` SVGs inside a JS-free `<img>` sandbox, the mechanical hands in `pisces-deepseek_live.svg` run on exact real-time CSS periods (`43200s` hour / `3600s` minute / `60s` second) from a fixed initial angle.

When the user asks to calibrate the Pisces clock:
1. Run `calibrate_clock.py` (located right alongside this `SKILL.md`) against the installed plugin SVG (`~/.gemini/config/plugins/h5-wallpapers-dynamic/assets/pisces-deepseek_live.svg`).
2. The script reads the current local system time (`HH:MM:SS` and `MMM · DD`), updates the initial rotation angles of `@keyframes hourSweep`, `minSweep`, `secSweep`, and updates the cartouche `HH` / `MM` and date text in place.
3. Remind the user to toggle themes or click **Apply** on `双鱼座 · DeepSeek V4` in [H5 Wallpapers · 构成主义与星盘动态主题包 (9 Themes)](customization://h5-wallpapers-dynamic) so Antigravity reloads the freshly calibrated SVG immediately.
