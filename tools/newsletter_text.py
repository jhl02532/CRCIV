#!/usr/bin/env python3
"""
뉴스레터 PDF의 한국어 본문을 쪽별로 출력합니다(/blog-queue가 기사 원문을 읽을 때 사용).

    python3 tools/newsletter_text.py 60      # 60호
pymupdf 필요.
"""
import glob
import os
import re
import sys

import pymupdf

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def main():
    if len(sys.argv) < 2:
        raise SystemExit(__doc__)
    no = int(sys.argv[1])
    files = sorted(glob.glob(os.path.join(ROOT, 'newsletter', f'crciv-magazine-{no:03d}-*.pdf')))
    if not files:
        raise SystemExit(f'{no}호 PDF가 없습니다.')
    doc = pymupdf.open(files[0])
    for i, page in enumerate(doc, 1):
        text = re.sub(r'[ \t]+', ' ', page.get_text())
        # 개인 연락처는 출력하지 않는다
        text = re.sub(r'[\w.+-]+@[\w-]+\.[\w.]+', '[이메일]', text)
        print(f'\n===== {no}호 {i}쪽 =====\n{text.strip()}')


if __name__ == '__main__':
    main()
