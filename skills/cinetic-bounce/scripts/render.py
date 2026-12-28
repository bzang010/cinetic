"""Render one short Chinese line as a silent H.264 title. Python 3.10+."""
import argparse
import json
from contextlib import contextmanager
import os
from pathlib import Path
import shutil
import subprocess
from tempfile import TemporaryDirectory

import numpy as np
import skia as sk

from softmotion import flex

SIZES = {"wide": (1920, 1080), "post": (1080, 1440), "story": (1080, 1920)}
PALETTES = {"violet": (0xFF3621CD, 0xFFFFFAE9, 0xFFFFD274),
            "cream": (0xFFFFF6E5, 0xFF20183C, 0xFF6634E7),
            "night": (0xFF101521, 0xFFF0F2FF, 0xFF8DE8C7)}


@contextmanager
def resolve_font(file, index, work):
    candidates = [
        "/System/Library/Fonts/Supplemental/Yuanti.ttc",
        "/System/Library/Fonts/PingFang.ttc",
        str(Path(os.environ.get("WINDIR", "C:/Windows")) / "Fonts" / "msyhbd.ttc"),
        "/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc",
        "/usr/share/fonts/truetype/wqy/wqy-zenhei.ttc",
    ]
    if file is None:
        for family in ("Yuanti.ttc", "PingFang.ttc"):
            candidates.extend(Path("/System/Library/AssetsV2").glob(
                f"com_apple_MobileAsset_Font*/*.asset/AssetData/{family}"))
        file = next((Path(p) for p in candidates if Path(p).is_file()), None)
    if file is None or not file.is_file():
        raise ValueError("找不到中文字库。请用 --font 指定可用的 TTF、OTF 或 TTC。")
    if file.suffix.lower() not in {".ttc", ".otc"}:
        yield file
        return
    from fontTools.ttLib import TTCollection
    collection = TTCollection(str(file), lazy=True)
    try:
        if index is None:
            def score(face):
                name = face["name"].getDebugName(6) or ""
                return 4 * ("SC" in name) + 2 * ("Bold" in name) + ("Semibold" in name)
            index = max(range(len(collection.fonts)), key=lambda i: score(collection.fonts[i]))
        if not 0 <= index < len(collection.fonts):
            raise ValueError("字体序号超过字库范围")
        with TemporaryDirectory(dir=work) as tmp:
            path = Path(tmp) / "face.ttf"
            collection.fonts[index].save(path)
            yield path
    finally:
        collection.close()


def layout(title, font_file, w, h):
    """Place horizontal Han / Latin titles, with explicit optical gaps around each ink shape."""
    if any(ch in title for ch in "\n\r\t"):
        raise ValueError("请使用单行短标题。")
    face = sk.Typeface.MakeFromFile(str(font_file))
    if face is None:
        raise ValueError("无法读入本地字体。")
    font = sk.Font(face, 1000)
    font.setLinearMetrics(True)
    font.setHinting(sk.FontHinting.kNone)
    ids = font.textToGlyphs(title)
    if not all(ids):
        raise ValueError("字体缺字，请更换支持这行文字的轮廓字体。")
    pen, shapes = 0., []
    for width, outline in zip(font.getWidths(ids), font.getPaths(ids)):
        if outline is not None and not outline.isEmpty():
            outline.offset(pen, 0)
            shapes.append(outline)
        pen += width + 122
    if not shapes:
        raise ValueError("文字没有可绘制轮廓。")
    bounds = [p.computeTightBounds() for p in shapes]
    left, right = min(b.left() for b in bounds), max(b.right() for b in bounds)
    top, bottom = min(b.top() for b in bounds), max(b.bottom() for b in bounds)
    scale = min(.41*h/1000, .825*w/max(1.,right-left), .32*w/1000)
    matrix = sk.Matrix.MakeAll(scale, 0, (w-scale*(left+right))/2,
                               0, scale, h*.565-scale*(top+bottom)/2, 0, 0, 1)
    for path in shapes:
        path.transform(matrix)
    return scale*1000, shapes


def apply_config(a):
    if a.config is None:
        if a.text is None:
            raise ValueError("请输入文字或指定 --config 参数文件。")
        return
    if a.text is not None:
        raise ValueError("请选择文字或 --config 其中一种输入。")
    data = json.loads(a.config.read_text(encoding="utf-8"))
    fields = {"text", "power", "lag", "highlight", "palette", "motion"}
    if not isinstance(data, dict) or set(data) != fields:
        raise ValueError("请使用预览页导出的六项参数。")
    if (not isinstance(data["text"], str) or data["motion"] not in ("jump","drop")
            or not isinstance(data["palette"],str) or data["palette"] not in PALETTES
            or type(data["lag"]) is not int or type(data["power"]) not in (float,int)
            or type(data["highlight"]) is not int):
        raise ValueError("参数值无效。")
    for key in fields:
        setattr(a, key, data[key])


