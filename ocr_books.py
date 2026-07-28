#!/usr/bin/env python3
"""
OCR script for scanned PDFs using pdftoppm + tesseract CLI.
Optimized: 150 DPI, JPEG output, smaller batches.
"""

import os
import re
import subprocess
import tempfile
import shutil
from pathlib import Path

DL_DIR = Path("/root/.openclaw/workspace/downloads")
OUT_DIR = Path("/root/.openclaw/workspace/memory/药明康德SOP")
TMP_DIR = Path(tempfile.mkdtemp(prefix="ocr_"))

PDFS = {
    "有机合成实验室手册22版": DL_DIR / "19f3d0b8-1122-8af3-8000-00004ffcf668_有机合成实验室手册_原著第22版_德_克劳泽_施韦特利克等编著_万均_温永红_陈玉等译_etc._.pdf",
    "有机化学实验课程原则": DL_DIR / "19f3d0b7-c892-86f6-8000-0000548b5dfd_有机化学实验课程原则.pdf",
}

TESS_LANG = "chi_sim+eng"
BATCH_SIZE = 50   # smaller batches for faster turnaround
DPI = 150         # sufficient for text OCR, much faster


def get_page_count(pdf_path: Path) -> int:
    out = subprocess.run(["pdfinfo", str(pdf_path)], capture_output=True, text=True, timeout=30)
    m = re.search(r"Pages:\s+(\d+)", out.stdout)
    return int(m.group(1)) if m else 0


def convert_pages(pdf_path: Path, first: int, last: int, out_prefix: Path) -> list[Path]:
    """Convert page range to JPEG images via pdftoppm."""
    cmd = [
        "pdftoppm", "-jpeg", "-jpegopt", "quality=85",
        "-r", str(DPI),
        "-f", str(first), "-l", str(last),
        str(pdf_path), str(out_prefix)
    ]
    subprocess.run(cmd, capture_output=True, timeout=300)
    files = sorted(out_prefix.parent.glob(f"{out_prefix.name}-*.jpg"))
    return files


def ocr_image(img_path: Path) -> str:
    result = subprocess.run(
        ["tesseract", str(img_path), "stdout", "-l", TESS_LANG],
        capture_output=True, text=True, timeout=60
    )
    return result.stdout


def guess_structure_page(text: str) -> bool:
    t = text.strip()
    if len(t) < 30:
        return True
    lines = t.splitlines()
    if len(lines) < 3:
        return True
    return False


def detect_chapter_heading(text: str) -> str | None:
    lines = text.strip().splitlines()
    for line in lines[:10]:
        line = line.strip()
        if re.match(r"^(第[一二三四五六七八九十\d]+[章节篇]|Chapter\s+\d+|附录|[\d\.]+\s+[^。]{2,30})$", line):
            return line
        if re.match(r"^\d+[\.\s]+[\u4e00-\u9fa5A-Za-z].{2,40}$", line) and len(line) < 50:
            return line
    return None


def process_pdf(name: str, pdf_path: Path) -> dict:
    total = get_page_count(pdf_path)
    print(f"\n>>> {name}: {total} pages")

    out_md = OUT_DIR / f"{name}_OCR.md"
    md_lines = [f"# {name}\n", f"> OCR extracted from scanned PDF ({total} pages)\n", ""]

    success = 0
    failed = 0
    structure_lines = []
    current_chapter = None

    for batch_start in range(1, total + 1, BATCH_SIZE):
        batch_end = min(batch_start + BATCH_SIZE - 1, total)
        print(f"  [{batch_start:4d}-{batch_end:4d}] ", end="", flush=True)

        prefix = TMP_DIR / f"{name}_p{batch_start}"
        images = convert_pages(pdf_path, batch_start, batch_end, prefix)

        if not images:
            print("NO_IMAGES")
            failed += (batch_end - batch_start + 1)
            continue

        for idx, img in enumerate(images):
            page_num = batch_start + idx
            try:
                text = ocr_image(img)
                success += 1
            except Exception as e:
                print(f"ERR{p}")
                failed += 1
                text = ""

            heading = detect_chapter_heading(text)
            if heading and heading != current_chapter:
                current_chapter = heading
                md_lines.append(f"\n## {heading}\n")
                structure_lines.append(f"- {heading} (page {page_num})")

            md_lines.append(f"\n<!-- Page {page_num} -->\n")

            if guess_structure_page(text):
                md_lines.append("\n> [OCR质量差：可能为复杂结构图或空白页]\n")
                if text.strip():
                    md_lines.append("```")
                    md_lines.append(text.rstrip())
                    md_lines.append("```")
            else:
                md_lines.append(text.rstrip())

            img.unlink(missing_ok=True)

        print(f"ok ({len(images)} imgs)")

    out_md.parent.mkdir(parents=True, exist_ok=True)
    with open(out_md, "w", encoding="utf-8") as f:
        f.write("\n".join(md_lines))

    return {
        "name": name,
        "total": total,
        "success": success,
        "failed": failed,
        "output": str(out_md),
        "structure": structure_lines,
    }


if __name__ == "__main__":
    try:
        OUT_DIR.mkdir(parents=True, exist_ok=True)
        results = []
        for name, path in PDFS.items():
            if not path.exists():
                print(f"SKIP: {name} — not found")
                continue
            r = process_pdf(name, path)
            results.append(r)

        print("\n" + "=" * 60)
        print("DONE")
        print("=" * 60)
        for r in results:
            print(f"\n📖 {r['name']}")
            print(f"   Pages: {r['total']} | Success: {r['success']} | Failed: {r['failed']}")
            print(f"   Out:   {r['output']}")
            print(f"   Chapters ({len(r['structure'])}):")
            for s in r['structure'][:40]:
                print(f"      {s}")
    finally:
        shutil.rmtree(TMP_DIR, ignore_errors=True)
