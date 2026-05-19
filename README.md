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

## 实现过程

```
Markdown 文件
  │  Python: 读取 .md 文件，嵌入 HTML 模板（含 marked.js + katex.js）
  ▼
HTML 页面
  │  Edge headless 加载 HTML
  │  ① marked.js 解析 Markdown 为 HTML（GFM 标准）
  │  ② KaTeX 渲染 $$...$$ 和 $...$ 公式
  │  ③ 公式先被占位符保护，避免 marked 误处理，
  │    完成解析后再由 KaTeX 渲染还原
  ▼
PDF 输出
```

~~支持 Windows / macOS / Linux（正在实现）。~~

## 已知问题

- **PDF 文字层选取顺序异常** — Chrome/Edge `--print-to-pdf` 在 KaTeX 公式附近的文字拖选时顺序错乱，根源在 Chromium 的 PDF 文字层生成算法，暂无法解决。
- **VS Code 预览内容缺失** — VS Code 的部分 PDF 预览插件基于旧版 PDF.js，可能无法正确渲染，内容缺失。用 Edge / Chrome 直接打开即可。
