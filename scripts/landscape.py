#!/usr/bin/env python3
"""Measure the pages of a picture, document or video before anyone sees it.

Usage: python3 scripts/landscape.py <file>...

Nothing shown to a person is taller than wide. This measures what can be shown:
pictures, PDF pages, slide decks, word-processor pages, SVG and video. A file
that should have a shape but cannot be measured fails, so a missing tool never
turns into a pass. Plain text has no shape and is skipped. For a Google Doc,
Sheet or Slides file, export it to PDF and give the PDF. No external actions.
"""
import json
from pathlib import Path
import re
import shutil
import subprocess
import sys
import zipfile


class Unmeasurable(ValueError):
    """The file has a shape, and it could not be read."""


def kind(data):
    """What the first bytes say the file is. Names and extensions are not trusted."""
    if data.startswith((b"\x89PNG\r\n", b"\xff\xd8\xff", b"GIF87a", b"GIF89a", b"II*\x00", b"MM\x00*")):
        return "image"
    if data[:4] == b"RIFF" and data[8:12] == b"WEBP":
        return "image"
    if data[:2] == b"BM" and data[6:10] == b"\x00\x00\x00\x00":
        return "image"
    if data.startswith(b"%PDF"):
        return "pdf"
    if data.startswith(b"PK\x03\x04"):
        return "zip"
    if data[4:8] == b"ftyp":
        return "image" if data[8:12] in (b"avif", b"heic", b"heix", b"mif1") else "video"
    if data.startswith(b"\x1a\x45\xdf\xa3"):
        return "video"
    head = data[:2000].lstrip(b"\xef\xbb\xbf \t\r\n")
    if head.startswith(b"<svg") or (head.startswith(b"<?xml") and b"<svg" in head):
        return "svg"
    try:
        data.decode("utf-8")
    except UnicodeDecodeError:
        return "unknown"
    return "text"


def _image(path):
    try:
        from PIL import Image
    except ImportError as error:
        raise Unmeasurable("Pillow is needed to measure a picture") from error
    try:
        with Image.open(path) as picture:
            found = []
            turned = picture.getexif().get(274) in (5, 6, 7, 8)
            for number in range(getattr(picture, "n_frames", 1)):
                picture.seek(number)
                width, height = picture.size
                found.append((f"page {number + 1}", height, width) if turned else (f"page {number + 1}", width, height))
            return found
    except (OSError, SyntaxError, ValueError) as error:
        raise Unmeasurable(f"the picture cannot be opened: {error}") from error


def _pdf(path, data):
    tool = shutil.which("pdfinfo")
    if tool:
        done = subprocess.run([tool, "-f", "1", "-l", "100000", str(path)], capture_output=True, text=True,
                              errors="replace", timeout=60)
        sizes = re.findall(r"^Page\s+(\d+) size:\s+([\d.]+) x ([\d.]+)", done.stdout, re.M)
        turns = dict(re.findall(r"^Page\s+(\d+) rot:\s+(\d+)", done.stdout, re.M))
        if done.returncode == 0 and sizes:
            return [(f"page {n}", float(h), float(w)) if int(turns.get(n, 0)) % 180 else (f"page {n}", float(w), float(h))
                    for n, w, h in sizes]
        raise Unmeasurable("pdfinfo could not read the PDF")
    try:
        from pypdf import PdfReader
    except ImportError:
        pass
    else:
        found = []
        for number, page in enumerate(PdfReader(str(path)).pages, 1):
            width, height = float(page.cropbox.width), float(page.cropbox.height)
            if page.rotation % 180:
                width, height = height, width
            found.append((f"page {number}", width, height))
        return found
    # No PDF tool. Only a file that keeps every page box in plain sight can be read.
    if b"/ObjStm" in data:
        raise Unmeasurable("install poppler or pypdf to measure this PDF")
    boxes = re.findall(rb"/(?:MediaBox|CropBox)\s*\[\s*([-\d.]+)\s+([-\d.]+)\s+([-\d.]+)\s+([-\d.]+)\s*\]", data)
    if not boxes:
        raise Unmeasurable("install poppler or pypdf to measure this PDF")
    turned = any(int(value) % 180 for value in re.findall(rb"/Rotate\s+(-?\d+)", data))
    found = []
    for number, (x0, y0, x1, y1) in enumerate(boxes, 1):
        width, height = abs(float(x1) - float(x0)), abs(float(y1) - float(y0))
        found.append((f"page box {number}", height, width) if turned else (f"page box {number}", width, height))
    return found


