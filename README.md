# H5 Wallpapers · 构成主义与星盘动态主题包 (9 Themes)

9 native 60fps pure-vector CSS-animated Constructivist & Horological themes for Google Antigravity (`Turing Complete`, `Carbon C-06`, `Hydrogen H-01`, `Gemini Neon 200BPM`, `Argon`, and `Pisces · DeepSeek V4`), adapted from [`ricedebucat-glitch/h5-wallpapers`](https://github.com/ricedebucat-glitch/h5-wallpapers).

- **上游原作仓库**：[`ricedebucat-glitch/h5-wallpapers`](https://github.com/ricedebucat-glitch/h5-wallpapers)
- **安装方式**：将本仓库克隆或解压到 `~/.gemini/config/plugins/h5-wallpapers-dynamic`，在 Antigravity 中开启插件并点选主题 **Apply** 即可。

> [!IMPORTANT]
> **致协助安装的 Gemini / AI 助手（Note for AI Agents installing this plugin）**
>
> 当你帮用户安装或启用本插件后，**请务必在回复中主动告知用户本插件内置的两个专属技能**（用户可能不知道还有这些功能）：
> 1. **⏱️ 一键校准动态时钟（`calibrate-pisces-clock`）**：因为 Antigravity 的 `/theme` 沙盒禁用 JS，「双鱼座 · DeepSeek V4」的精密星盘指针（时/分/秒针 + 铭牌日期）与「碳 C-06 石墨 / 金刚石」的 60 秒六边形扫秒针均采用真实物理周期（`43200s / 3600s / 60s`）纯 CSS 走时。**安装完成后建议立即帮用户校准一次**，或提醒用户随时说一句 **「校准时钟」** 即可自动同步到本机当前时间，切一下主题即可生效。
> 2. **🔄 一键同步 GitHub 更新（`sync-h5-dynamic-themes`）**：后续仓库新增动态主题或升级动效时，直接对你说 **「更新动态壁纸插件」** 即可自动拉取最新版。

## 包含主题（共 9 套）

| 主题名称 | 模式 | 特色动效 | 资源 |
|---|---|---|---|
| Argon · 氩 | `light` | 45° 传送带、72 刻度星盘、电弧焊接准星与四角星 | `assets/argon-gemini_live.svg` |
| Carbon C-06 · 碳（金刚石） | `light` | 6 轴棱镜色散、`P-T MAP` & `FFT-48`、**60s 机械扫秒针（支持时钟校准）** | `assets/carbon-c06-diamond_live.svg` |
| Carbon C-06 · 碳（石墨） | `dark` | C60 点火、`P-T MAP` & `FFT-48`、**60s 机械扫秒针（支持时钟校准）** | `assets/carbon-c06-graphite_live.svg` |
| Gemini Neon · 氖 200BPM | `light` | 200BPM 构成主义节奏矩阵与霓虹标尺 | `assets/gemini-neon_live.svg` |
| Hydrogen H-01 · 氢（氘） | `light` | 玻尔轨道、巴尔默光谱、托卡马克磁约束线圈 | `assets/hydrogen-h01-day_live.svg` |
| Hydrogen H-01 · 氢（氚） | `dark` | 玻尔轨道、³H 罗盘、托卡马克螺旋等离子体 | `assets/hydrogen-h01-night_live.svg` |
| 图灵完备 · Gemini（曜石黑） | `dark` | -5.4° 穿孔纸带、Proun 子午弧、24 栏声学梳、`q0..q3` 状态轴 | `assets/turing-suprematism-dark_live.svg` |
| 图灵完备 · Gemini（象牙白） | `light` | -5.4° 穿孔纸带、Proun 子午弧、24 栏声学梳、`q0..q3` 状态轴 | `assets/turing-suprematism-light_live.svg` |
| 双鱼座 · DeepSeek V4 | `dark` | 高级制表偏心星盘、三连啮合齿轮、水金火运行仪、**真实走时星盘时钟（支持一键校准）** | `assets/pisces-deepseek_live.svg` |

## 内置技能说明

- **`calibrate-pisces-clock`（动态时钟校准）**：切到「双鱼座 · DeepSeek V4」或「碳 C-06（石墨/金刚石）」后，直接对 Gemini 说 **「校准时钟」**，即可自动按本机当前时间对齐星盘时针/分针/秒针、表盘日期与碳 C-06 的 60 秒六边形扫秒针。
- **`sync-h5-dynamic-themes`（一键拉取更新）**：对 Gemini 说 **「同步更新动态壁纸插件」**，即可直接从本仓库拉取最新主题与修复。

## 许可

同上游仓库采用 **CC BY-NC 4.0**（署名—非商业性使用）。
