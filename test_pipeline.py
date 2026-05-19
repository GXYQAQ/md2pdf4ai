"""验证 marked + KaTeX + Edge headless 管线是否正常工作"""
import os, subprocess, sys, tempfile

_SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
MARKED_JS = os.path.join(_SCRIPT_DIR, 'node_modules', 'marked', 'lib', 'marked.umd.js')
KATEX_CSS = os.path.join(_SCRIPT_DIR, 'node_modules', 'katex', 'dist', 'katex.min.css')
KATEX_JS = os.path.join(_SCRIPT_DIR, 'node_modules', 'katex', 'dist', 'katex.min.js')

# 查找 Edge
def find_edge():
    candidates = [
        os.environ.get('ProgramFiles(x86)', '') + r'\Microsoft\Edge\Application\msedge.exe',
        os.environ.get('ProgramFiles', '') + r'\Microsoft\Edge\Application\msedge.exe',
        os.environ.get('LOCALAPPDATA', '') + r'\Microsoft\Edge\Application\msedge.exe',
    ]
    for p in candidates:
        if os.path.exists(p):
            return p
    return None

edge = find_edge()
if not edge:
    print('❌ Edge not found')
    sys.exit(1)

# 生成测试 HTML
css_path = KATEX_CSS.replace('\\', '/')
js_path = KATEX_JS.replace('\\', '/')
marked_path = MARKED_JS.replace('\\', '/')

html = f'''<!DOCTYPE html>
<html><head><meta charset="utf-8">
<link rel="stylesheet" href="file:///{css_path}">
<style>
  body {{ font-family: serif; max-width: 700px; margin: 0 auto; padding: 20px; }}
  .test {{ margin: 10px 0; padding: 8px; border: 1px solid #ccc; }}
  .pass {{ color: green; }} .fail {{ color: red; }}
</style>
</head><body>
<h1>Markdown + KaTeX 管线测试</h1>
<div id="output"></div>
<script src="file:///{marked_path}"></script>
<script src="file:///{js_path}"></script>
<script>
(function() {{
  var md = [
    '# 标题测试',
    '**粗体** *斜体* ~~删除线~~',
    '- 无序列表 1',
    '- 无序列表 2',
    '',
    '1. 有序列表 1',
    '2. 有序列表 2',
    '',
    '| A | B |',
    '|---|---|',
    '| 1 | 2 |',
    '',
    '行内公式 $E = mc^2$',
    '',
    '块级公式 $$\\sum_{{k=1}}^n k = \\frac{{n(n+1)}}{{2}}$$',
    '',
    '> 引用块',
    '',
    '`` `code`` `',
  ].join('\\n');

  var errors = [];

  // test 1: marked loaded
  if (typeof marked === 'undefined') errors.push('marked 未加载');
  else document.getElementById('output').innerHTML += '<div class="test pass">✅ marked 已加载</div>';

  // test 2: marked.parse works
  try {{
    var html = marked.parse('# hello');
    if (html.includes('<h1>')) document.getElementById('output').innerHTML += '<div class="test pass">✅ marked.parse() 工作正常</div>';
    else errors.push('marked.parse 输出异常');
  }} catch(e) {{ errors.push('marked.parse 错误: ' + e.message); }}

  // test 3: katex loaded
  if (typeof katex === 'undefined') errors.push('KaTeX 未加载');
  else document.getElementById('output').innerHTML += '<div class="test pass">✅ KaTeX 已加载</div>';

  // test 4: katex.renderToString works
  try {{
    var r = katex.renderToString('E=mc^2', {{displayMode:false,throwOnError:false}});
    if (r.includes('katex')) document.getElementById('output').innerHTML += '<div class="test pass">✅ KaTeX 渲染公式正常</div>';
    else errors.push('KaTeX 输出异常');
  }} catch(e) {{ errors.push('KaTeX 错误: ' + e.message); }}

  // test 5: Full pipeline (mark math → marked → restore math)
  var mathB = [], mathI = [];
  var processed = md.join('\\n');
  processed = processed.replace(/\\$\\$([\\s\\S]*?)\\$\\$/g, function(_, e) {{ mathB.push(e.trim()); return '\\\\x00MB' + (mathB.length-1) + '\\\\x00'; }});
  processed = processed.replace(/\\$([^\\$]+?)\\$/g, function(_, e) {{ mathI.push(e); return '\\\\x00MI' + (mathI.length-1) + '\\\\x00'; }});
  var finalHtml = marked.parse(processed, {{gfm:true}});
  finalHtml = finalHtml.replace(/\\\\x00MB(\\\\d+)\\\\x00/g, function(_, i) {{ return katex.renderToString(mathB[i], {{displayMode:true,throwOnError:false}}); }});
  finalHtml = finalHtml.replace(/\\\\x00MI(\\\\d+)\\\\x00/g, function(_, i) {{ return katex.renderToString(mathI[i], {{displayMode:false,throwOnError:false}}); }});

  var fullTest = document.createElement('div');
  fullTest.className = 'test';
  if (finalHtml.includes('katex') && finalHtml.includes('<h1>') && finalHtml.includes('<ul>')) {{
    fullTest.innerHTML = '<span class="pass">✅ 完整管线（公式保护→marked→KaTeX恢复）工作正常</span>';
    fullTest.innerHTML += '<hr><div>' + finalHtml + '</div>';
  }} else {{
    fullTest.innerHTML = '<span class="fail">❌ 完整管线异常</span>';
    errors.push('完整管线输出不完整');
  }}
  document.getElementById('output').appendChild(fullTest);

  if (errors.length) {{
    document.getElementById('output').innerHTML += '<div class="test fail">❌ 错误:<br>' + errors.join('<br>') + '</div>';
  }}
}})();
</script>
</body></html>'''

# 写入临时文件
html_path = os.path.join(_SCRIPT_DIR, '_test_pipeline.html')
with open(html_path, 'w', encoding='utf-8') as f:
    f.write(html)

# Edge headless 打印
pdf_path = os.path.join(_SCRIPT_DIR, '_test_pipeline.pdf')
url = 'file:///' + html_path.replace('\\', '/')
result = subprocess.run(
    [edge, '--headless', '--disable-gpu',
     f'--print-to-pdf={pdf_path}', url],
    capture_output=True, text=True, timeout=30
)

# 检查
if os.path.exists(pdf_path) and os.path.getsize(pdf_path) > 1000:
    print(f'✅ PDF 生成成功: {pdf_path} ({os.path.getsize(pdf_path)} bytes)')
    # 清理
    os.remove(html_path)
    os.remove(pdf_path)
    sys.exit(0)
else:
    print(f'❌ PDF 生成失败')
    print(f'STDERR: {result.stderr}')
    sys.exit(1)
