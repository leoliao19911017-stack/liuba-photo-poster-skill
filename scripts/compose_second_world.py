"""Compose a 3:4 poster and verify that its upper half equals the prepared photo."""

import argparse
import json
from pathlib import Path
import shutil
import subprocess
from tempfile import TemporaryDirectory

PAPER = "0xf6f0e3"


def run(tool, *arguments):
    result = subprocess.run(
        [tool, *map(str, arguments)], capture_output=True, text=True,
        encoding="utf-8", errors="replace",
    )
    if result.returncode:
        raise ValueError(result.stderr.strip() or f"{tool} exited with {result.returncode}")
    return result.stdout.strip()


def ffmpeg(*arguments):
    return run(
        "ffmpeg", "-hide_banner", "-loglevel", "error", "-nostdin",
        "-filter_threads", "1", "-filter_complex_threads", "1", *arguments,
    )


def png_options():
    return ("-frames:v", "1", "-c:v", "png", "-pix_fmt", "rgb24", "-update", "1")


def read_png_size(path):
    info = json.loads(run(
        "ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries",
        "stream=codec_name,pix_fmt,width,height", "-of", "json", path,
    ))
    streams = info.get("streams", [])
    if not streams or streams[0].get("codec_name") != "png" or streams[0].get("pix_fmt") != "rgb24":
        raise ValueError(f"Expected an opaque RGB PNG: {path}")
    return streams[0]["width"], streams[0]["height"]


def cover(width, height, anchor_x=0.5, anchor_y=0.5):
    return (
        f"scale={width}:{height}:force_original_aspect_ratio=increase:flags=lanczos,"
        f"crop={width}:{height}:trunc((iw-{width})*{anchor_x}):"
        f"trunc((ih-{height})*{anchor_y}):exact=1,setsar=1"
    )


def pixel_hash(path, video_filter="format=rgb24"):
    return ffmpeg(
        "-i", path, "-map", "0:v:0", "-vf", video_filter, "-frames:v", "1",
        "-c:v", "rawvideo", "-threads:v", "1", "-f", "hash", "-hash", "sha256", "pipe:1",
    )


def check(top, poster):
    width, half_height = read_png_size(top)
    if width * 2 != half_height * 3:
        raise ValueError(f"Photo panel must be 3:2, got {width} × {half_height}: {top}")
    if read_png_size(poster) != (width, 2 * half_height):
        raise ValueError("Poster must be 3:4 with the photo panel exactly half its height")
    actual = pixel_hash(poster, f"format=rgb24,crop={width}:{half_height}:0:0:exact=1")
    if actual != pixel_hash(top):
        raise ValueError("Poster upper half differs from the prepared photo")
    return f"{width} x {2 * half_height}, upper {half_height} rows match ({actual})"


def check_destinations(*paths):
    if len({path.resolve() for path in paths}) != len(paths):
        raise ValueError("Output paths must be distinct")
    for path in paths:
        if path.suffix.lower() != ".png":
            raise ValueError(f"Output must have a .png extension: {path}")
        if path.exists() or path.is_symlink():
            raise ValueError(f"Output already exists: {path}")
        if not path.parent.is_dir():
            raise ValueError(f"Output parent directory does not exist: {path.parent}")


def publish(source, destination):
    with source.open("rb") as contents:
        output = destination.open("xb")
        try:
            with output:
                shutil.copyfileobj(contents, output)
        except OSError:
            destination.unlink(missing_ok=True)
            raise


def prepare(args, work):
    check_destinations(args.top, args.guide)
    if args.width < 3 or args.width % 3:
        raise ValueError("Width must be a positive multiple of 3")
    width, height = args.width, args.width * 2 // 3
    top, guide = work / "top.png", work / "guide.png"
    # FFmpeg applies the orientation metadata before user filters.
    ffmpeg(
        "-i", args.photo, "-map", "0:v:0", "-vf",
        "format=rgb24," + cover(width, height, args.anchor_x, args.anchor_y),
        *png_options(), top,
    )
    ffmpeg(
        "-i", top, "-map", "0:v:0", "-vf",
        f"pad={width}:{2 * height}:0:0:color={PAPER}", *png_options(), guide,
    )
    result = check(top, guide)
    publish(top, args.top)
    publish(guide, args.guide)
    return result


def finish(args, work):
    check_destinations(args.out)
    width, height = read_png_size(args.top)
    if width * 2 != height * 3:
        raise ValueError("Prepared photo panel must have a 3:2 aspect ratio")
    if args.art_mode == "lower" and args.seam is not None:
        raise ValueError("--seam applies only to full-frame artwork")
    lower_filters = ["format=rgb24"]
    if args.art_mode == "full":
        seam = 0.5 if args.seam is None else args.seam
        if not 0 < seam < 1:
            raise ValueError("--seam must be a fraction strictly between 0 and 1")
        edge = rf"clip(round(ih*{seam})\,1\,ih-1)"
        # Keep the generated panel's upper boundary when aspect ratios differ.
        lower_filters.append(f"crop=w=iw:h=ih-({edge}):x=0:y=ih-oh:exact=1")
    lower_filters.append(cover(width, height, anchor_y=0 if args.art_mode == "full" else 0.5))
    lower = ",".join(lower_filters)
    poster = work / "poster.png"
    ffmpeg(
        "-i", args.top, "-i", args.art, "-filter_complex",
        f"[0:v:0]format=rgb24,setsar=1[top];[1:v:0]{lower}[paper];"
        "[top][paper]vstack=inputs=2:shortest=1[out]",
        "-map", "[out]", *png_options(), poster,
    )
    result = check(args.top, poster)
    publish(poster, args.out)
    return result


def fraction(value):
    number = float(value)
    if not 0 <= number <= 1:
        raise argparse.ArgumentTypeError("expected a value from 0 to 1")
    return number


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="command", required=True)
    setup = commands.add_parser("prepare", help="Crop original and make an ivory layout guide")
    setup.add_argument("--photo", type=Path, required=True)
    setup.add_argument("--top", type=Path, required=True)
    setup.add_argument("--guide", type=Path, required=True)
    setup.add_argument("--width", type=int, default=1200)
    setup.add_argument("--anchor-x", type=fraction, default=0.5, help="0=left, 1=right")
    setup.add_argument("--anchor-y", type=fraction, default=0.5, help="0=top, 1=bottom")
    printout = commands.add_parser("finish", help="Pair prepared photo with generated lower panel")
    printout.add_argument("--top", type=Path, required=True)
    printout.add_argument("--art", type=Path, required=True, help="Opaque artwork file")
    printout.add_argument("--out", type=Path, required=True)
    printout.add_argument("--art-mode", choices=("full", "lower"), default="full")
    printout.add_argument("--seam", type=fraction, help="Fractional full-art height (default 0.5)")
    verify = commands.add_parser("verify", help="Check dimensions and exact upper-panel pixels")
    verify.add_argument("--top", type=Path, required=True)
    verify.add_argument("--out", type=Path, required=True)
    args = parser.parse_args()
    try:
        if args.command == "verify":
            result = check(args.top, args.out)
        else:
            with TemporaryDirectory(prefix="second-world-") as directory:
                action = prepare if args.command == "prepare" else finish
                result = action(args, Path(directory))
    except FileNotFoundError as error:
        parser.exit(1, f"Error: {error.filename or 'required file not found'}. "
                    "Check paths and confirm ffmpeg and ffprobe are on PATH.\n")
    except (ValueError, OSError) as error:
        parser.exit(1, f"Error: {error}\n")
    print("OK: " + result)


if __name__ == "__main__":
    main()
