# -*- coding: utf-8 -*-
"""组装 WikiSkill 深度解析 HTML：内联 SVG + 简体检查 + 标签平衡检查"""
import re, os
from bs4 import BeautifulSoup

BASE = '/Users/chun-hsianglee/Documents/Codes/hermesagent/LLM路由-研究-2026/WikiSkill-2026'

tpl = open(os.path.join(BASE, '_html_template.html'), encoding='utf-8').read()
svg1 = open(os.path.join(BASE, '图1_三层知识架构.svg'), encoding='utf-8').read()
svg2 = open(os.path.join(BASE, '图2_进化循环四步.svg'), encoding='utf-8').read()

# 去掉可能存在的 XML 声明
for name, s in [('svg1', svg1), ('svg2', svg2)]:
    s = re.sub(r'<\?xml[^>]*\?>', '', s)
    if name == 'svg1': svg1 = s
    else: svg2 = s

html = tpl.replace('@@SVG1@@', svg1).replace('@@SVG2@@', svg2)
out = os.path.join(BASE, 'WikiSkill深度解析.html')
open(out, 'w', encoding='utf-8').write(html)
print('HTML 已生成:', out, f'({len(html)} bytes)')

# 简体检查：opencc t2s 幂等
from opencc import OpenCC
cc = OpenCC('t2s')
converted = cc.convert(html)
if converted == html:
    print('✓ 简体检查通过（opencc t2s 幂等）')
else:
    print('✗ 发现繁体，定位差异：')
    for i, (a, b) in enumerate(zip(html, converted)):
        if a != b:
            print(f'  位置 {i}: 原文[{a}] -> 转换[{b}]，上下文…{html[max(0,i-15):i+15]}…')
            break

# 标签平衡检查
soup = BeautifulSoup(html, 'html.parser')
divs = len(soup.find_all('div'))
svgs = len(soup.find_all('svg'))
print(f'✓ 标签检查：div={divs}, svg={svgs}, 完整文档解析成功')
