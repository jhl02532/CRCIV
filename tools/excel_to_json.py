import os
import zipfile
import xml.etree.ElementTree as ET
import json
import re
import urllib.request
import urllib.parse
import datetime
import unicodedata

# 저장소 최상위 폴더에서 실행되도록 고정
os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

# Helper to read xlsx row-by-row without external libraries
def read_xlsx_rows(filename):
    rows = []
    try:
        with zipfile.ZipFile(filename, 'r') as zip_ref:
            # 1. Load shared strings
            shared_strings = []
            try:
                with zip_ref.open('xl/sharedStrings.xml') as f:
                    tree = ET.parse(f)
                    root = tree.getroot()
                    ns = {'ns': 'http://schemas.openxmlformats.org/spreadsheetml/2006/main'}
                    for si in root.findall('ns:si', ns):
                        t = si.find('ns:t', ns)
                        if t is not None:
                            shared_strings.append(t.text or '')
                        else:
                            # Rich text runs
                            r_texts = []
                            for r in si.findall('ns:r', ns):
                                rt = r.find('ns:t', ns)
                                if rt is not None and rt.text:
                                    r_texts.append(rt.text)
                            shared_strings.append(''.join(r_texts))
            except KeyError:
                pass # No shared strings found
            
            # 2. Parse sheet1.xml
            with zip_ref.open('xl/worksheets/sheet1.xml') as f:
                tree = ET.parse(f)
                root = tree.getroot()
                ns = {'ns': 'http://schemas.openxmlformats.org/spreadsheetml/2006/main'}
                
                sheetData = root.find('ns:sheetData', ns)
                for row in sheetData.findall('ns:row', ns):
                    row_cells = {}
                    for c in row.findall('ns:c', ns):
                        cell_ref = c.get('r') # e.g. "A1", "B2"
                        col_letter = ''.join([char for char in cell_ref if char.isalpha()])
                        t = c.get('t')
                        v_elem = c.find('ns:v', ns)
                        val = None
                        if v_elem is not None:
                            val = v_elem.text
                            if t == 's' and val is not None:
                                idx = int(val)
                                val = shared_strings[idx] if idx < len(shared_strings) else ''
                        row_cells[col_letter] = val
                    rows.append(row_cells)
    except Exception as e:
        print(f"Error reading Excel file {filename}: {e}")
    return rows

# Convert Excel serial date to YYYY-MM-DD
def parse_excel_date(serial_val):
    if not serial_val:
        return ""
    try:
        serial_int = int(float(serial_val))
        # Excel date offset (Excel leap year bug included)
        base_date = datetime.date(1899, 12, 30)
        delta = datetime.timedelta(days=serial_int)
        parsed_date = base_date + delta
        return parsed_date.strftime("%Y-%m-%d")
    except ValueError:
        return str(serial_val)

CRCIV_SINCE = 2020  # 교육부 대학중점연구소 지정 연도: 이 해부터 나온 논문만 연구소(CRCIV) 논문으로 본다

# Query Crossref API to retrieve detailed paper metadata by title
def fetch_paper_metadata(title):
    print(f"Querying Crossref for: '{title[:60]}...'")
    try:
        # Clean query title for Crossref
        cleaned_title = re.sub(r'\s+', ' ', title).strip()
        url = f"https://api.crossref.org/works?query.bibliographic={urllib.parse.quote(cleaned_title)}&rows=5"
        headers = {'User-Agent': 'CRCIV-Portal-Sync/1.0'}
        # macOS python.org 파이썬은 인증서 문제로 urllib 요청이 실패하는 경우가 있어 curl을 사용합니다.
        import subprocess
        raw = subprocess.run(["curl", "-s", "-m", "25", "-A", headers['User-Agent'], url],
                             capture_output=True, text=True).stdout
        if True:
            data = json.loads(raw)
            items = data.get('message', {}).get('items', [])
            # 제목 유사도 0.9 이상인 학술지 논문만 채택 (엉뚱한 논문 DOI가 붙는 것 방지)
            import difflib
            orig_clean = re.sub(r'[^a-zA-Z0-9]', '', title).lower()
            best, best_score = None, 0
            for it in items:
                if it.get('type') != 'journal-article':
                    continue
                ft = re.sub(r'[^a-zA-Z0-9]', '', (it.get('title') or [''])[0]).lower()
                score = difflib.SequenceMatcher(None, orig_clean, ft).ratio()
                if score > best_score:
                    best, best_score = it, score
            if best is not None and best_score >= 0.9:
                item = best
                fetched_title = title.strip()
                
                # Retrieve Authors
                authors_list = []
                for author in item.get('author', []):
                    given = author.get('given', '')
                    family = author.get('family', '')
                    authors_list.append(f"{family}, {given[0]}." if given else family)
                if len(authors_list) > 1:
                    authors = ", ".join(authors_list[:-1]) + ", & " + authors_list[-1]
                else:
                    authors = "".join(authors_list)
                
                # Retrieve Venue / Journal
                venue = item.get('container-title', [''])[0]
                
                # Retrieve DOI
                doi = item.get('DOI', '#')
                
                # Retrieve Year
                year = None
                for date_key in ['published-print', 'published-online', 'created']:
                    date_parts = item.get(date_key, {}).get('date-parts', [[None]])[0]
                    if date_parts[0]:
                        year = int(date_parts[0])
                        break
                
                date_str = ""
                for date_key in ['published-online', 'published-print', 'issued']:
                    dp = item.get(date_key, {}).get('date-parts', [[None]])[0]
                    if dp and dp[0]:
                        date_str = "-".join(f"{v:02d}" if i else str(v) for i, v in enumerate(dp))
                        break
                return {
                    "title": fetched_title,
                    "authors": authors,
                    "year": year or 2026,
                    "date": date_str or str(year or 2026),
                    "venue": venue,
                    "doi": doi,
                    # 연구소 실적 목록에서 온 논문은 CRCIV 탭에만 넣고, 연구실(SNBL) 논문이면 직접 "SNBL"을 추가합니다.
                    "labs": ["CRCIV"],
                    "category": "Collaborative"
                }
    except Exception as e:
        print(f"Failed to fetch metadata for '{title[:40]}': {e}")
    return None