def _office(path):
    try:
        with zipfile.ZipFile(path) as package:
            names = set(package.namelist())
            if "ppt/presentation.xml" in names:
                body = package.read("ppt/presentation.xml").decode("utf-8", "replace")
                size = re.search(r"<p:sldSz\b[^>]*>", body)
                if not size:
                    raise Unmeasurable("the deck names no slide size")
                cx, cy = (re.search(rf'\b{name}="(\d+)"', size.group(0)) for name in ("cx", "cy"))
                return [("every slide", float(cx.group(1)), float(cy.group(1)))]
            if "word/document.xml" in names:
                body = package.read("word/document.xml").decode("utf-8", "replace")
                found = []
                for number, tag in enumerate(re.findall(r"<w:pgSz\b[^>]*>", body), 1):
                    w, h = (re.search(rf'\bw:{name}="(\d+)"', tag) for name in ("w", "h"))
                    if w and h:
                        found.append((f"section {number}", float(w.group(1)), float(h.group(1))))
                # A document that names no page size opens as an upright page.
                return found or [("default page", 12240.0, 15840.0)]
            if "xl/workbook.xml" in names:
                return []
    except (zipfile.BadZipFile, KeyError, AttributeError) as error:
        raise Unmeasurable(f"the file cannot be opened: {error}") from error
    raise Unmeasurable("an archive has no pages to measure; give the files inside it")


def _svg(data):
    tag = re.search(rb"<svg\b[^>]*>", data)
    if tag:
        text = tag.group(0).decode("utf-8", "replace")
        box = re.search(r'\bviewBox\s*=\s*["\']\s*[-\d.]+[ ,]+[-\d.]+[ ,]+([\d.]+)[ ,]+([\d.]+)', text)
        width, height = (re.search(rf'\s{name}\s*=\s*["\']([\d.]+)(?:px|pt|mm|cm|in)?["\']', text)
                         for name in ("width", "height"))
        if width and height:
            return [("drawing", float(width.group(1)), float(height.group(1)))]
        if box:
            return [("drawing", float(box.group(1)), float(box.group(2)))]
    raise Unmeasurable("the drawing names no width and height")


def _video(path):
    tool = shutil.which("ffprobe")
    if not tool:
        raise Unmeasurable("install ffprobe to measure a video")
    done = subprocess.run([tool, "-v", "error", "-select_streams", "v", "-show_streams", "-of", "json", str(path)],
                          capture_output=True, text=True, errors="replace", timeout=60)
    try:
        streams = json.loads(done.stdout)["streams"]
        found = []
        for number, stream in enumerate(streams, 1):
            width, height = float(stream["width"]), float(stream["height"])
            turns = [stream.get("tags", {}).get("rotate")] + [s.get("rotation") for s in stream.get("side_data_list", [])]
            if any(value is not None and int(float(value)) % 180 for value in turns):
                width, height = height, width
            found.append((f"picture track {number}", width, height))
        return found
    except (KeyError, ValueError, TypeError) as error:
        raise Unmeasurable(f"the video cannot be read: {error}") from error


def pages(path):
    """[(label, width, height)] for each page, or None for plain text."""
    data = Path(path).read_bytes()
    what = kind(data)
    if what == "text":
        return None
    if what == "image":
        return _image(path)
    if what == "pdf":
        return _pdf(path, data)
    if what == "zip":
        return _office(path)
    if what == "svg":
        return _svg(data)
    if what == "video":
        return _video(path)
    raise Unmeasurable("this kind of file cannot be measured; give a picture or PDF of it")


def tall(path):
    """The pages that are taller than wide."""
    return [page for page in pages(path) or [] if page[2] > page[1]]


def main(argv):
    if not argv:
        print(__doc__)
        return 2
    failed = False
    for path in argv:
        try:
            found = tall(path)
        except (OSError, Unmeasurable) as error:
            print(f"FAIL: {path}: {error}")
            failed = True
            continue
        for label, width, height in found:
            print(f"FAIL: {path}: {label} is taller than wide ({width:g} x {height:g})")
            failed = True
    if not failed:
        print("OK: nothing is taller than wide.")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
