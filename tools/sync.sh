#!/bin/bash
# 홈페이지 데이터 한 번에 갱신: 엑셀(과제·논문) → JSON/JS, 뉴스레터 PDF → 목록, 마지막으로 점검
set -e
cd "$(dirname "$0")/.."
echo "== 1. 엑셀 → 과제·논문 데이터"
python3 tools/excel_to_json.py
echo "== 2. 뉴스레터 PDF → newsletter_data.json"
if python3 -c "import pymupdf" 2>/dev/null; then
  python3 tools/newsletter_sync.py
else
  echo "pymupdf가 없어 건너뜀 (설치: python3 -m pip install pymupdf)"
fi
echo "== 3. sitemap·RSS·블로그 공유 페이지"
python3 tools/build_seo.py
echo "== 4. 데이터 점검"
python3 tools/validate.py
