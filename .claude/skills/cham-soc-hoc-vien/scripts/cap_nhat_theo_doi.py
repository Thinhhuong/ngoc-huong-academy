"""Cập nhật tab 'Theo dõi nộp bài' trong file theo dõi bài tập (.xlsx) mà KHÔNG làm hỏng công thức,
định dạng, validation (sửa trực tiếp XML thay vì lưu lại bằng openpyxl).

Dùng:
  python3 -I cap_nhat_theo_doi.py <goc.xlsx> <cap_nhat.json> <moi.xlsx>

cap_nhat.json: danh sách
  [{"hoc_vien": "Thùy Trang", "ma_bai": "B1.3",
    "thoi_gian": "2026-12-08 23:30",          # tuỳ chọn -> cột G
    "link": "https://drive.google.com/...",     # tuỳ chọn -> cột H
    "diem": 4,                                  # tuỳ chọn -> cột K
    "nhan_xet": "..."}]                         # tuỳ chọn -> cột L
Dòng được tìm theo cột B (Học viên) + cột C (Mã bài). Không tìm thấy -> báo lỗi, không ghi gì.
"""
import sys, json, re, zipfile, html, datetime, shutil, os, tempfile
import openpyxl

SHEET = 'Theo dõi nộp bài'
COLS = {'thoi_gian': 'G', 'link': 'H', 'diem': 'K', 'nhan_xet': 'L'}

def serial(s):
    d = datetime.datetime.strptime(s.strip(), '%Y-%m-%d %H:%M' if ':' in s else '%Y-%m-%d')
    return (d - datetime.datetime(1899, 12, 30)).total_seconds() / 86400

def main(src, upd, dst):
    updates = json.load(open(upd, encoding='utf-8'))
    wb = openpyxl.load_workbook(src)
    ws = wb[SHEET]
    rows = {}
    for r in range(5, ws.max_row + 1):
        b, c = ws.cell(r, 2).value, ws.cell(r, 3).value
        if b and c: rows[(str(b).strip(), str(c).strip())] = r
    # tìm file XML của sheet
    z = zipfile.ZipFile(src)
    wbx = z.read('xl/workbook.xml').decode()
    rid = re.search(r'<sheet [^>]*name="%s"[^>]*r:id="([^"]+)"' % re.escape(html.escape(SHEET, quote=True)), wbx) or \
          re.search(r'<sheet [^>]*name="%s"[^>]*r:id="([^"]+)"' % re.escape(SHEET), wbx)
    rels = z.read('xl/_rels/workbook.xml.rels').decode()
    target = re.search(r'Id="%s"[^>]*Target="([^"]+)"' % rid.group(1), rels).group(1).lstrip('/')
    path = target if target.startswith('xl/') else 'xl/' + target
    s = z.read(path).decode('utf-8')

    def setcell(ref, inner, typ=None, style=None):
        nonlocal s
        m = re.search(r'<c r="%s"([^>]*?)(/>|>.*?</c>)' % ref, s)
        if not m: raise SystemExit('Không thấy ô %s trong XML (ô chưa từng được định dạng)' % ref)
        st = re.search(r's="(\d+)"', m.group(1))
        st = style or (st.group(1) if st else None)
        a = ' r="%s"' % ref + (' s="%s"' % st if st else '') + (' t="%s"' % typ if typ else '')
        s = s[:m.start()] + '<c%s>%s</c>' % (a, inner) + s[m.end():]

    missing = [u for u in updates if (u['hoc_vien'], u['ma_bai']) not in rows]
    if missing: raise SystemExit('Không tìm thấy dòng cho: %s' % missing)
    for u in updates:
        r = rows[(u['hoc_vien'], u['ma_bai'])]
        if u.get('thoi_gian'): setcell('G%d' % r, '<v>%r</v>' % serial(u['thoi_gian']))
        if u.get('link'): setcell('H%d' % r, '<is><t>%s</t></is>' % html.escape(u['link']), 'inlineStr')
        if u.get('diem') is not None: setcell('K%d' % r, '<v>%s</v>' % u['diem'])
        if u.get('nhan_xet'): setcell('L%d' % r, '<is><t>%s</t></is>' % html.escape(u['nhan_xet']), 'inlineStr')
        print('Cập nhật dòng', r, u['hoc_vien'], u['ma_bai'])
    # ép tính lại công thức khi mở
    wbx2 = re.sub(r'<calcPr([^>]*?)/>', lambda m: '<calcPr%s fullCalcOnLoad="1"/>' % m.group(1).replace(' fullCalcOnLoad="1"', ''), wbx)
    with zipfile.ZipFile(dst, 'w', zipfile.ZIP_DEFLATED) as out:
        for it in z.infolist():
            data = z.read(it.filename)
            if it.filename == path: data = s.encode('utf-8')
            elif it.filename == 'xl/workbook.xml': data = wbx2.encode('utf-8')
            out.writestr(it, data)
    print('Đã ghi', dst)

if __name__ == '__main__':
    main(*sys.argv[1:4])
