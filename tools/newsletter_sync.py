#!/usr/bin/env python3
"""CRCIV MAGAZINE 뉴스레터 동기화.

newsletter/ 폴더에 받은 PDF(예: 'CRCIV MAGAZINE  2026년 09월58호_….pdf')를 넣고 실행하면
1) 파일 이름을 crciv-magazine-058-2026-09.pdf 로 바꾸고
2) 첫 쪽으로 표지 이미지(newsletter/covers/)를 만들고
3) newsletter_data.json 을 다시 씁니다.
영어 번역 newsletter/en/NNN.json(topic_en, sections_en, articles)이 있으면 함께 반영합니다.

실행: python3 tools/newsletter_sync.py   (저장소 최상위 폴더에서, pymupdf 필요)
"""
import glob
import json
import os
import re
import unicodedata

import pymupdf

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
NL = os.path.join(ROOT, 'newsletter')
COVERS = os.path.join(NL, 'covers')
OUT = os.path.join(ROOT, 'newsletter_data.json')


def rename_new_files():
    for f in glob.glob(os.path.join(NL, '*.pdf')):
        name = unicodedata.normalize('NFC', os.path.basename(f))
        if name.startswith('crciv-magazine-'):
            continue
        m = re.search(r'(\d{4})\s*년\s*(\d{1,2})\s*월\s*(\d+)\s*호', name)
        if not m:
            print('이름에서 연·월·호를 찾지 못해 건너뜀:', name)
            continue
        y, mo, no = m.groups()
        new = os.path.join(NL, f'crciv-magazine-{int(no):03d}-{y}-{int(mo):02d}.pdf')
        if os.path.exists(new):
            print('같은 호가 이미 있어 건너뜀:', name)
            continue
        os.rename(f, new)
        print('이름 변경:', name, '->', os.path.basename(new))


def parse_toc(page_text):
    """표지 목차를 [{'title':..., 'items':[...]}] 로 나눈다."""
    t = page_text[page_text.find('1.'):] if '1.' in page_text else page_text
    t = re.split(r'\n\s*\d{4}\s*년\s*\d{1,2}\s*월', t)[0]
    secs, cur = [], None
    for line in (l.strip() for l in t.split('\n')):
        if not line or line in ('•', '✓'):
            continue
        m = re.match(r'^(\d)\.\s*(.+)', line)
        if m:
            cur = {'title': re.sub(r'\s+', ' ', m.group(2)), 'items': []}
            secs.append(cur)
        elif cur is not None:
            cur['items'].append(re.sub(r'\s+', ' ', line.lstrip('✓').strip()))
    return secs


def build():
    os.makedirs(COVERS, exist_ok=True)
    # 기존 항목의 번역(topic_en 등) 같은 수작업 필드를 보존한다
    previous = {}
    if os.path.exists(OUT):
        try:
            with open(OUT, encoding='utf-8') as fh:
                previous = {it['issue']: it for it in json.load(fh).get('items', [])}
        except Exception as e:
            print('기존 newsletter_data.json을 읽지 못했습니다:', e)
    items = []
    for f in sorted(glob.glob(os.path.join(NL, 'crciv-magazine-*.pdf')), reverse=True):
        no, y, mo = re.search(r'-(\d{3})-(\d{4})-(\d{2})\.pdf$', f).groups()
        doc = pymupdf.open(f)
        cover = os.path.join(COVERS, f'crciv-magazine-{no}.jpg')
        if not os.path.exists(cover):
            s = 560 / doc[0].rect.width
            doc[0].get_pixmap(matrix=pymupdf.Matrix(s, s)).save(cover, jpg_quality=82)
        secs = parse_toc(doc[0].get_text())
        topic = secs[0]['items'][0] if secs and secs[0]['items'] else ''
        items.append({
            'issue': int(no), 'year': int(y), 'month': int(mo),
            'title': f'CRCIV MAGAZINE {int(no)}호', 'topic': topic, 'sections': secs,
            'pages': len(doc),
            'file': os.path.relpath(f, ROOT), 'cover': os.path.relpath(cover, ROOT),
            'sizeKB': os.path.getsize(f) // 1024,
        })
        for k, v in previous.get(int(no), {}).items():
            items[-1].setdefault(k, v)
        # 영어 번역(newsletter/en/NNN.json)이 있으면 카드용 제목·목차를 가져온다
        en_path = os.path.join(NL, 'en', f'{no}.json')
        if os.path.exists(en_path):
            with open(en_path, encoding='utf-8') as fh:
                en = json.load(fh)
            items[-1]['topic_en'] = en.get('topic_en', '')
            items[-1]['sections_en'] = en.get('sections_en', [])
            items[-1]['english'] = os.path.relpath(en_path, ROOT)
    with open(OUT, 'w', encoding='utf-8') as fh:
        json.dump({'items': items}, fh, ensure_ascii=False, indent=2)
    print(f'{len(items)}개 호를 newsletter_data.json 에 기록')


if __name__ == '__main__':
    rename_new_files()
    build()
