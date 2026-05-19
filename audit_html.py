from generate_handwriting import generate_html
import re, sys

def check_md(path, name):
    with open(path, 'r', encoding='utf-8') as f:
        md = f.read()
    html = generate_html(md)

    issues = []
    info = {}

    # 1. 原始 LaTeX 命令泄露
    raw_cmds = re.findall(r'\\begin\{[a-z]+\}', html)
    if raw_cmds:
        issues.append(f'Raw LaTeX \\begin commands: {len(raw_cmds)}')
    
    # 2. &amp; 在公式外
    amp_outside = len(re.findall(r'(?<!<div class="formula">[^<]*)&amp;(?![^<]*</div>)', html))
    if amp_outside:
        issues.append(f'&amp; outside formulas: {amp_outside}')
    
    # 3. $$ 标记残留（应该被 KaTeX JS 处理掉，但打印时可能残留）
    dollar_residue = html.count('$$')
    if dollar_residue:
        info['$$ count (normal for HTML)'] = dollar_residue

    # 4. 空标签
    empty_p = len(re.findall(r'<p></p>', html))
    if empty_p:
        issues.append(f'Empty p tags: {empty_p}')

    # 5. 缺少文字的内容
    for pattern, desc in [
        (r'<h1>(.*?)</h1>', 'h1 titles'),
        (r'<h2>(.*?)</h2>', 'h2 titles'),
        (r'<h3>(.*?)</h3>', 'h3 titles'),
        (r'<div class="formula">', 'block formulas'),
        (r'<span class="inline-formula">', 'inline formulas'),
        (r'<table>', 'tables'),
        (r'<pre><code>', 'code blocks'),
    ]:
        matches = re.findall(pattern, html)
        info[desc] = len(matches)

    # 6. 检查 h3 是否缺字
    for h3 in re.findall(r'<h3>(.*?)</h3>', html):
        if not h3 or h3[0] in '. ':
            issues.append(f'Suspicious h3: "{h3[:30]}"')

    # 7. 检查 h1/h2 是否缺字
    for tag in ['h1', 'h2']:
        for h in re.findall(f'<{tag}>(.*?)</{tag}>', html):
            if not h or len(h) < 2:
                issues.append(f'Suspicious {tag}: "{h}"')

    # 8. 检查代码块内容
    for code in re.findall(r'<pre><code>(.*?)</code></pre>', html, re.DOTALL):
        if not code.strip():
            issues.append('Empty code block')
            break

    print(f'\n{"="*40}')
    print(f'{name}:')
    print(f'{"="*40}')
    for k, v in info.items():
        print(f'  {k}: {v}')
    if issues:
        print(f'  ❌ Issues ({len(issues)}):')
        for iss in issues:
            print(f'    - {iss}')
    else:
        print(f'  ✅ No issues found')

check_md(r'd:\test\skill_Make\linear_equations.md', 'linear_equations.md')
check_md(r'd:\test\skill_Make\test_comprehensive.md', 'test_comprehensive.md')
check_md(r'd:\test\skill_Make\test_handwritten.md', 'test_handwritten.md')
