#!/usr/bin/env python3
"""Convert supported documents to Markdown using MarkItDown."""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

SUPPORTED_EXTENSIONS = {
    ".pdf",
    ".docx",
    ".pptx",
    ".xlsx",
    ".xls",
    ".msg",
    ".eml",
    ".jpg",
    ".jpeg",
    ".png",
    ".gif",
    ".bmp",
    ".tiff",
    ".tif",
    ".mp3",
    ".wav",
    ".html",
    ".htm",
    ".csv",
    ".json",
    ".xml",
    ".zip",
    ".epub",
    ".txt",
}


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Convert documents and supported files to Markdown using markitdown."
    )
    parser.add_argument(
        "paths",
        nargs="+",
        help="Input file(s) or directory path(s) to convert.",
    )
    parser.add_argument(
        "-o",
        "--output",
        default="converted_markdown",
        help="Output directory for generated Markdown files. Default: converted_markdown",
    )
    parser.add_argument(
        "--overwrite",
        action="store_true",
        help="Overwrite existing output Markdown files.",
    )
    return parser.parse_args()


def is_supported(file_path: Path) -> bool:
    return file_path.suffix.lower() in SUPPORTED_EXTENSIONS


def collect_inputs(paths: list[str]) -> list[Path]:
    inputs: list[Path] = []
    for path_str in paths:
        path = Path(path_str)
        if not path.exists():
            print(f"Warning: path does not exist: {path}", file=sys.stderr)
            continue
        if path.is_file():
            inputs.append(path)
        else:
            for file in path.rglob("*"):
                if file.is_file() and is_supported(file):
                    inputs.append(file)
    return inputs


def build_output_path(source: Path, base_inputs: list[Path], output_dir: Path) -> Path:
    for base in base_inputs:
        if base.is_file():
            if source == base:
                return output_dir / source.with_suffix(".md").name
            continue
        try:
            relative = source.relative_to(base)
            return output_dir / relative.with_suffix(".md")
        except ValueError:
            continue
    return output_dir / source.with_suffix(".md").name


def main() -> int:
    args = parse_args()

    try:
        from markitdown import MarkItDown
    except ImportError:
        print(
            "Error: markitdown is not installed. Install it with:\n"
            "    python -m pip install 'markitdown[all]'\n"
            "or install only the formats you need.",
            file=sys.stderr,
        )
        return 1

    output_dir = Path(args.output)
    output_dir.mkdir(parents=True, exist_ok=True)

    input_paths = [Path(path) for path in args.paths if Path(path).exists()]
    if not input_paths:
        print("No valid input paths provided.", file=sys.stderr)
        return 1

    file_list = collect_inputs(args.paths)
    if not file_list:
        print("No supported files found in the provided paths.", file=sys.stderr)
        return 1

    md = MarkItDown(enable_plugins=False)
    successes = 0
    failures = 0

    for source in sorted(file_list):
        if source.suffix.lower() not in SUPPORTED_EXTENSIONS:
            continue

        target = build_output_path(source, input_paths, output_dir)
        target.parent.mkdir(parents=True, exist_ok=True)

        if target.exists() and not args.overwrite:
            print(f"Skip existing: {target}")
            continue

        try:
            print(f"Converting: {source} -> {target}")
            result = md.convert(str(source))
            text = getattr(result, "text_content", None)
            if text is None:
                text = str(result)

            target.write_text(text, encoding="utf-8")
            successes += 1
        except Exception as exc:
            print(f"Failed to convert {source}: {exc}", file=sys.stderr)
            failures += 1

    print(f"\nFinished: {successes} files converted, {failures} failures.")
    return 0 if failures == 0 else 2


if __name__ == "__main__":
    raise SystemExit(main())