def render(a):
    apply_config(a)
    w, h = SIZES[a.size]
    out = a.out.resolve()
    if out.suffix.lower() != ".mp4" or out.exists():
        raise ValueError("请指定新的 .mp4 输出路径，已有文件会保留。")
    if not shutil.which("ffmpeg"):
        raise ValueError("需要带 libx264 的 FFmpeg。也可离线打开 assets/preview.html。")
    if not 0.1 <= a.power <= 1.2 or not 0 <= a.lag <= 12:
        raise ValueError("弹力范围 0.1～1.2，错开范围 0～12 帧。")
    if not a.text.strip() or len(a.text) > 40:
        raise ValueError("请输入 1～40 个字符，长句请分镜。")
    out.parent.mkdir(parents=True, exist_ok=True)
    with resolve_font(a.font, a.index, out.parent) as font:
        size, letters = layout(a.text.strip(), font, w, h)
    if not 0 <= a.highlight <= len(letters):
        raise ValueError("重点字序号超出范围，空格不计数。")
    bg, ink, accent = PALETTES[a.palette]
    surface = sk.Surface(w,h)
    canvas = surface.getCanvas()
    canvas.clear(0xFFFF0000)
    fmt = "rgba" if np.asarray(surface.makeImageSnapshot())[0,0,0] == 255 else "bgra"
    jump = a.motion == "jump"
    length = (118 if jump else 90) + (len(letters)-1)*a.lag
    nframes = (length*a.fps+59)//60
    cmd = ["ffmpeg", "-nostdin", "-v", "error", "-n", "-f", "rawvideo",
           "-pixel_format", fmt, "-video_size", f"{w}x{h}", "-framerate", str(a.fps),
           "-i", "pipe:0", "-an", "-vf", "scale=out_color_matrix=bt709,format=yuv420p",
           "-c:v", "libx264", "-crf", "16", "-preset", "veryfast", "-colorspace", "bt709",
           "-color_primaries", "bt709", "-color_trc", "bt709", "-movflags", "+faststart", str(out)]
    with subprocess.Popen(cmd, stdin=subprocess.PIPE) as encoder:
        for frame in range(nframes):
            time = frame*60/a.fps
            canvas.clear(bg)
            for i, path in enumerate(letters):
                age = time - 18 - i*a.lag
                if not jump and age <= -15:
                    continue
                p = flex(path, age, size, jump=jump, side=(-1)**i, power=a.power)
                if not canvas.getDeviceClipBounds().contains(p.computeTightBounds().roundOut()):
                    raise ValueError("文字出界，请调低弹力或缩短文字。")
                color = accent if i == a.highlight-1 else ink
                paint = sk.Paint(AntiAlias=True, Color=color)
                if not jump:
                    paint.setAlphaf(min(1., (age+15)/7))
                canvas.drawPath(p, paint)
            encoder.stdin.write(surface.makeImageSnapshot().tobytes())
    if encoder.returncode:
        raise RuntimeError("FFmpeg 编码失败。请检查输出路径和 libx264。")
    print(f"{out}   {w}×{h}   {nframes} frames / {a.fps} fps")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("text", nargs="?")
    parser.add_argument("--config", type=Path, help="JSON from the offline preview")
    parser.add_argument("--out", required=True, type=Path)
    parser.add_argument("--font", type=Path)
    parser.add_argument("--index", type=int, help="TTC face, zero-based")
    parser.add_argument("--size", choices=SIZES, default="wide")
    parser.add_argument("--motion", choices=["jump","drop"], default="jump")
    parser.add_argument("--power", type=float, default=1.)
    parser.add_argument("--lag", type=int, default=8, help="Spacing in ticks at 60 Hz")
    parser.add_argument("--highlight", type=int, default=0, help="One-based ink index; 0 for none")
    parser.add_argument("--fps", type=int, choices=[30,60], default=60)
    parser.add_argument("--palette", choices=PALETTES, default="violet")
    try:
        render(parser.parse_args())
    except (ValueError, OSError, RuntimeError) as err:
        parser.error(str(err))
