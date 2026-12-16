# CLAUDE.md mẫu: dự án cửa hàng trực tuyến

> Tệp mẫu dùng trong lớp "Ứng dụng AI cho Thương mại điện tử và Bán hàng" (CES Global). Học viên chép tệp này vào thư mục gốc của dự án cửa hàng (`AI-TMDT\CLAUDE.md`), thay phần trong dấu `[...]` bằng thông tin của cửa hàng mình. Ví dụ điền sẵn theo cửa hàng mẫu **Gia dụng An Gia** (dữ liệu giả lập do CES Global xây dựng, phát ở Buổi 1).
>
> Nếu đã có `CLAUDE.md` soạn ở Buổi 1, không ghi đè: chuyển bản cũ vào `_backup\` rồi mới chép, hoặc chỉ bổ sung các mục còn thiếu.
>
> Claude Code đọc tệp này ở đầu mỗi phiên làm việc. Mọi Skill trong bộ `skill-tmdt` dựa vào mục 2 (kho dữ liệu) và mục 3 (luật an toàn).

## 1. Thông tin cửa hàng

| Mục | Nội dung |
|---|---|
| Tên cửa hàng | [Gia dụng An Gia] |
| Ngành hàng | [Đồ gia dụng nhà bếp: chảo, nồi, dao thớt, thiết bị điện nhà bếp, hộp bảo quản] |
| Kênh bán | [Shopee, TikTok Shop, Trang Facebook, website riêng] |
| Người duyệt nội dung | [Tên người duyệt bài trước khi đăng] |
| Dữ liệu | [Toàn bộ là dữ liệu giả lập phục vụ học tập] |

## 2. Kho dữ liệu: nguồn sự thật duy nhất

Mọi con số, giá bán, giá khuyến mãi, thông số, chính sách đưa vào nội dung phải lấy từ thư mục `01-kho-du-lieu`. Không có trong kho thì không viết, không ước lượng.

```
AI-TMDT\
├── CLAUDE.md
├── 01-kho-du-lieu\                  dữ liệu gốc, giữ nguyên tên tệp
│   ├── 01_san-pham.xlsx             danh mục sản phẩm
│   ├── 02_thuong-hieu.docx          giới thiệu, khách hàng mục tiêu, giọng văn, xưng hô, màu, từ cấm
│   └── 03_chinh-sach-ban-hang.pdf   giao hàng (mục 1), đổi trả (mục 2), bảo hành (mục 3), thanh toán (mục 4)
├── 02-ket-qua\                      mọi tài liệu AI soạn, chờ người duyệt
└── _backup\                         bản cũ trước khi sửa
```

### 2.1. Tệp `01_san-pham.xlsx`

- Sheet **"Sản phẩm"**: dòng 1 đến 3 là tiêu đề bảng và ghi chú, **dòng 4 là dòng tiêu đề cột**, dữ liệu từ dòng 5 (AG01) đến dòng 14 (AG10).
- Sheet **"Ghi chú"**: ý nghĩa từng cột, thời hạn của giá khuyến mãi.

| Cột | Tên cột | Ý nghĩa (theo sheet "Ghi chú") |
|---|---|---|
| A | Mã SP | Mã nội bộ AG01 đến AG10 |
| B | Tên sản phẩm | Tên hiển thị thống nhất trên mọi kênh |
| C | Nhóm hàng | Chảo; Nồi; Thiết bị điện; Dao, thớt; Hộp bảo quản |
| D | Giá bán (VNĐ) | Giá niêm yết, đã gồm VAT |
| E | Giá khuyến mãi (VNĐ) | Giá đang áp dụng tới hạn ghi ở sheet "Ghi chú"; ô trống là không có khuyến mãi |
| F | Thông số chính | Kích thước, dung tích, công suất, tính năng chính |
| G | Chất liệu | Chất liệu thân, lòng, lớp phủ |
| H | Bảo hành (tháng) | Tính từ ngày nhận hàng; 0 là không bảo hành |
| I | Tồn kho | 0 là tạm hết hàng, không nhận đơn mới |
| J | Kênh đang bán | Kênh sản phẩm đang được đăng bán |
| K | Ảnh | Tên tệp ảnh |

**Cách đọc trong Claude Code** (Python, cần `pandas`, `openpyxl`):

```
python -c "import pandas as pd; df = pd.read_excel('01-kho-du-lieu/01_san-pham.xlsx', sheet_name='Sản phẩm', header=3); df.insert(0, 'Dòng Excel', df.index + 5); print(df.to_string(index=False))"
```

`header=3` nghĩa là lấy dòng 4 làm tiêu đề cột. Cột "Dòng Excel" giúp ghi nguồn đúng dòng. Đọc thêm sheet "Ghi chú" (`sheet_name='Ghi chú', header=None`) khi cần thời hạn khuyến mãi hoặc ý nghĩa cột. Không đọc được Excel thì lưu thêm bản CSV UTF-8 cạnh tệp gốc như hướng dẫn Buổi 1.

### 2.2. Tệp Word và PDF

- `02_thuong-hieu.docx`, `03_chinh-sach-ban-hang.pdf`: Claude Code đọc trực tiếp. Nếu không đọc được tệp Word, chạy `markitdown "01-kho-du-lieu/02_thuong-hieu.docx"` để xem nội dung trên màn hình; không lưu thêm tệp vào `01-kho-du-lieu`.
- Ghi nguồn chính sách theo số mục, ví dụ `03_chinh-sach-ban-hang.pdf, mục 2.1`.

### 2.3. Quy ước ghi nguồn

| Loại tệp | Cách ghi | Ví dụ |
|---|---|---|
| Excel | Tệp, sheet, dòng, cột | `01_san-pham.xlsx`, sheet "Sản phẩm", dòng 5, cột E |
| PDF | Tệp, mục | `03_chinh-sach-ban-hang.pdf`, mục 1.4 |
| Word | Tệp, mục | `02_thuong-hieu.docx`, mục 6 |

### 2.4. Dữ liệu bổ sung về sau

Các tệp sinh ở buổi sau (báo cáo nghiên cứu thị trường, chân dung khách hàng ở Buổi 3; chương trình khuyến mãi mới) chỉ đưa vào `01-kho-du-lieu` khi người duyệt đồng ý, đặt tên theo số tiếp theo (ví dụ `04_...`).

## 3. Luật an toàn (bắt buộc, không ngoại lệ)

1. **Không tự đăng, không tự gửi.** Mọi bài đăng, mô tả sản phẩm, câu trả lời khách hàng chỉ là bản nháp trong `02-ket-qua`. Chỉ người duyệt mới đăng hoặc gửi. Quy trình tự động luôn dừng ở bước xác nhận.
2. **Không bịa số liệu.** Giá, giá khuyến mãi, thông số, thời hạn bảo hành, chính sách, số lượng đã bán, đánh giá của khách: chỉ lấy từ kho. Thiếu thì ghi `[Chờ bổ sung]` và hỏi người dùng.
3. **Không xóa tệp.** Trước khi sửa tệp có sẵn, chuyển bản cũ vào `_backup` với tên `ten-goc_yymmdd-HHmm.duoi`.
4. **Không sửa dữ liệu gốc** trong `01-kho-du-lieu` khi người dùng chưa yêu cầu.
5. **Không đưa mật khẩu, mã khóa (API key), mã OTP cho AI**, không ghi các thông tin này vào bất kỳ tệp nào.
6. **Chỉ làm việc trong thư mục dự án.**
7. **Quyền riêng tư.** Không đưa họ tên đầy đủ, số điện thoại, địa chỉ của khách vào nội dung công khai; không hỏi thông tin cá nhân của khách trong bình luận công khai.
8. **Bản quyền.** Chỉ dùng ảnh, video của cửa hàng, ảnh tạo bằng AI hoặc tư liệu có quyền sử dụng.
9. **Soát trước khi giao.** Nội dung sắp đăng phải qua agent `soat-noi-dung` và được người duyệt đánh dấu "Đã duyệt".

## 4. Giọng văn

Chi tiết ở `02_thuong-hieu.docx` (mục 3 giọng văn, mục 4 xưng hô, mục 6 từ cấm). Tóm tắt cho An Gia:

- Tính cách: tận tâm, rõ ràng, đáng tin cậy; nêu đúng thông số và chính sách, không phóng đại.
- Xưng hô: cửa hàng xưng "An Gia", gọi khách "anh/chị". Không xưng "shop", "mình", "em"; không gọi khách "bạn", "cả nhà".
- Câu ngắn, mỗi đoạn một ý; biểu tượng cảm xúc ở mức tối thiểu.
- Từ cấm: theo bảng mục 6 của `02_thuong-hieu.docx` (ví dụ "rẻ nhất thị trường", "tốt nhất", "chống dính vĩnh viễn", "cam kết 100%", "xả kho", công dụng y tế). Không dùng ký tự gạch dài.

## 5. Quy ước tệp đầu ra

- Tài liệu mới đặt tên `NN_ten-mo-ta.duoi`: liệt kê thư mục đích, lấy số lớn nhất cộng 1. Ví dụ `02-ket-qua\03_ke-hoach-noi-dung-thang-01.xlsx`.
- Mỗi tài liệu chỉ giữ một bản mới nhất bên ngoài; bản cũ vào `_backup`.
- Mỗi tệp đầu ra có dòng trạng thái: `Trạng thái: Chờ duyệt` hoặc `Trạng thái: Đã duyệt (tên người, ngày)`.

## 6. Skill và Agent đang dùng

| Tên | Việc |
|---|---|
| `content-plan` | Kế hoạch nội dung 4 tuần Facebook, TikTok, Shopee, xuất Excel |
| `viet-bai-dang` | Viết bài đăng theo lô từ kế hoạch |
| `mo-ta-san-pham` | Mô tả sản phẩm chuẩn Shopee, TikTok Shop, website |
| `tu-van-khach` | Câu hỏi thường gặp, mẫu trả lời bình luận, tin nhắn, phàn nàn |
| `nghien-cuu-doi-thu`, `kich-ban-video`, `edit-video`, `opusclip-video` | Nghiên cứu và video (Buổi 3, 4) |
| Agent `soat-noi-dung` | Soát mọi nội dung trước khi đăng |
