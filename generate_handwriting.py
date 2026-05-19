import os
import re
import subprocess

_SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
KATEX_CSS = os.path.join(_SCRIPT_DIR, 'node_modules', 'katex', 'dist', 'katex.min.css')
KATEX_JS = os.path.join(_SCRIPT_DIR, 'node_modules', 'katex', 'dist', 'katex.min.js')
EDGE_CACHE = None


def find_edge():
    global EDGE_CACHE
    if EDGE_CACHE:
        return EDGE_CACHE
    candidates = [
        os.environ.get('ProgramFiles(x86)', '') + r'\Microsoft\Edge\Application\msedge.exe',
        os.environ.get('ProgramFiles', '') + r'\Microsoft\Edge\Application\msedge.exe',
        os.environ.get('LOCALAPPDATA', '') + r'\Microsoft\Edge\Application\msedge.exe',
    ]
    for p in candidates:
        if os.path.exists(p):
            EDGE_CACHE = p
            return p
    return None


def esc_html(s):
    return s.replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;').replace('"', '&quot;')


def process_text(text):
    """Convert **bold** to <strong> and HTML-escape the rest"""
    parts = re.split(r'(\*\*.+?\*\*)', text)
    result = []
    for part in parts:
        if part.startswith('**') and part.endswith('**'):
            result.append(f'<strong>{esc_html(part[2:-2])}</strong>')
        else:
            result.append(esc_html(part))
    return ''.join(result)


def wrap_inline_formulas(text):
    parts = re.split(r'(\$[^$]+?\$)', text)
    if len(parts) == 1:
        return process_text(text)
    result = ''
    for seg in parts:
        if seg.startswith('$') and seg.endswith('$'):
            inner = seg[1:-1]
            result += f'<span class="inline-formula">$${inner}$$</span>'
        else:
            result += process_text(seg)
    return result


def md_to_html(md_text):
    lines = md_text.split('\n')
    parts = []
    i = 0

    while i < len(lines):
        line = lines[i]

        if line.strip().startswith('```'):
            code_lines = []
            i += 1
            lang = line.strip()[3:].strip()
            while i < len(lines) and not lines[i].strip().startswith('```'):
                code_lines.append(lines[i])
                i += 1
            if i < len(lines):
                i += 1
            code_text = esc_html('\n'.join(code_lines))
            parts.append(f'<pre><code>{code_text}</code></pre>')

        elif line.strip().startswith('$$'):
            formula = line.strip()
            if formula.endswith('$$') and formula.count('$$') >= 2:
                inner = formula[2:-2].strip()
                parts.append(f'<div class="formula">$${inner}$$</div>')
                i += 1
            else:
                flines = [line]
                i += 1
                while i < len(lines) and '$$' not in lines[i]:
                    flines.append(lines[i])
                    i += 1
                if i < len(lines):
                    flines.append(lines[i])
                    i += 1
                formula = '\n'.join(flines).strip()
                inner = formula[2:-2].strip()
                parts.append(f'<div class="formula">$${inner}$$</div>')

        elif line.startswith('# '):
            parts.append(f'<h1>{process_text(line[2:])}</h1>')
        elif line.startswith('## '):
            parts.append(f'<h2>{process_text(line[3:])}</h2>')
        elif line.startswith('### '):
            parts.append(f'<h3>{process_text(line[4:])}</h3>')
        elif line.strip() in ('---', '***'):
            parts.append('<hr>')

        elif line.strip().startswith('!['):
            alt_match = re.match(r'!\[(.*?)\]\(.*?\)', line.strip())
            alt_text = alt_match.group(1) if alt_match else '图片'
            parts.append(f'<p>[图片: {esc_html(alt_text)}]</p>')

        elif line.startswith('|'):
            tbl = []
            while i < len(lines) and lines[i].startswith('|'):
                if not re.match(r'^\|[\s\-:]+\|', lines[i]):
                    tbl.append(lines[i])
                i += 1
            if tbl:
                html = '<table>'
                for ri, tl in enumerate(tbl):
                    cells = [c.strip() for c in tl.strip().strip('|').split('|')]
                    tag = 'th' if ri == 0 else 'td'
                    html += '<tr>'
                    for c in cells:
                        processed = wrap_inline_formulas(c)
                        html += f'<{tag}>{processed}</{tag}>'
                    html += '</tr>'
                html += '</table>'
                parts.append(html)

        elif line.strip() == '':
            parts.append('<div class="spacer"></div>')

        else:
            parts.append(f'<p>{wrap_inline_formulas(line)}</p>')

        i += 1

    return '\n'.join(parts)


