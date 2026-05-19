---
name: "handwriting-pdf"
description: "Generates handwritten-style PDFs from text/markdown with perfect KaTeX formula rendering. Invoke when user wants to create handwritten notes, assignments, or documents as PDF."
---

# Handwriting PDF Generator

## When to Use
Invoke this skill when the user wants to:
- Generate a handwritten-style PDF from text or markdown content
- Create handwritten-looking notes, assignments, or documents
- Convert digital text to appear as handwriting in PDF format
- Generate PDFs with mathematical formulas that look handwritten

## Core Architecture

**Markdown → HTML (marked.js + KaTeX + handwritten fonts) → Edge headless → PDF**

```
用户输入 (Markdown)
     │
     ▼
┌──────────────────────────────────────┐
│  Python: 读取 .md，生成 HTML 模板    │
│  - raw Markdown 嵌入 <script> 标签   │
│  - 内联 CSS + KaTeX + marked.js     │
└──────────┬───────────────────────────┘
           │
           ▼
┌──────────────────────────────────────┐
│  Edge (Chromium) headless             │
│  - marked.js 解析 GFM Markdown        │
│  - KaTeX 渲染公式为精确 HTML/SVG      │
│  - 调用 print-to-PDF                  │
└──────────┬───────────────────────────┘
           │
           ▼
    ┌──────────────┐
    │  PDF 输出      │
    │  - 完美 KaTeX  │
    │  - 手写字体    │
    │  - 正确分页   │
    └──────────────┘
```

## Knowledge & Technical Overview

### Core Technologies
1. **KaTeX**: 业界标准的 JavaScript LaTeX 渲染引擎，精确模拟 TeX 排版
2. **marked**: 快速、轻量的 Markdown 解析器，支持 GFM（表格、任务列表、删除线等）
3. **Edge (Chromium)**: Windows 内置浏览器，支持 headless 模式打印 PDF
4. **Python**: 读取 .md 文件，生成 HTML 模板，调用 Edge 打印
5. **Handwritten Fonts**: 通过 @font-face 加载本地字体（楷体/STKaiti/华文行楷等）

### Why This Approach?

| 方案 | Markdown 解析 | 公式质量 | 依赖 |
|------|--------------|----------|------|
| ❌ matplotlib mathtext | — | 不支持 cases/bmatrix | matplotlib |
| ❌ Pillow 手动绘制 | — | 不精确、括号不对 | Pillow |
| ❌ KaTeX → SVG → svglib | — | SVG 解析失败 | Node.js + svglib |
| ❌ Python 手写正则解析 | 不支持列表/引用/代码 | 一般 | 无 |
| ✅ **marked + Edge headless PDF** | **GFM 完整支持** | **完美** | **Edge(系统自带)** |

### Dependencies
```bash
npm install katex marked  # KaTeX for formulas, marked for Markdown parsing
```

> **Note**: Markdown 解析在浏览器端由 marked.js 完成，Python 端无需安装 markdown 库。

### KaTeX 渲染效果
所有公式都与网页端一致，包括：
- ✅ `\begin{cases}` / `\end{cases}` — 方程组
- ✅ `\begin{bmatrix}` / `\end{bmatrix}` — 方括号矩阵
- ✅ `\begin{pmatrix}` / `\end{pmatrix}` — 圆括号矩阵
- ✅ `\frac{}{}` — 分数
- ✅ `\sqrt{}` — 根号
- ✅ `\sum`, `\int`, `\mathbf`, `\mathrm` 等

## Setup

### 1. Install Node.js + KaTeX
```bash
winget install OpenJS.NodeJS.LTS
cd your-project
npm init -y
npm install katex
```

### 2. Create generate_handwriting.py
The Python script that parses Markdown → generates HTML → calls Edge for PDF.

## Execution Instructions

When the user wants to generate a handwritten PDF:

1. Ensure Node.js + KaTeX + marked + Edge are available
2. Create `generate_handwriting.py` in the project directory
3. Run: `python generate_handwriting.py input.md output.pdf`
4. Optionally specify a custom font: modify `LOCAL_FONT` in `generate_handwriting.py`

## File List

| File | Purpose |
|------|---------|
| `generate_handwriting.py` | Main Python script |
| `node_modules/katex/` | KaTeX CSS and JS for formula rendering |
| `node_modules/marked/lib/marked.umd.js` | Markdown parser (GFM) |

## Output
The generated PDF contains:
- Perfect KaTeX-rendered mathematical formulas
- Handwritten Chinese font (楷体/KaiTi)
- Handwritten English font (Lucida Handwriting)
- Correct page breaks and margins (A4)
- Tables with proper borders and formatting
