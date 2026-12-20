---
name: sync-h5-dynamic-themes
description: Sync and update H5 Wallpapers · 构成主义动态主题包 (8 Themes) directly from GitHub (`ricedebucat-glitch/h5-wallpapers-agy-themes-dynamic`). Trigger when the user asks to update, sync, or list themes from this pack.
---

# Sync H5 Wallpapers · 构成主义动态主题包 (8 Themes)

Pull the latest release from `https://github.com/ricedebucat-glitch/h5-wallpapers-agy-themes-dynamic` and overwrite the local plugin folder (`~/.gemini/config/plugins/h5-wallpapers-dynamic`) in place without deleting the folder (to avoid Windows file locks while Antigravity is running).

1. Download or `git pull` `https://github.com/ricedebucat-glitch/h5-wallpapers-agy-themes-dynamic`.
2. Copy `plugin.json`, `themes/`, `assets/`, and `skills/` into `~/.gemini/config/plugins/h5-wallpapers-dynamic` with overwrite enabled.
3. Remind the user to switch themes or re-click **Apply** in Plugins Manager (`customization://h5-wallpapers-dynamic`) to reload immediately.
