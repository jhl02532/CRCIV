#!/usr/bin/env python3
"""
블로그 글 대표 이미지(1200x630)를 만듭니다. 목록 카드와 공유 미리보기에 함께 쓰입니다.

    python3 tools/blog_cover.py <slug>              # _blog/drafts/<slug>.json 의 제목·분류로 생성
    python3 tools/blog_cover.py <slug> --out PATH   # 저장 위치 지정(기본: _blog/drafts/<slug>.jpg)

한글 글꼴이 필요합니다(macOS 기본 글꼴 또는 Noto Sans CJK). Pillow 필요.
"""
import json
import math
import os
import random
import re
import sys

from PIL import Image, ImageDraw, ImageFont

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
W, H = 1200, 630

# 분류별 색: (배경 시작, 배경 끝, 강조색)
PALETTE = {
    '모기·매개체': ((15, 23, 42), (12, 74, 110), (56, 189, 248)),
    '꿀벌': ((28, 25, 23), (120, 53, 15), (251, 191, 36)),
    'AI·센서': ((17, 24, 39), (49, 46, 129), (129, 140, 248)),
    '감염병 칼럼': ((24, 24, 27), (127, 29, 29), (248, 113, 113)),
    '연구소 소식': ((15, 23, 42), (6, 78, 59), (52, 211, 153)),
    '연구 동향': ((23, 23, 23), (63, 63, 70), (226, 232, 240)),
}
DEFAULT = PALETTE['모기·매개체']

FONT_CANDIDATES = [
    ('/System/Library/Fonts/AppleSDGothicNeo.ttc', {'bold': 6, 'regular': 0}),
    ('/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc', {'bold': 1, 'regular': 1}),
    ('/usr/share/fonts/noto-cjk/NotoSansCJK-Bold.ttc', {'bold': 1, 'regular': 1}),
]


def font(size, weight='bold'):
    for path, idx in FONT_CANDIDATES:
        if os.path.exists(path):
            return ImageFont.truetype(path, size, index=idx[weight])
    raise SystemExit('한글 글꼴을 찾지 못했습니다. macOS에서 실행하거나 Noto Sans CJK를 설치하세요.')


def wrap(draw, text, fnt, width):
    """한국어는 어절 단위로, 너무 긴 어절은 글자 단위로 줄바꿈."""
    lines, cur = [], ''
    for word in text.split(' '):
        trial = (cur + ' ' + word).strip()
        if draw.textlength(trial, font=fnt) <= width:
            cur = trial
            continue
        if cur:
            lines.append(cur)
        cur = ''
        for ch in word:
            if draw.textlength(cur + ch, font=fnt) <= width:
                cur += ch
            else:
                lines.append(cur)
                cur = ch
    if cur:
        lines.append(cur)
    return lines


def make_cover(title, category_ko, out_path, seed=0):
    c0, c1, accent = PALETTE.get(category_ko, DEFAULT)
    im = Image.new('RGB', (W, H))
    px = im.load()
    for y in range(H):
        for x in range(W):
            t = x / W * 0.6 + y / H * 0.4
            px[x, y] = tuple(int(c0[i] + (c1[i] - c0[i]) * t) for i in range(3))
    d = ImageDraw.Draw(im, 'RGBA')

    # 오른쪽의 은은한 연결망 무늬(글마다 다르게)
    rnd = random.Random(seed)
    pts = [(rnd.randint(760, 1180), rnd.randint(20, 610)) for _ in range(30)]
    for i, a in enumerate(pts):
        for b in pts[i + 1:]:
            if math.dist(a, b) < 140:
                d.line([a, b], fill=accent + (45,), width=2)
    for p in pts:
        d.ellipse((p[0] - 4, p[1] - 4, p[0] + 4, p[1] + 4), fill=accent + (120,))

    x = 72
    d.rectangle((x, 72, x + 72, 78), fill=accent)
    d.text((x, 96), category_ko or 'CRCIV', font=font(30), fill=accent)

    # 제목: 콜론 앞은 큰 제목, 뒤는 부제
    title = re.sub(r'\*([^*]+)\*', r'\1', title).strip()
    head, _, sub = title.partition(':')
    fh = font(58)
    lines = wrap(d, head.strip(), fh, 760)[:3]
    y = 170
    for line in lines:
        d.text((x, y), line, font=fh, fill=(255, 255, 255))
        y += 74
    if sub.strip():
        fs = font(32, 'regular')
        for line in wrap(d, sub.strip(), fs, 760)[:3]:
            y += 6
            d.text((x, y), line, font=fs, fill=(226, 232, 240))
            y += 40

    d.text((x, H - 74), 'CRCIV', font=font(30), fill=(255, 255, 255))
    d.text((x + d.textlength('CRCIV  ', font=font(30)), H - 70), '인천대학교 매개체감염병연구소',
           font=font(24, 'regular'), fill=(203, 213, 225))

    os.makedirs(os.path.dirname(out_path) or '.', exist_ok=True)
    im.save(out_path, quality=86, optimize=True)
    return out_path


def main():
    if len(sys.argv) < 2:
        raise SystemExit(__doc__)
    slug = sys.argv[1]
    out = os.path.join(ROOT, '_blog', 'drafts', f'{slug}.jpg')
    if '--out' in sys.argv:
        out = sys.argv[sys.argv.index('--out') + 1]
    with open(os.path.join(ROOT, '_blog', 'drafts', f'{slug}.json'), encoding='utf-8') as f:
        meta = json.load(f)
    make_cover(meta['title'], meta.get('category_ko', ''), out, seed=sum(map(ord, slug)))
    print(out)


if __name__ == '__main__':
    main()
