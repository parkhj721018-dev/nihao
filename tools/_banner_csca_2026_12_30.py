# -*- coding: utf-8 -*-
"""2026-12-30 긴급: CSCA 2027년 1월 회차 접수 개시를 홈페이지 상단 마감 배너 맨 위에 추가한다.

- 접수: 2026-12-30 16:00 KST (북경시간 15:00) ~ 2027-01-07 00:59 KST (북경시간 2027-01-06 23:59)
- 응시: 2027-01-23~24 (csca.cn 원문 2026-12-30 09:20 KST 확인)
- 2026-12-31 D-1 마감 5곳은 이미 배너에 들어 있어 그대로 둔다.
"""
import json
import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
bpath = os.path.join(ROOT, 'tools', 'deadline_banner.json')

d = json.load(open(bpath, encoding='utf-8'))
today = '2026-12-30'
kept = [it for it in d['items'] if it.get('date', '') >= today]
removed = len(d['items']) - len(kept)
items = kept

new = {
    'date': '2026-12-30',
    'slug': 'csca-jan-2027',
    'url': 'https://cafe.daum.net/nihaoabroad/OulS',
    'ko': 'CSCA 1월 회차 접수 (오늘 16:00 시작 · 1/7 00:59 마감)',
    'zh': 'CSCA 2027年1月考试报名（12月30日16:00起·1月7日00:59止）',
    'en': 'CSCA Jan 2027 registration (opens Dec 30 16:00, closes Jan 7 00:59 KST)',
}

items = [it for it in items if it.get('slug') != new['slug']]
items.insert(0, new)
items.sort(key=lambda it: it['date'])

d['items'] = items
d['version'] = '2026-12-30e'
d['updated'] = '2026-12-30 09:45'
json.dump(d, open(bpath, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('banner items', len(d['items']), 'removed past', removed, 'version', d['version'])
print('first 6:', [(it['date'], it['slug']) for it in d['items'][:6]])
