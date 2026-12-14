import argparse
import json
import re
import subprocess
import tempfile
import textwrap
from pathlib import Path


TIME = r"(?:\d{2,}:)?\d{2}:\d{2}\.\d{3}"
CUE = re.compile(rf"^({TIME})[ \t]+-->[ \t]+({TIME})(?:[ \t].*)?$", re.M)
ID = re.compile(r"[\w-]+", re.UNICODE)
ASS_HEADER = """[Script Info]
ScriptType: v4.00+
PlayResX: 1080
PlayResY: 1920
WrapStyle: 2
ScaledBorderAndShadow: yes

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Chinese,{font},46,&H00FFFFFF,&H00FFFFFF,&H00000000,&H00000000,-1,0,0,0,100,100,0,0,1,2,0,8,80,80,0,1
Style: English,Arial,32,&H00DFDFDF,&H00DFDFDF,&H00000000,&H00000000,0,0,0,0,100,100,0,0,1,2,0,8,80,80,0,1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""


def millis(value):
    parts = value.split(":")
    hours, minutes, seconds = (["0"] + parts if len(parts) == 2 else parts)
    whole, fraction = seconds.split(".")
    return (int(hours) * 3600 + int(minutes) * 60 + int(whole)) * 1000 + int(fraction)


def timestamp(value, ass=False):
    seconds, fraction = divmod(value, 1000)
    hours, remainder = divmod(seconds, 3600)
    minutes, seconds = divmod(remainder, 60)
    if ass:
        return f"{hours}:{minutes:02}:{seconds:02}.{fraction // 10:02}"
    return f"{hours:02}:{minutes:02}:{seconds:02},{fraction:03}"


def read_cues(vtt, translations):
    from html import unescape

    text = vtt.read_text(encoding="utf-8-sig")
    cues = []
    previous = 0
    for block in re.split(r"\n[ \t]*\n", text):
        match = CUE.search(block)
        if not match:
            continue
        start, end = map(millis, match.groups())
        if not previous <= start < end:
            raise ValueError(f"{vtt.name}: overlapping or invalid cues at {match[0]}")
        previous = end
        original = unescape(re.sub(r"<[^>]+>", "", block[match.end():]))
        cues.append((start, end, " ".join(original.split())))
    if not cues or len(cues) != len(translations):
        raise ValueError(f"{vtt.name}: {len(cues)} cues, {len(translations)} translations")
    result = []
    for (start, end, original), translation in zip(cues, translations):
        zh = " ".join(translation["zh"].split())
        en = " ".join(translation.get("en", original).split())
        if not zh or not en:
            raise ValueError(f"{vtt.name}: empty subtitle at {timestamp(start)}")
        result.append((start, end, zh, en))
    return result


def save_srt(folder, cues):
    folder.mkdir(parents=True, exist_ok=True)
    for filename, columns in [("中英双语.srt", (2, 3)), ("中文.srt", (2,)), ("English.srt", (3,))]:
        blocks = []
        for number, cue in enumerate(cues, 1):
            lines = "\n".join(cue[column] for column in columns)
            blocks.append(f"{number}\n{timestamp(cue[0])} --> {timestamp(cue[1])}\n{lines}")
        (folder / filename).write_text("\n\n".join(blocks) + "\n", encoding="utf-8-sig")


def ass_line(text, width):
    text = text.replace("\\", "＼").replace("{", "｛").replace("}", "｝")
    return textwrap.wrap(text, width=width, break_on_hyphens=False)


def probe(path):
    raw = subprocess.check_output([
        "ffprobe", "-v", "error", "-show_entries",
        "stream=codec_type,codec_name,width,height,r_frame_rate:format=duration",
        "-of", "json", str(path),
    ])
    return json.loads(raw)


def render(video, target, cues, item, font):
    source = probe(video)
    stream = next(stream for stream in source["streams"] if stream["codec_type"] == "video")
    duration = float(source["format"]["duration"])
    if cues[-1][1] > round(duration * 1000):
        raise ValueError(f"{video.name}: subtitles extend beyond the video")
    portrait = stream["height"] > stream["width"]
    picture_height = min(1920, 2 * round(1080 * stream["height"] / stream["width"] / 2))
    picture_y = (1920 - picture_height) // 2 if portrait else 285
    default_y = 1505 if portrait else max(1190, picture_y + picture_height + 45)
    y = item.get("subtitle_y", default_y)
    if not isinstance(y, int) or not 50 <= y <= 1700:
        raise ValueError("subtitle_y must be an integer between 50 and 1700")
    events = []
    for start, end, zh, en in cues:
        zh_lines = ass_line(zh, 20)
        en_lines = ass_line(en, 48)
        english_y = y + 57 * len(zh_lines)
        if english_y + 39 * len(en_lines) > 1910:
            raise ValueError(f"{video.name}: subtitle too long at {timestamp(start)}")
        for style, position, lines in [("Chinese", y, zh_lines), ("English", english_y, en_lines)]:
            ass_text = r"\N".join(lines)
            events.append(f"Dialogue: 0,{timestamp(start, True)},{timestamp(end, True)},{style},,0,0,{position},,{ass_text}")
    layout_y = "(oh-ih)/2" if portrait else "285"
    filters = (
        "fps=30,scale=1080:1920:force_original_aspect_ratio=decrease:force_divisible_by=2,"
        f"setsar=1,pad=1080:1920:(ow-iw)/2:{layout_y}:color=0x17191F,ass=track.ass"
    )
    target.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(prefix="clip-", dir=target.parent) as work:
        temp = Path(work)
        (temp / "track.ass").write_text(ASS_HEADER.format(font=font) + "\n".join(events), encoding="utf-8-sig")
        partial = temp / "video.mp4"
        subprocess.run([
            "ffmpeg", "-hide_banner", "-loglevel", "error", "-nostdin", "-i", str(video),
            "-map", "0:v:0", "-map", "0:a:0?", "-vf", filters, "-c:v", "libx264", "-preset",
            "veryfast", "-crf", "20", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a",
            "160k", "-movflags", "+faststart", str(partial),
        ], cwd=temp, check=True)
        output = probe(partial)
        actual = output["streams"][0]
        if (actual["width"], actual["height"], actual["r_frame_rate"]) != (1080, 1920, "30/1"):
            raise ValueError(f"{video.name}: unexpected export format")
        if abs(float(output["format"]["duration"]) - duration) > .10:
            raise ValueError(f"{video.name}: unexpected export duration")
        if any(s["codec_type"] == "audio" for s in source["streams"]) and not any(
            s["codec_type"] == "audio" for s in output["streams"]
        ):
            raise ValueError(f"{video.name}: missing export audio")
        partial.replace(target)


def main():
    parser = argparse.ArgumentParser(description="Package bilingual subtitles and Douyin copy")
    parser.add_argument("manifest", type=Path)
    parser.add_argument("output", type=Path)
    parser.add_argument("--render", action="store_true")
    parser.add_argument("--font", default="Microsoft YaHei", help="Installed Simplified Chinese font")
    args = parser.parse_args()
    manifest = args.manifest.resolve()
    output = args.output.resolve()
    items = json.loads(manifest.read_text(encoding="utf-8-sig"))
    if not items:
        parser.error("manifest contains no clips")
    prepared = []
    used = set()
    for item in items:
        clip_id, title = item["id"], item["title"]
        if not ID.fullmatch(clip_id) or clip_id.casefold() in used:
            parser.error(f"invalid or duplicate clip id: {clip_id}")
        used.add(clip_id.casefold())
        if not title.strip() or len(title) > 20 or title.splitlines() != [title]:
            parser.error(f"{clip_id}: title must fit on one line and contain 1–20 characters")
        video = manifest.parent / item["video"] if item.get("video") else None
        if args.render and (video is None or not video.is_file()):
            parser.error(f"{clip_id}: provide a source video for --render")
        cues = read_cues(manifest.parent / item["vtt"], item["translations"])
        prepared.append((clip_id, item, video, cues))

    copy = ["# 抖音发布文案"]
    for clip_id, item, video, cues in prepared:
        save_srt(output / "字幕" / clip_id, cues)
        if args.render:
            render(video, output / "成片" / f"{clip_id}.mp4", cues, item, args.font)
        lines = [
            f"## {clip_id}", f"**标题**　{item['title']}", f"**封面字**　{item['cover']}",
            item["caption"], " ".join(item["tags"]), f"**置顶评论**　{item['pinned_comment']}",
        ]
        if video:
            lines.append(f"原素材　{video.name}")
        copy.append("\n\n".join(lines))
        print(f"{clip_id} · {len(cues)} cues · {len(item['title'])}/20", flush=True)
    (output / "抖音发布文案.md").write_text("\n\n".join(copy) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
