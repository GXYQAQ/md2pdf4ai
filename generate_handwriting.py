import os
import shutil
import subprocess
import sys

_SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
KATEX_CSS = os.path.join(_SCRIPT_DIR, 'node_modules', 'katex', 'dist', 'katex.min.css')
KATEX_JS = os.path.join(_SCRIPT_DIR, 'node_modules', 'katex', 'dist', 'katex.min.js')
MARKED_JS = os.path.join(_SCRIPT_DIR, 'node_modules', 'marked', 'lib', 'marked.umd.js')
LOCAL_FONT = None
EDGE_CACHE = None


def find_edge():
    global EDGE_CACHE
    if EDGE_CACHE:
        return EDGE_CACHE

    # 1. Try PATH (cross-platform: msedge, edge, chrome, chromium)
    for name in ['msedge', 'microsoft-edge', 'edge', 'google-chrome', 'chrome', 'chromium', 'chromium-browser']:
        path = shutil.which(name)
        if path:
            EDGE_CACHE = path
            return path

    # 2. Platform-specific fallback paths
    if sys.platform == 'win32':
        candidates = [
            os.environ.get('ProgramFiles(x86)', '') + r'\Microsoft\Edge\Application\msedge.exe',
            os.environ.get('ProgramFiles', '') + r'\Microsoft\Edge\Application\msedge.exe',
            os.environ.get('LOCALAPPDATA', '') + r'\Microsoft\Edge\Application\msedge.exe',
        ]
    elif sys.platform == 'darwin':
        candidates = [
            '/Applications/Microsoft Edge.app/Contents/MacOS/Microsoft Edge',
            '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome',
            '/Applications/Chromium.app/Contents/MacOS/Chromium',
        ]
    else:  # linux
        candidates = [
            '/usr/bin/microsoft-edge',
            '/usr/bin/microsoft-edge-stable',
            '/usr/bin/google-chrome',
            '/usr/bin/google-chrome-stable',
            '/usr/bin/chromium',
            '/usr/bin/chromium-browser',
        ]

    for p in candidates:
        if os.path.exists(p):
            EDGE_CACHE = p
            return p
    return None


def generate_html(md_text, font_path=None):
    css_path = KATEX_CSS.replace('\\', '/')
    js_path = KATEX_JS.replace('\\', '/')
    marked_path = MARKED_JS.replace('\\', '/')

    safe_md = md_text.replace('</script>', '<\\/script>')

    font_css = ''
    font_family = "'KaiTi', 'STKaiti', serif"
    if font_path:
        font_abs = os.path.abspath(font_path).replace('\\', '/')
        base = os.path.splitext(os.path.basename(font_path))[0]
        font_css = f'''
  @font-face {{
    font-family: '{base}';
    src: url('file:///{font_abs}') format('truetype');
  }}'''
        font_family = f"'{base}', 'KaiTi', 'STKaiti', serif"

    return HTML_TEMPLATE.replace('{{KATEX_CSS}}', css_path) \
                        .replace('{{KATEX_JS}}', js_path) \
                        .replace('{{MARKED_JS}}', marked_path) \
                        .replace('{{MD_CONTENT}}', safe_md) \
                        .replace('{{FONT_CSS}}', font_css) \
                        .replace('{{FONT_FAMILY}}', font_family)


