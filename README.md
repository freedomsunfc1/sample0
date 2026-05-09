# sample0

## Convert all supported files to Markdown

This repository includes a helper script to convert supported documents into Markdown using [MarkItDown](https://github.com/microsoft/markitdown).

### Usage

1. Install dependencies:

```powershell
python -m pip install -r requirements.txt
```

2. Run the converter:

```powershell
python convert_all_to_markdown.py <input-path> -o <output-directory>
```

Example:

```powershell
python convert_all_to_markdown.py . -o converted_markdown
```

The script recursively scans the input path(s) and converts all supported files to `.md` files in the output directory.

## Notes

- The script converts a broad set of supported formats, including PDF, Word, PowerPoint, Excel, images, audio, HTML, CSV, JSON, XML, ZIP, EPUB, and plain text.
- If `markitdown` is not installed, install it first with:

```powershell
python -m pip install 'markitdown[all]'
```

- For better control, you can install only the formats you need, such as `markitdown[pdf,docx,pptx]`.
- Output files preserve the input directory structure under the output directory.
- Use `--overwrite` to replace existing `.md` files in the output directory.
- Unsupported files are skipped, and warnings are printed to stderr for missing paths.