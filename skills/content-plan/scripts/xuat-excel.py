"""Chuyển tệp JSON kế hoạch nội dung (cấu trúc templates/ke-hoach-mau.json) thành Excel 5 sheet.

Cách dùng:
    python xuat-excel.py <ke-hoach-gop.json> <dau-ra.xlsx> [01_san-pham.xlsx]

Tham số thứ ba (tùy chọn): tệp danh mục sản phẩm. Khi có, script đọc sheet "Sản phẩm"
(dòng tiêu đề là dòng 4, header=3) và dừng nếu lịch có Mã SP không tồn tại
hoặc Mã SP có Tồn kho bằng 0.

Không ghi đè tệp đã có: nếu tệp đích tồn tại, script dừng và báo lỗi.
"""
import json
import sys
from collections import Counter
from pathlib import Path

from openpyxl import Workbook
from openpyxl.styles import Alignment, Font, PatternFill
from openpyxl.utils import get_column_letter

COT_LICH = [
    ("ma_bai", "Mã bài", 11), ("tuan", "Tuần", 6), ("ngay", "Ngày", 12), ("thu", "Thứ", 10),
    ("khung_gio", "Khung giờ", 18), ("kenh", "Kênh", 12), ("tru_cot", "Trụ cột", 24),
    ("dang_bai", "Dạng bài", 18), ("ma_sp", "Mã SP", 10), ("y_tuong", "Chủ đề, ý tưởng", 42),
    ("cau_mo_dau", "Câu mở đầu dự kiến", 40), ("dinh_dang", "Định dạng", 16), ("muc_tieu", "Mục tiêu", 12),
    ("kpi", "KPI", 24), ("muc_tieu_kpi", "Mục tiêu KPI", 16), ("co_so_kpi", "Cơ sở KPI", 28),
    ("tai_su_dung_tu", "Tái sử dụng từ", 14), ("nguon_du_lieu", "Nguồn dữ liệu", 30),
    ("trang_thai", "Trạng thái", 12),
]
NHAN_TONG_QUAN = {
    "cua_hang": "Cửa hàng", "ngay_bat_dau": "Ngày bắt đầu", "muc_tieu_thang": "Mục tiêu tháng",
    "kenh": "Kênh", "nang_luc_moi_tuan": "Năng lực mỗi tuần", "nguoi_duyet": "Người duyệt",
    "trang_thai": "Trạng thái", "ghi_chu_can_lich": "Điều chỉnh khi cân lịch",
}
NEN_TIEU_DE = PatternFill("solid", fgColor="0B2349")
CHU_TIEU_DE = Font(bold=True, color="FFFFFF")
GOI_DONG = Alignment(wrap_text=True, vertical="top")


def tieu_de(ws, nhan, rong):
    for i, (ten, w) in enumerate(zip(nhan, rong), start=1):
        o = ws.cell(row=1, column=i, value=ten)
        o.fill, o.font, o.alignment = NEN_TIEU_DE, CHU_TIEU_DE, GOI_DONG
        ws.column_dimensions[get_column_letter(i)].width = w
    ws.freeze_panes = "A2"


def doi_chieu_kho(lich, tep_sp):
    """Đối chiếu Mã SP trong lịch với sheet "Sản phẩm" của kho."""
    import pandas as pd

    df = pd.read_excel(tep_sp, sheet_name="Sản phẩm", header=3, dtype={"Mã SP": str})
    df = df[df["Mã SP"].notna()]
    ton = dict(zip(df["Mã SP"].str.strip(), df["Tồn kho"]))
    loi = []
    for b in lich:
        for ma in [m.strip() for m in str(b.get("ma_sp", "")).split(",") if m.strip()]:
            if ma not in ton:
                loi.append(f"{b.get('ma_bai')}: Mã SP {ma} không có trong sheet Sản phẩm")
            elif ton[ma] == 0:
                loi.append(f"{b.get('ma_bai')}: Mã SP {ma} có Tồn kho bằng 0")
    if loi:
        sys.exit("Lịch không khớp kho:\n" + "\n".join(loi))
    print(f"Đã đối chiếu Mã SP với {tep_sp}: khớp.")