HTML_TEMPLATE = r'''<!DOCTYPE html>
<html><head><meta charset="utf-8">
<style>
  @page { size: A4; margin: 30mm 25mm 25mm 25mm; }
  {{FONT_CSS}}
  body {
    font-family: {{FONT_FAMILY}};
    color: #08081a;
    line-height: 1.7;
    padding: 0 20px;
    max-width: 100%;
  }
  h1 { font-size: 18pt; margin: 0 0 8pt 0; font-weight: bold; }
  h2 { font-size: 15pt; margin: 12pt 0 6pt 0; font-weight: bold; }
  h3 { font-size: 13pt; margin: 10pt 0 5pt 0; font-weight: bold; }
  h4, h5, h6 { font-size: 12pt; margin: 8pt 0 4pt 0; font-weight: bold; }
  p { font-size: 11.5pt; margin: 0 0 5pt 0; text-indent: 2em; }
  ul, ol { margin: 4pt 0; padding-left: 2em; }
  li { margin: 2pt 0; font-size: 11.5pt; }
  blockquote {
    border-left: 3pt solid #ccc;
    margin: 6pt 0;
    padding: 2pt 10pt;
    color: #555;
    font-size: 11pt;
  }
  blockquote p { margin: 2pt 0; text-indent: 0; }
  pre {
    background: #f5f4f0;
    border: 0.5pt solid #ddd;
    border-radius: 3pt;
    padding: 8pt;
    margin: 6pt 0;
    font-size: 9pt;
    line-height: 1.4;
    overflow: hidden;
    white-space: pre-wrap;
    word-break: break-word;
  }
  code { font-family: 'Courier New', monospace; }
  pre code { background: none; border: none; padding: 0; }
  table { border-collapse: collapse; margin: 6pt auto; font-size: 10.5pt; }
  th, td { border: 0.5pt solid #999; padding: 3pt 8pt; text-align: center; }
  th { font-weight: bold; background: #f0f0f0; }
  hr { border: none; border-top: 0.5pt solid #888; margin: 8pt 0; }
  img { max-width: 100%; height: auto; }
  a { color: #2d8cf0; text-decoration: none; }
  .katex-display { margin: 0.5em 0; text-align: center; }
  .math-error { color: #c00; }
  input[type="checkbox"] { margin-right: 4pt; }
  del { color: #999; }
</style>
<link rel="stylesheet" href="file:///{{KATEX_CSS}}">
</head><body>
<div id="content"></div>
<script id="md-source" type="text/plain">{{MD_CONTENT}}</script>
<script src="file:///{{MARKED_JS}}"></script>
<script src="file:///{{KATEX_JS}}"></script>
<script>
(function() {
  var mdText = document.getElementById('md-source').textContent;

  // Protect block math $$...$$ from markdown parsing
  var mathBlocks = [];
  mdText = mdText.replace(/\$\$([\s\S]*?)\$\$/g, function(_, expr) {
    mathBlocks.push(expr.trim());
    return '\x00MATHBLOCK' + (mathBlocks.length - 1) + '\x00';
  });

  // Protect inline math $...$
  var inlineMath = [];
  mdText = mdText.replace(/\$([^$]+?)\$/g, function(_, expr) {
    inlineMath.push(expr);
    return '\x00MATHINLINE' + (inlineMath.length - 1) + '\x00';
  });

  // Parse markdown with marked (GFM enables tables, task lists, strikethrough, etc.)
  var html = marked.parse(mdText, { gfm: true, breaks: false });

  // Render protected math with KaTeX
  html = html.replace(/\x00MATHBLOCK(\d+)\x00/g, function(_, i) {
    try {
      return katex.renderToString(mathBlocks[i], { displayMode: true, throwOnError: false });
    } catch(e) {
      return '<div class="math-error">' + mathBlocks[i] + '</div>';
    }
  });
  html = html.replace(/\x00MATHINLINE(\d+)\x00/g, function(_, i) {
    try {
      return katex.renderToString(inlineMath[i], { displayMode: false, throwOnError: false });
    } catch(e) {
      return '<span class="math-error">' + inlineMath[i] + '</span>';
    }
  });

  document.getElementById('content').innerHTML = html;
})();
</script>
</body></html>'''


def html_to_pdf(html_path, pdf_path):
    edge = find_edge()
    if not edge:
        raise RuntimeError('Chromium-based browser not found (install Edge/Chrome)')

    url = 'file:///' + os.path.abspath(html_path).replace('\\', '/')
    result = subprocess.run(
        [edge, '--headless', '--disable-gpu',
         f'--print-to-pdf={os.path.abspath(pdf_path)}', url],
        capture_output=True, text=True, timeout=30
    )
    if not os.path.exists(pdf_path):
        raise RuntimeError(f'PDF generation failed')
    return pdf_path


def md_to_handwritten_pdf(md_path, output_path, font_path=LOCAL_FONT):
    with open(md_path, 'r', encoding='utf-8') as f:
        md = f.read()

    html = generate_html(md, font_path)
    html_path = os.path.join(_SCRIPT_DIR, '_temp_gen.html')
    with open(html_path, 'w', encoding='utf-8') as f:
        f.write(html)

    try:
        result = html_to_pdf(html_path, output_path)
        print(f'PDF generated: {os.path.abspath(result)}')
    finally:
        if os.path.exists(html_path):
            os.remove(html_path)


if __name__ == '__main__':
    import sys
    src = sys.argv[1] if len(sys.argv) > 1 else 'input.md'
    dst = sys.argv[2] if len(sys.argv) > 2 else 'output_handwritten.pdf'
    md_to_handwritten_pdf(src, dst)