# 과제 목록 정리 규칙
# - 연구소 운영비 행(예: 국가_매개체감염병연구소_연구소지원사업, 국가연구개발사업-매개체감염병연구소)은 과제가 아니므로 뺀다
# - 같은 과제가 연차별로 여러 행이면 한 건으로 합치고, 기간은 첫 연차 시작일~마지막 연차 종료일로 잇는다
# - 제목 앞의 관리용 꼬리표([e-나라도움], [연구,072], [일반연구])와 끝의 (AROMI)는 화면에 싣지 않는다
PROJECT_EXCLUDE = re.compile(r'_연구소지원사업$|^국가연구개발사업-')

PI_EN = {'권형욱': 'Hyung Wook Kwon', '이명렬': 'Myung-Lyeol Lee', '배양섭': 'Yang-Seop Bae', '최병조': 'Byung-Cho Choi'}

def _project_key(title):
    t = re.sub(r'^\s*(\[[^\]]*\]\s*)+', '', str(title or ''))
    t = re.sub(r'\s*\(AROMI\)\s*$', '', t)
    return re.sub(r'\s+', ' ', t).strip()

def merge_projects(items):
    groups = {}
    for it in items:
        if PROJECT_EXCLUDE.search(it.get('title', '').strip()):
            continue
        groups.setdefault(_project_key(it['title']), []).append(it)
    merged = []
    for key, rows in groups.items():
        rows.sort(key=lambda r: r.get('period', ''))
        base = dict(rows[0])  # 첫 연차의 기관·사업 구분을 대표로 쓴다
        # 연구책임자: 엑셀 A열에는 실무 담당자(김현지·이명렬·배양섭 등)가 적힌 연차가 섞여 있다.
        base['pi'] = '권형욱'  # 사이트의 모든 과제는 권형욱 교수 책임 과제로 싣는다(사용자 확인, 2026-12-23)
        base['pi_en'] = PI_EN.get(base['pi'], base.get('pi_en'))
        base['title'] = key.replace('말라리라', '말라리아')  # 엑셀 원본 오타
        starts = [r['period'].split('~')[0].strip() for r in rows if '~' in r.get('period', '')]
        ends = [r['period'].split('~')[1].strip() for r in rows if '~' in r.get('period', '')]
        if starts and ends:
            base['period'] = f"{min(starts)}~{max(ends)}"
        for r in rows:  # 번역은 어느 연차에 있든 가져온다
            for k in ('title_en', 'agency_en', 'category_en', 'pi_en'):
                if r.get(k) and not base.get(k):
                    base[k] = r[k]
        if base.get('title_en'):
            base['title_en'] = _project_key(base['title_en'])
        if len(rows) > 1:
            base['years'] = len(rows)
        merged.append(base)
    return merged