def generate_html(md_text):
    content = md_to_html(md_text)
    css_path = KATEX_CSS.replace('\\', '/')
    js_path = KATEX_JS.replace('\\', '/')

    return f'''<!DOCTYPE html>
<html><head><meta charset="utf-8">
<style>
  @page {{ size: A4; margin: 30mm 25mm 25mm 25mm; }}
  body {{
    font-family: 'KaiTi', 'STKaiti', serif;
    color: #08081a;
    line-height: 1.7;
  }}
  h1 {{ font-size: 18pt; margin: 0 0 8pt 0; font-weight: bold; }}
  h2 {{ font-size: 15pt; margin: 12pt 0 6pt 0; font-weight: bold; }}
  h3 {{ font-size: 13pt; margin: 10pt 0 5pt 0; font-weight: bold; }}
  p {{ font-size: 11.5pt; margin: 0 0 5pt 0; text-indent: 2em; }}
  .formula {{ margin: 6pt 0; text-align: center; }}
  .formula .katex-display {{ margin: 0; }}
  .spacer {{ height: 6pt; }}
  hr {{ border: none; border-top: 0.5pt solid #888; margin: 8pt 0; }}
  pre {{ background: #f5f4f0; border: 0.5pt solid #ddd; border-radius: 3pt; padding: 8pt; margin: 6pt 0; font-size: 9pt; line-height: 1.4; overflow-x: auto; }}
  code {{ font-family: 'Courier New', monospace; }}
  table {{ border-collapse: collapse; margin: 6pt auto; font-size: 10.5pt; }}
  th, td {{ border: 0.5pt solid #999; padding: 3pt 8pt; text-align: center; }}
  th {{ font-weight: bold; }}
</style>
<link rel="stylesheet" href="file:///{css_path}">
</head><body>
{content}
<script src="file:///{js_path}"></script>
<script>
(function() {{
  document.querySelectorAll('.formula').forEach(function(el) {{
    var text = el.textContent.trim();
    var m = text.match(/^\\$\\$([\\s\\S]*)\\$\\$$/);
    if (m) {{
      try {{ el.innerHTML = katex.renderToString(m[1], {{displayMode:true,throwOnError:false}}); }}
      catch(e) {{ el.textContent = m[1]; }}
    }}
  }});
  document.querySelectorAll('.inline-formula').forEach(function(el) {{
    var text = el.textContent.trim();
    var m = text.match(/^\\$\\$([\\s\\S]*)\\$\\$$/);
    if (m) {{
      try {{ el.outerHTML = katex.renderToString(m[1], {{displayMode:false,throwOnError:false}}); }}
      catch(e) {{ el.textContent = m[1]; }}
    }}
  }});
}})();
</script>
</body></html>'''


def html_to_pdf(html_path, pdf_path):
    edge = find_edge()
    if not edge:
        raise RuntimeError('Microsoft Edge not found')

    url = 'file:///' + os.path.abspath(html_path).replace('\\', '/')
    result = subprocess.run(
        [edge, '--headless', '--disable-gpu',
         f'--print-to-pdf={os.path.abspath(pdf_path)}', url],
        capture_output=True, text=True, timeout=30
    )
    if not os.path.exists(pdf_path):
        raise RuntimeError(f'PDF generation failed')
    return pdf_path


def md_to_handwritten_pdf(md_path, output_path):
    with open(md_path, 'r', encoding='utf-8') as f:
        md = f.read()

    html = generate_html(md)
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
