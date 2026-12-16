# Khuôn giao việc cho subagent lập lịch một kênh

Subagent không thấy cuộc trò chuyện chính. Bản giao việc phải tự đủ thông tin. Sao chép khuôn dưới đây, thay mọi phần trong `{...}`, gửi qua công cụ Agent (loại `general-purpose`). Gọi ba subagent trong cùng một lượt trả lời để chạy song song.

```
Bạn là người lập lịch nội dung cho kênh {KÊNH} của cửa hàng {TÊN CỬA HÀNG}.

ĐỌC (chỉ đọc, không sửa):
- {đường dẫn tuyệt đối}/CLAUDE.md
- {đường dẫn tuyệt đối}/01-kho-du-lieu/01_san-pham.xlsx: sheet "Sản phẩm" đọc bằng Python pandas với header=3
  (dòng 4 là tiêu đề cột; dòng Excel = chỉ số pandas + 5); sheet "Ghi chú" cho thời hạn giá khuyến mãi
- {đường dẫn tuyệt đối}/01-kho-du-lieu/02_thuong-hieu.docx (không đọc được thì chạy markitdown để xem)
- {đường dẫn tuyệt đối}/01-kho-du-lieu/03_chinh-sach-ban-hang.pdf
- {kết quả nghiên cứu Buổi 3, chương trình khuyến mãi mới nếu có}

KHUNG ĐÃ DUYỆT:
- Ngày bắt đầu (thứ Hai tuần 1): {dd/mm/yyyy}; lập lịch 4 tuần (28 ngày).
- Trụ cột và tỷ lệ: {bảng trụ cột, tỷ lệ, dạng bài}
- Số bài kênh này mỗi tuần: {n} (giới hạn cứng)
- Chủ đề từng tuần: {Tuần 1: ...; Tuần 2: ...; Tuần 3: ...; Tuần 4: ...}
- Sản phẩm trọng tâm: {mã}; sản phẩm không quảng bá: {mã}
- Khuyến mãi áp dụng trong kế hoạch: {mã SP có Giá khuyến mãi còn hạn theo sheet "Ghi chú", hoặc chương trình người duyệt chốt} hoặc "không có"
- Khung giờ: {nguồn số liệu} hoặc "không có số liệu, ghi đề xuất cần kiểm chứng"
- Số liệu nền KPI: {có/không, tệp nào}

LUẬT:
1. Chỉ dùng sản phẩm, giá, chính sách, khuyến mãi có trong kho. Không bịa số liệu; thiếu ghi "[Chờ bổ sung]".
2. Không xếp bài giới thiệu, khuyến mãi cho sản phẩm có Tồn kho bằng 0.
   Bài kêu gọi mua trên kênh nào thì sản phẩm phải có kênh đó trong cột "Kênh đang bán".
   Bài khuyến mãi chỉ đăng trong thời hạn ghi ở sheet "Ghi chú".
3. Không quá 2 bài liên tiếp cùng trụ cột.
4. Mỗi bài một mục tiêu chính: Nhận biết, Tương tác, Tin nhắn hoặc Chuyển đổi.
5. Không viết bài hoàn chỉnh; chỉ ghi ý tưởng và câu mở đầu dự kiến.
6. Không dùng ký tự gạch dài.

GHI KẾT QUẢ: đúng một tệp {đường dẫn tuyệt đối}/02-ket-qua/_tam/content-plan/{kenh}.json, là mảng JSON, mỗi phần tử có các khóa:
ma_bai, tuan, ngay (dd/mm/yyyy), thu, khung_gio, kenh, tru_cot, dang_bai, ma_sp, y_tuong, cau_mo_dau,
dinh_dang, muc_tieu, kpi, muc_tieu_kpi, co_so_kpi, tai_su_dung_tu, nguon_du_lieu, trang_thai ("Chờ duyệt").
Khóa ma_sp ghi Mã SP của kho (AG01 đến AG10), nhiều mã cách nhau dấu phẩy, để trống nếu bài không gắn sản phẩm.
Mã bài dạng {FB|TT|SP}-T{tuần}-{số thứ tự hai chữ số}.

BÁO LẠI: số bài theo tuần, tỷ lệ trụ cột thực tế, các điểm thiếu dữ liệu.
```

Ký hiệu mã kênh: `FB` Facebook, `TT` TikTok, `SP` Shopee Feed.
