#!/usr/bin/env python3
"""Build the Xiaohongshu 2 copy page at the existing GitHub Pages address."""

from html import escape
from pathlib import Path
import re

repo = Path(__file__).resolve().parent
xiaohongshu = repo.parents[1] / '推广' / '小红书'
note = xiaohongshu / '02_笔记工作区' / 'NOTE-20261209-001_小学英语语法总览导图'
markdown = (note / '00_最终小红书发布内容.md').read_text(encoding='utf-8')
fields = dict(
    (heading, content.strip())
    for heading, content in re.findall(
        r'^## ([^\n]+)\n(.*?)(?=^## |\Z)', markdown, re.M | re.S
    )
)
folder = note / '发布图片'
images = sorted(folder.glob('*.png'))
if len(images) != 6 or len(fields['10个标签'].split()) != 10:
    raise SystemExit('本篇应有 6 张放行图片和 10 个标签。')

values = {
    'title': fields['标题'],
    'body': fields['正文'],
    'tags': fields['10个标签'],
    'image_path': '~/' + folder.relative_to(Path.home()).as_posix(),
    'image_count': str(len(images)),
}
template = xiaohongshu / '04_制作工程' / '小红书2号文案页' / 'page.html'
page = re.sub(r'@@([a-z_]+)@@', lambda match: escape(values[match[1]]),
              template.read_text(encoding='utf-8'))
(repo / 'index.html').write_text(page, encoding='utf-8')
