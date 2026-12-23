#!/usr/bin/env python3
"""
PDF 合并工具
参考: pypdf (https://github.com/py-pdf/pypdf)
用法:
    python merge_pdf.py                          # 合并当前目录所有PDF（按文件名排序）
    python merge_pdf.py -o 合并结果.pdf           # 指定输出文件名
    python merge_pdf.py -l                        # 列出当前目录所有PDF
    python merge_pdf.py -o out.pdf a.pdf b.pdf    # 按指定顺序合并
"""

import argparse
import sys
from pathlib import Path
from typing import List

from pypdf import PdfWriter, PdfReader


def list_pdfs(directory: Path) -> List[Path]:
    """列出目录下所有 PDF 文件，按文件名排序"""
    pdfs = sorted(directory.glob("*.pdf"))
    return pdfs


def merge_pdfs(pdf_paths: List[Path], output_path: Path) -> int:
    """合并 PDF 文件，返回总页数"""
    writer = PdfWriter()

    total = 0
    for pdf_path in pdf_paths:
        try:
            reader = PdfReader(str(pdf_path))
            pages = len(reader.pages)
            print(f"  [+] {pdf_path.name}  ({pages} 页)")
            for page in reader.pages:
                writer.add_page(page)
            total += pages
        except Exception as e:
            print(f"  [!] 跳过 {pdf_path.name}: {e}", file=sys.stderr)

    if total == 0:
        print("[X] 没有成功读取任何页面。", file=sys.stderr)
        return 0

    writer.write(str(output_path))
    writer.close()
    return total


def main():
    parser = argparse.ArgumentParser(
        description="PDF 合并工具 — 将多个 PDF 合并为一个文件"
    )
    parser.add_argument(
        "files", nargs="*",
        help="要合并的 PDF 文件（不指定则合并当前目录所有 PDF）"
    )
    parser.add_argument(
        "-o", "--output", default="合并结果.pdf",
        help="输出文件名（默认: 合并结果.pdf）"
    )
    parser.add_argument(
        "-l", "--list", action="store_true",
        help="列出当前目录所有 PDF 文件"
    )
    parser.add_argument(
        "-d", "--dir", default=".",
        help="工作目录（默认: 当前目录）"
    )

    args = parser.parse_args()
    work_dir = Path(args.dir).resolve()
    dash = "-" * 40

    # 列出 PDF
    all_pdfs = list_pdfs(work_dir)

    if args.list:
        print(f"\n{dash} {work_dir}")
        print(f"   共 {len(all_pdfs)} 个 PDF 文件:\n")
        for i, f in enumerate(all_pdfs, 1):
            size_kb = f.stat().st_size / 1024
            print(f"   {i}. {f.name}  ({size_kb:.1f} KB)")
        print()
        return

    # 确定要合并的文件
    if args.files:
        pdf_paths = []
        for f in args.files:
            p = Path(f)
            if not p.is_absolute():
                p = work_dir / p
            if p.exists() and p.suffix.lower() == ".pdf":
                pdf_paths.append(p)
            else:
                print(f"[!] 文件不存在或非PDF: {f}", file=sys.stderr)
    else:
        pdf_paths = all_pdfs

    if not pdf_paths:
        print("[X] 没有找到可合并的 PDF 文件。", file=sys.stderr)
        sys.exit(1)

    output_path = work_dir / args.output

    # 避免输出文件出现在输入列表中
    pdf_paths = [p for p in pdf_paths if p.resolve() != output_path.resolve()]

    print(f"\n{dash} 正在合并 {len(pdf_paths)} 个文件 -> {output_path.name}\n")
    total_pages = merge_pdfs(pdf_paths, output_path)

    if total_pages > 0:
        size_kb = output_path.stat().st_size / 1024
        print(f"\n[OK] 合并完成！共 {total_pages} 页，输出: {output_path} ({size_kb:.1f} KB)\n")


if __name__ == "__main__":
    main()
