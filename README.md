# 弹一下 · 院长精选 skills

**让每个汉字自己起跳，落地时压扁，再弹两下。** 输入一行中文，可以先在浏览器里试字，也可以交给 AI 直接导出视频。

![三个汉字依次起跳，先压低再拉长，回弹幅度逐渐变小](docs/bounce/preview.gif)

这是 **AI 疯人院** 基于 [Leonxlnx / Cinetic Studio 3.1.0](https://github.com/Leonxlnx/cinetic/tree/v3.1.0) 维护的中文扩展。新增的 [cinetic-bounce](skills/cinetic-bounce/SKILL.md) 可以单独安装。原版 Studio 和 Remotion 工具保留在此仓库中。

## 先试一下

[下载离线预览页](https://github.com/bzang010/cinetic/releases/download/bounce-v1.0.1/preview.html) · [下载 Skill ZIP](https://github.com/bzang010/cinetic/releases/download/bounce-v1.0.1/cinetic-bounce.zip) · [下载 .skill](https://github.com/bzang010/cinetic/releases/download/bounce-v1.0.1/cinetic-bounce.skill)

双击下载的 HTML，换成你的文案。拖动时间轴看触地瞬间，调好弹力和逐字延迟，保存参数交给 AI。预览页无需联网，使用浏览器字体。视频导出会对字形轮廓做更细的变形。

## 安装

```sh
npx skills add bzang010/cinetic --skill cinetic-bounce
```

也可以解压 ZIP，把包含 `SKILL.md` 的 `cinetic-bounce` 文件夹放进 AI 助手的 skills 目录。安装后直接说

> 用 $cinetic-bounce 把「周五啦」做成奶油白底的弹字片头。「五」用紫色，字与字之间错开 8 帧，输出 3:4 视频。

## 自己渲染

在仓库根目录使用 Python 3.10+ 的独立环境和带 libx264 的 FFmpeg。需要本机有可用的中文字体，可通过 `--font` 指定。字体和音视频素材均不随 Skill 分发。

```sh
python -m pip install numpy skia-python fonttools
python skills/cinetic-bounce/scripts/render.py "弹一下" --highlight 1 --out bounce.mp4
python skills/cinetic-bounce/scripts/render.py --config cinetic-bounce.json --size story --out story.mp4
```

| 想要的效果 | 参数 |
| --- | --- |
| 先蹲下，再跳起来 | `--motion jump` |
| 从上方落下并反弹 | `--motion drop` |
| 柔和 / 夸张 | `--power 0.6` / `--power 1.15` |
| 同时起跳 / 逐字间隔 0.15 秒 | `--lag 0` / `--lag 9` |
| 横屏 / 3:4 / 9:16 | `--size wide` / `--size post` / `--size story` |

生成静音 MP4，可导入剪辑软件。更多配色和时间参数见 [Skill 说明](skills/cinetic-bounce/SKILL.md)。

上游 Cinetic Studio © 2026 Leonxlnx，保留 [MIT 许可](LICENSE)。从 1.0.1 开始，弹一下采用独立的横排实现，仅需 Skia、NumPy 和可选的 fonttools，专门用于中文、数字和常用拉丁文字。[扩展许可](skills/cinetic-bounce/LICENSE.txt) 为 MIT。下方是原作者的英文介绍，宣传片及所用素材有各自的使用条款。

---

## 上游项目 · Cinetic Studio

<h1 align="center">
  <a href="https://raw.githubusercontent.com/Leonxlnx/cinetic/media/cinetic-v3.1-launch.mp4">
    <img src="https://raw.githubusercontent.com/Leonxlnx/cinetic/media/cinetic-v3.1-launch.gif" alt="Cinetic 3.1. A butterfly flies out of the word video and the letters follow the cursor." width="752">
  </a>
</h1>

<p align="center">
  <a href="https://raw.githubusercontent.com/Leonxlnx/cinetic/media/cinetic-v3.1-launch.mp4"><b>Watch with sound</b></a> · 40 seconds · 1080p60 ·
  <a href="https://github.com/Leonxlnx/cinetic/blob/media/cinetic-v3.1-launch.en.vtt">Captions</a> ·
  <a href="https://github.com/Leonxlnx/cinetic/blob/media/cinetic-v3.1-launch.credits.md">Credits</a> ·
  <a href="https://github.com/Leonxlnx/cinetic/releases/download/v3.1.0/Cinetic-3.1-Source.zip">Film source</a>
</p>

<p align="center">
  <a href="https://github.com/sponsors/Leonxlnx"><img src=".github/sponsor.svg" alt="Sponsor Leon Lin on GitHub"></a>
</p>

**Cinetic Studio** is a motion design skill for coding agents. Give your agent a brief for a launch, a feature demo, a product update or an explainer. Cinetic Studio helps it write the script, animate the artwork, cut to music and check the export. You get the film **and the code to change it**.

**New in 3.1** · Put a moving shot inside a word, bend type along a path and [time each word to your voice](skills/cinetic-studio/assets/phrasing.html). The [motion design guide](skills/cinetic-studio/references/motion-design.md) shows how to build a scene around a single line.

<p align="center">
  <a href="#install-studio">Install Studio</a> ·
  <a href="examples/jump">Try the edit</a> ·
  <a href="examples/launch">Study the cut</a> ·
  <a href="docs/studio.md">Field guide</a>
</p>

## Install Studio

For the version in this checkout, copy [`skills/cinetic-studio`](skills/cinetic-studio) into your agent’s skills directory. Keep the folder name and contents intact.

For the version on the default branch, run this in your terminal.

```sh
npx skills add Leonxlnx/cinetic --skill cinetic-studio
```

The [published downloads](https://github.com/Leonxlnx/cinetic/releases/latest) include a ZIP and a `.skill` file. Pick one installation method.

### Codex and Claude Code plugins

Both plugins include Studio and the [Cinetic 2 Remotion kit](docs/setup.md). For new films, ask your agent to use Cinetic Studio. Existing projects can continue using `cinetic`.

**Codex CLI** · Run these commands in your terminal.

```sh
codex plugin marketplace add Leonxlnx/cinetic
codex plugin add cinetic@cinetic
```

**Claude Code** · Run these commands one at a time inside Claude Code.

```text
/plugin marketplace add Leonxlnx/cinetic
/plugin install cinetic@cinetic
```

### Rendering locally

**Tools** · The direction guides work with your renderer. The bundled local tools use Python 3.10+ and FFmpeg with libx264 and ffprobe. For the drawing, audio and review tools, run this in the film project’s Python environment.

```sh
python -m pip install numpy scipy skia-python uharfbuzz opencv-python-headless
```

For [frame-by-frame Canvas export](skills/cinetic-studio/references/tools.md#export-a-canvas-by-frame), add Python Playwright and a local Chromium browser. Playing the interactive studies only needs a browser.

[Setup details and first commands](docs/studio.md#start-small) · [Read the skill](skills/cinetic-studio/SKILL.md) · [Using your own renderer](skills/cinetic-studio/references/tools.md) · [What’s new](CHANGELOG.md)

## Inside the 3.1 update

**Try the timing editor.** Open <code>assets/phrasing.html</code> from your installed Studio folder. Load a recording, drag each word over the waveform and play it back. Copy the Python animation or save the shot as an HTML file.

**Remix the film.** [Download the project](https://github.com/Leonxlnx/cinetic/releases/download/v3.1.0/Cinetic-3.1-Source.zip) to explore the ten chapters, the animated letter masks and the separate narration, music and effects tracks. Start with the README in the archive.

## Inside the original v3 launch film

[Watch the one-minute launch](https://raw.githubusercontent.com/Leonxlnx/cinetic/media/cinetic-v3-launch.mp4) · [Preview](https://raw.githubusercontent.com/Leonxlnx/cinetic/media/cinetic-v3-launch.gif) · [English captions](https://github.com/Leonxlnx/cinetic/blob/media/cinetic-v3-launch.en.vtt) · [Credits](https://github.com/Leonxlnx/cinetic/blob/media/cinetic-v3-launch.credits.md)

**Change one word at 00:46.** In [the Jump example](examples/jump), change `ink = "Cobalt"` to `ink = "Coral"`. Render a single frame to check the palette, then watch the word jump and scatter ink across the page.

**See how the cut works.** [Follow the edit map](examples/launch) to rehearse the copy, inspect a handoff frame by frame or listen for the moment the drawing hits the paper. For a seamless animation, try [the four-second loop](examples/loop).

## Try a brief

> Use $cinetic-studio to make a 20-second feature film for our translator. Show how the same invitation changes when you write to a friend instead of a new client. Deliver the movie with music, sound effects, credits and editable source.

A good cut can leave “Zeit?” still while “Haben Sie” becomes “Hast du”. The viewer sees formal German become familiar in one glance. The product only needs to open long enough to show how to change the tone.

> Use $cinetic-studio to explain why we don’t see a solar eclipse every month. Show me what the Moon’s shadow does. Make the answer clear without sound.

> Use $cinetic-studio to make a launch film for our page editor. Use the river in our brochure to show how the new text wrap works.

Studio can start without a reference. If you have one, tell the agent which moment to study. It can compare the timing and movement in local files while building original artwork. The default landscape format is 1920 × 1080 at 60 fps. Specify another size or running time in the brief.

## Inside v3

| Creative decision | What Studio gives the agent |
| --- | --- |
| How can the words change the picture? | [Graphic storytelling](skills/cinetic-studio/references/motion-design.md) with an [eight-second study](skills/cinetic-studio/scripts/graphic_study.py) you can edit locally |
| What should move first? | [Launch direction](skills/cinetic-studio/references/launch.md) and a [timed script rehearsal](skills/cinetic-studio/references/tools.md#play-the-words-before-there-is-a-movie) |
| What stays in place through a cut? | [Lettering and motion](skills/cinetic-studio/references/type-and-vfx.md) with measured baselines, outlines and spacing |
| How can one shot become another? | [Eight compositing effects](skills/cinetic-studio/references/effects.md) with runnable examples, masks and timing |
| Which score works with the picture? | [A local listening room](skills/cinetic-studio/references/tools.md#listen-against-one-picture) for matching levels, switching tracks and checking effects alone |
| Where does the edit slow down? | [Pace review](skills/cinetic-studio/references/effects.md#review-the-weak-seconds), [side-by-side playback](skills/cinetic-studio/references/tools.md#compare-two-moments) and [export checks](skills/cinetic-studio/references/tools.md#review-a-delivered-file) |

### See the effects in motion

**Four studies you can play immediately.** Open [studies.html](skills/cinetic-studio/assets/studies.html) locally in your browser. Watch a picture fit into a sentence, a digit change with the sky and a missing word turn into an Undo arrow. In **Stagger**, change one timing control and see a word turn into a wave. [Step through the cuts](docs/studio.md#open-a-study) or hide the type and see what the drawings tell you on their own.

**How do you search for a sound?** Open [Phrasing](skills/cinetic-studio/assets/phrasing.html) to try your own words, font and recording. Drag a word to its cue. Compare two timings on the same beat. Save a playable HTML shot or take the Python animation into your film.

**Which blue looks lighter?** Watch a word split into two identical samples. The colors behind them switch places. Render the [study](docs/studio.md#animate-a-question) from a checkout with the local tools above. Substitute your path to a sans font. Outputs go to `out/` in the current directory.

```sh
python skills/cinetic-studio/scripts/graphic_study.py --font "fonts/Medium.ttf" --sheet out/Blue.png --movie out/Blue.mp4
```

**What did we decide?** In [Threadway](docs/studio.md#follow-a-decision), one line of conversation becomes a decision, a link to the original message and a follow-up assigned to Sam. Try the 14-second launch with your own font.

```sh
python skills/cinetic-studio/scripts/launch_study.py --font "fonts/Medium.ttf" --sheet out/Threadway.png --movie out/Threadway.mp4
```

**Choose a transition.** Open `out/moves.html` after the first command. Press 9 for a halftone crossing. Step through its center with the arrow keys to see where the ink stays sharp.

```sh
python skills/cinetic-studio/scripts/fx_preview.py --html out/moves.html
python skills/cinetic-studio/scripts/fx_preview.py --sheet out/FX.png --movie out/FX.mp4
python skills/cinetic-studio/scripts/tempo.py out/FX.mp4 --out out/pace.json --tail 1
```

Try `tempo.py` on a rough cut next. Play the quietest passage against the busiest one. Decide whether the viewer needs that pause before trimming it. [Explore the field guide](docs/studio.md) for worked examples.

## Contributing

Run `python evals/studio.py` to test an isolated copy of Studio, including the compositor, lettering, audio comparisons, encoding and export review. Add `--pack cinetic-studio.zip` to save the tested folder at a new path. CI also checks the existing Remotion kit. [Field tests](docs/studio-previews.md#studio-31-field-tests) cover four rough cuts and a way to try a fresh brief. [Release checks](docs/release/README.md) explain how to build and verify the downloads locally.

## License

[MIT](LICENSE) © 2026 Leonxlnx. The Studio sound catalog links to recordings under their own terms. Check the license for each recording and include any required credits with your film. The launch film and its third-party assets are separate from the skill package.
