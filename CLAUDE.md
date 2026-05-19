# md2pdf4ai — Markdown to Handwritten PDF

Convert Markdown documents to A4 PDFs with KaTeX-rendered math formulas. Designed for AI coding assistants to invoke when users need to generate formatted PDF documents from Markdown content.

## When to Use

Invoke this skill when the user wants to:
- Generate a PDF from a Markdown file (notes, assignments, docs)
- Convert Markdown with LaTeX math formulas to a properly rendered PDF
- Create a document with handwritten-style Chinese fonts

## Usage

```python
from generate_handwriting import md_to_handwritten_pdf

# Basic: convert markdown to PDF
md_to_handwritten_pdf('input.md', 'output.pdf')

# With custom font
md_to_handwritten_pdf('input.md', 'output.pdf', font_path='/path/to/font.ttf')
```

## How It Works

1. Python reads the `.md` file and wraps it in an HTML template
2. Browser (Edge headless) loads the HTML:
   - **marked.js** parses GFM Markdown (tables, lists, code blocks, etc.)
   - **KaTeX** renders math formulas ($...$ and $$...$$)
3. Edge prints the rendered page to PDF via `--print-to-pdf`

## Dependencies

```bash
npm install katex marked
```

Requires a Chromium-based browser (Edge/Chrome/Chromium). Python stdlib only — no Python packages needed beyond `os`, `subprocess`, `shutil`.

## Cross-Platform

- **Windows**, **macOS**, **Linux** all supported
- Automatically detects Edge, Chrome, or Chromium on PATH

## Project Structure

| File | Purpose |
|------|---------|
| `generate_handwriting.py` | Main entry point |
| `package.json` | Node.js dependencies |
| `CLAUDE.md` | AI skill description (this file) |
| `README.md` | Brief project intro |
| `.trae/skills/handwriting-pdf/SKILL.md` | Trae IDE skill definition |
