---
name: cinetic-bounce
description: 为中文短标题、口播重点词和短视频片头制作逐字弹跳动效。用户提出字要更软、落地回弹、果冻字、弹跳字幕、汉字错拍入场，或提供「弹一下」预览参数时使用。支持离线试字和导出横竖屏 MP4。
license: MIT
---

# 弹一下 · 院长精选 skills

用一行短文字做一个独立动效镜头。沿用用户的中文或中英混排短句、画幅与配色。未指定时，选 2～8 个字，横屏 60 fps，紫底奶白字，重点字亮黄。需要保留长文时按语义分镜，告知用户拆分方式。输出不加水印。

## 直接试字

只想调效果时，提供 [离线预览页](assets/preview.html) 的副本。用户可改字、调弹力、切换起跳和落下、拖动时间轴、保存 JSON。预览采用浏览器字体和简化形变，最终视频按本地字体轮廓渲染。参数文件只包含文字和动效设置。

## 导出视频

下列相对路径从本 Skill 目录计算。输出放在用户项目目录，使用未占用的文件名。Python 3.10+ 需 numpy、skia-python，TTC 字体还需 fonttools。检查 FFmpeg 能否使用 libx264。缺依赖时优先使用独立项目环境。字体自动查找失败时，用 --font 传入有权使用的本地中文字体，TTC 可用 --index 从 0 选字面。缺字时换字体，别用空框交片。

```sh
python scripts/render.py "周五啦" --motion jump --highlight 2 --size post --out /path/to/project/title.mp4
python scripts/render.py --config /path/to/project/cinetic-bounce.json --size story --out /path/to/project/story.mp4
```

- 轻快标题用 `--motion jump`。文字先蹲再跳，起跳后第 30 个时间单位触地，接着弹两次，逐次降低。第一字在 0.8 秒触地。字幕入场用 `--motion drop`，第一字在 0.3 秒触地。要卡口播重音，就把目标字触地时刻对准重音。
- `--lag 8` 让相邻可见字错开 8/60 秒，范围 0～12。第 k 个字比首字晚 (k−1) × lag / 60 秒。这个时间差在 `--fps 30` 和 `--fps 60` 下相同。空格只占宽度。重点字用 `--highlight 2` 这样的可见字序号，0 表示无强调。
- `--power 1` 为标准弹力。克制用 0.5～0.7，夸张用 1.1～1.2。加大弹力会同时改变腾空高度、落地压缩和笔画弯曲。字挤到一起时，减小弹力或增大延迟。
- 画幅 `--size wide` 为 1920×1080，`post` 为 1080×1440，`story` 为 1080×1920。配色 `--palette violet`、`cream`、`night`。使用 --config 时文字、配色、动作、弹力、延迟、重点字由 JSON 决定，画幅和帧率仍可另选。
- 在已有 Skia 动画里，导入 [softmotion.py](scripts/softmotion.py) 的 `flex(path, t, em, jump=True, power=1, side=1)`。每次从未变形的字形路径开始。t 按每秒 60 个单位计算，起跳模式以离地为零，落下模式以首次触地为零。em 用当前字号。各字的 side 交替取 ±1。

交付前检查起跳、第一次落地压扁、二次腾空和末帧的实际画面。确认文字可读、没有裁切、最终停稳，视频能解码。返回静音 H.264 MP4 和参数或复现命令。不要把缺少音轨说成配音成片。

AI 疯人院制作，项目源自 Leonxlnx 的 Cinetic Studio 3.1.0 开源分支。此独立扩展使用自编的横排、形变、渲染与预览代码，适合中文、数字及普通拉丁字母，复杂连字、双向文字与彩色表情请使用支持相应文字的排版工具。[MIT 许可](LICENSE.txt)。