def process_projects():
    print("Processing Research Projects...")
    excel_file = "과제수행이력.xlsx"
    output_file = "projects_data.json"
    
    if not os.path.exists(excel_file):
        print(f"Error: {excel_file} not found!")
        return

    rows = read_xlsx_rows(excel_file)
    projects = []

    # 기존 JSON에서 엑셀에 없는 필드(title_en 등 수작업 번역)를 보존하기 위해 읽어 둔다
    existing = {}
    if os.path.exists(output_file):
        try:
            with open(output_file, encoding='utf-8') as f:
                for it in json.load(f).get('items', []):
                    existing[(it.get('title', '').strip(), it.get('period', '').strip())] = it
                    existing.setdefault(_project_key(it.get('title', '')), it)
        except Exception as e:
            print("기존 projects_data.json을 읽지 못했습니다:", e)
    
    for row in rows:
        pi = row.get('A')
        agency = row.get('B') or row.get('C') # fallbacks
        category = row.get('D')
        title = row.get('F')
        period = row.get('G')
        
        # Validation checks
        if not title or title == "과제명" or title.startswith("[연구"):
            if title and "[연구" in title:
                pass
            else:
                continue # Skip header/garbage row
        
        # 학생인건비 행은 과제가 아니라 인건비 집행 내역이므로 제외
        if str(title).strip().startswith("학생인건비"):
            continue

        item = {
            "pi": str(pi or "권형욱").strip(),
            "agency": str(agency or "인천대학교").strip(),
            "category": str(category or "기타 R&D").strip(),
            "title": str(title).strip(),
            "period": str(period or "").strip(),
        }
        # 과제별 금액(엑셀 H열)은 공개 사이트에 싣지 않는다
        prev = existing.get((item["title"], item["period"])) or existing.get(_project_key(item["title"]))
        if prev:
            for k, v in prev.items():
                if k in ('title_en', 'agency_en', 'category_en', 'pi_en'):
                    item.setdefault(k, v)  # 번역 등 수작업 필드 유지
        projects.append(item)

    projects = merge_projects(projects)
        
    # Write as JSON structure
    with open(output_file, 'w', encoding='utf-8') as f:
        json.dump({"items": projects}, f, ensure_ascii=False, indent=2)
    print(f"Successfully wrote {len(projects)} projects to {output_file}")

def process_publications():
    print("Processing Research Publications...")
    # 가장 최근에 내려받은 연구논문_*.xlsx 를 쓴다 (macOS 한글 파일명 정규화 차이를 피하려고 NFC로 비교)
    candidates = sorted(f for f in os.listdir('.')
                        if unicodedata.normalize('NFC', f).startswith('연구논문_') and f.endswith('.xlsx'))
    excel_file = candidates[-1] if candidates else "연구논문_*.xlsx"
    print("논문 엑셀:", unicodedata.normalize('NFC', excel_file))
    js_file = "assets/js/publications_data.js"
    
    if not os.path.exists(excel_file):
        print(f"Error: {excel_file} not found!")
        return

    # 1. Load Existing Publications Data to prevent wiping out custom curation details
    existing_pubs = []
    if os.path.exists(js_file):
        try:
            with open(js_file, 'r', encoding='utf-8') as f:
                content = f.read().strip()
                if content.startswith("const publicationsData ="):
                    js_json = content[len("const publicationsData ="):].strip()
                    if js_json.endswith(";"):
                        js_json = js_json[:-1].strip()
                    existing_pubs = json.loads(js_json)
                    print(f"Loaded {len(existing_pubs)} existing publications from {js_file}")
        except Exception as e:
            print("Failed to load existing publications list. Creating new database. Error:", e)

    # Index existing by normalized title to check duplicates
    def normalize_title(t):
        return re.sub(r'[^a-z0-9]', '', t.lower()) if t else ""
        
    existing_index = {normalize_title(p.get("title")): p for p in existing_pubs}

    # 2. Read new sheet rows
    rows = read_xlsx_rows(excel_file)
    updated_pubs = list(existing_pubs)
    
    for row in rows:
        date_val = row.get('A')
        title = row.get('B')
        
        if not title or title == "논문명" or title.strip() == "":
            continue # skip header or empty rows
            
        norm_title = normalize_title(title)
        if norm_title in existing_index:
            # Already exists, do not duplicate
            continue
            
        # Fetch year from excel date value
        excel_year = 2026
        try:
            parsed_date = parse_excel_date(date_val)
            if parsed_date and "-" in parsed_date:
                excel_year = int(parsed_date.split("-")[0])
        except Exception:
            pass

        # 연구소 논문은 대학중점연구소 지정(2020년) 이후 논문만 싣는다
        if excel_year < CRCIV_SINCE:
            continue

        # Call Crossref to build metadata
        meta = fetch_paper_metadata(title)
        if meta and int(meta.get('year') or 0) < CRCIV_SINCE:
            continue
        if meta:
            updated_pubs.append(meta)
        else:
            # Fallback metadata if API fails or no match found
            fallback = {
                "title": title.strip(),
                "authors": "",
                "year": excel_year,
                "date": parse_excel_date(date_val) or str(excel_year),
                "venue": "",
                "doi": "#",
                "labs": ["CRCIV"],
                "category": "Collaborative"
            }
            updated_pubs.append(fallback)
            
    # Sort updated list by year descending, then title
    updated_pubs.sort(key=lambda x: (int(x.get("year", 0)), str(x.get("date", "")) if str(x.get("date", "")).startswith(str(x.get("year", ""))) else ""), reverse=True)

    # 3. Write JS File
    js_content = "const publicationsData = " + json.dumps(updated_pubs, ensure_ascii=False, indent=4) + ";\n"
    with open(js_file, 'w', encoding='utf-8') as f:
        f.write(js_content)
        
    print(f"Successfully processed and wrote {len(updated_pubs)} publications to {js_file}")

if __name__ == "__main__":
    process_projects()
    process_publications()
    print("Data parsing and sync completed successfully!")
