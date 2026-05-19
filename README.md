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

## 已知问题

- **PDF 文字层选取顺序异常** — Chrome/Edge `--print-to-pdf` 在 KaTeX 公式附近的文字拖选时顺序错乱，根源在 Chromium 的 PDF 文字层生成算法，暂无法解决。
- **VS Code 预览内容缺失** — VS Code 的 PDF 预览插件（tomoki1207.pdf）基于旧版 PDF.js，可能无法正确渲染，表现为部分内容不显示。用 Edge / Chrome 直接打开即可。
