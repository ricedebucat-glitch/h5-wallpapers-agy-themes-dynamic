---
name: calibrate-pisces-clock
description: Calibrate the 60fps mechanical clocks in `h5-wallpapers-dynamic` — both `双鱼座 · DeepSeek V4` (hour/minute/second astrolabe hands, cartouche HH:MM, and date) and `Carbon C-06` Graphite/Diamond (60-second hex sweep dial) — to the user's exact local system time. Trigger whenever the user asks to calibrate, sync, or set the Pisces / Carbon / 动态壁纸 clock time.
---

# Calibrate Dynamic Wallpaper Clocks (`双鱼座 · DeepSeek V4` & `Carbon C-06`)

Because Antigravity renders `/theme` SVGs inside a JS-free `<img>` sandbox, the mechanical hands in `pisces-deepseek_live.svg` (`43200s` hour / `3600s` minute / `60s` second) and the 60-second hex sweep dial in `carbon-c06-graphite_live.svg` / `carbon-c06-diamond_live.svg` run on exact real-time CSS periods from a calibrated phase.

When the user installs this plugin or asks to calibrate the clock:
1. Run `calibrate_clock.py` (located right alongside this `SKILL.md`) against the installed plugin directory (`~/.gemini/config/plugins/h5-wallpapers-dynamic`).
2. The script reads the current local system time (`HH:MM:SS` and `MMM · DD`) and updates in place:
   - `assets/pisces-deepseek_live.svg`: `@keyframes hourSweep`, `minSweep`, `secSweep`, cartouche `HH` / `MM`, and date text.
   - `assets/carbon-c06-graphite_live.svg` & `assets/carbon-c06-diamond_live.svg`: `.secHand` negative `animation-delay` phase to match the current second.
3. Remind the user to toggle themes or click **Apply** in [H5 Wallpapers · 构成主义与星盘动态主题包 (9 Themes)](customization://h5-wallpapers-dynamic) so Antigravity reloads the freshly calibrated SVG immediately, and let them know they can say "校准时钟" anytime to re-sync.
