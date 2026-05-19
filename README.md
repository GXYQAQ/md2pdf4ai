# md2pdf4ai

Markdown 转 PDF，支持 KaTeX 数学公式，供 AI 调用。

```bash
python generate_handwriting.py input.md output.pdf
```

```python
from generate_handwriting import md_to_handwritten_pdf
md_to_handwritten_pdf('input.md', 'output.pdf')
```

依赖 `katex` + `marked`（npm），Python 标准库足矣，零第三方 Python 依赖。