def main():
    if len(sys.argv) not in (3, 4):
        sys.exit("Cách dùng: python xuat-excel.py <ke-hoach-gop.json> <dau-ra.xlsx> [01_san-pham.xlsx]")
    nguon, dich = Path(sys.argv[1]), Path(sys.argv[2])
    if dich.exists():
        sys.exit(f"Tệp đích đã tồn tại, không ghi đè: {dich}")
    du_lieu = json.loads(nguon.read_text(encoding="utf-8"))
    lich = du_lieu.get("lich", [])
    if not lich:
        sys.exit("JSON không có bài nào trong khóa 'lich'.")

    ma = [b.get("ma_bai") for b in lich]
    trung = [m for m, n in Counter(ma).items() if n > 1]
    if trung:
        sys.exit(f"Mã bài bị trùng: {', '.join(map(str, trung))}")
    thieu_ngay = [b.get("ma_bai") for b in lich if not b.get("ngay")]
    if thieu_ngay:
        sys.exit(f"Bài thiếu ngày: {', '.join(map(str, thieu_ngay))}")

    if len(sys.argv) == 4:
        doi_chieu_kho(lich, Path(sys.argv[3]))

    wb = Workbook()

    ws = wb.active
    ws.title = "Tổng quan"
    tieu_de(ws, ["Mục", "Nội dung"], [26, 80])
    for k, v in du_lieu.get("tong_quan", {}).items():
        ws.append([NHAN_TONG_QUAN.get(k, k), v])
    ws.append(["Tổng số bài", len(lich)])
    for kenh, n in sorted(Counter(b.get("kenh", "") for b in lich).items()):
        ws.append([f"Số bài {kenh}", n])
    for hang in ws.iter_rows(min_row=2):
        for o in hang:
            o.alignment = GOI_DONG

    ws = wb.create_sheet("Lịch 4 tuần")
    tieu_de(ws, [c[1] for c in COT_LICH], [c[2] for c in COT_LICH])
    for b in sorted(lich, key=lambda x: (x.get("tuan", 0), x.get("ngay", "")[6:], x.get("ngay", "")[3:5], x.get("ngay", "")[:2], x.get("kenh", ""))):
        ws.append([b.get(k, "") for k, _, _ in COT_LICH])
    for hang in ws.iter_rows(min_row=2):
        for o in hang:
            o.alignment = GOI_DONG

    ws = wb.create_sheet("Trụ cột")
    tieu_de(ws, ["Trụ cột", "Mục đích", "Dạng bài", "Tỷ lệ kế hoạch", "Số bài thực tế", "Tỷ lệ thực tế"], [30, 44, 10, 14, 14, 14])
    dem = Counter(b.get("tru_cot", "") for b in lich)
    for t in du_lieu.get("tru_cot", []):
        n = dem.get(t.get("ten", ""), 0)
        ws.append([t.get("ten", ""), t.get("muc_dich", ""), t.get("dang_bai", ""), t.get("ty_le_ke_hoach", ""), n, f"{n / len(lich):.0%}"])

    ws = wb.create_sheet("KPI")
    tieu_de(ws, ["Mã bài", "Kênh", "Mục tiêu", "KPI", "Mục tiêu KPI", "Cơ sở KPI", "Kết quả thực tế"], [11, 12, 12, 28, 16, 36, 16])
    for b in lich:
        ws.append([b.get("ma_bai", ""), b.get("kenh", ""), b.get("muc_tieu", ""), b.get("kpi", ""), b.get("muc_tieu_kpi", ""), b.get("co_so_kpi", ""), ""])

    ws = wb.create_sheet("Câu hỏi mở")
    tieu_de(ws, ["STT", "Câu hỏi cần người dùng xác nhận", "Trả lời"], [6, 80, 40])
    for i, c in enumerate(du_lieu.get("cau_hoi_mo", []), start=1):
        ws.append([i, c, ""])

    dich.parent.mkdir(parents=True, exist_ok=True)
    wb.save(dich)
    print(f"Đã xuất {len(lich)} bài vào {dich.resolve()}")


if __name__ == "__main__":
    main()
