---
name: viet-bai-dang
description: Viết bài đăng Facebook, chú thích (caption) TikTok, bài Shopee Feed theo giọng văn thương hiệu của cửa hàng, với sáu dạng bài có khuôn riêng (A giới thiệu sản phẩm, B mẹo dùng, C phản hồi khách, D khuyến mãi, E hậu trường, F hỏi đáp tương tác). Viết lẻ từng bài hoặc viết theo lô từ tệp kế hoạch nội dung, chia subagent theo tuần chạy song song. Dùng khi người dùng nói "viết bài đăng", "viết bài Facebook", "viết caption TikTok", "viết bài Shopee Feed", "viết bài theo content plan", "viết cả tháng bài", "soạn bài cho fanpage", "/viet-bai-dang".
---

# viet-bai-dang: bài đăng mạng xã hội theo giọng thương hiệu

Skill này viết bài đăng cho ba kênh: Trang Facebook, TikTok (chú thích đi kèm video) và Shopee Feed. Mọi thông tin sản phẩm, giá, chính sách lấy từ `01-kho-du-lieu`; giọng văn lấy từ `02_thuong-hieu.docx`. Kết quả là bản nháp trong `02-ket-qua`, trạng thái "Chờ duyệt". Skill không đăng bài.

## 1. Khi nào dùng

**Dùng khi:**
- Viết một hoặc vài bài lẻ: "viết bài Facebook giới thiệu chảo AG01".
- Viết theo lô từ kế hoạch đã duyệt của skill `content-plan`: "viết toàn bộ bài tuần 1 và 2".
- Viết lại bài cũ theo giọng thương hiệu.
- Chuyển một ý tưởng thành phiên bản cho nhiều kênh (Facebook dài hơn, TikTok ngắn, Shopee gắn sản phẩm).

**Không dùng khi:**
- Mô tả sản phẩm trên trang sản phẩm của sàn, website: dùng `mo-ta-san-pham`.
- Trả lời bình luận, tin nhắn của khách: dùng `tu-van-khach`.
- Kịch bản lời thoại, phân cảnh video: dùng `kich-ban-video`. Skill này chỉ viết chú thích đăng kèm video.
- Lập lịch đăng: dùng `content-plan`.

## 2. Dữ liệu đầu vào

Cấu trúc kho, cách đọc từng tệp, quy ước ghi nguồn: xem `CLAUDE.md` của dự án (mẫu: `templates/CLAUDE.md` của bộ skill).

### 2.1. Bắt buộc

| Tệp trong `01-kho-du-lieu` | Lấy gì | Thiếu thì |
|---|---|---|
| `01_san-pham.xlsx`, sheet "Sản phẩm" (đọc với `header=3`) | Tên sản phẩm, Giá bán, Giá khuyến mãi, Thông số chính, Chất liệu, Bảo hành (tháng), Tồn kho, Kênh đang bán | Dừng, báo người dùng |
| `01_san-pham.xlsx`, sheet "Ghi chú" | Thời hạn giá khuyến mãi; ý nghĩa Bảo hành bằng 0, Tồn kho bằng 0 | Không viết bài khuyến mãi khi chưa rõ thời hạn |
| `02_thuong-hieu.docx` | Giọng văn (mục 3), xưng hô (mục 4), màu (mục 5), từ cấm và cách thay thế (mục 6) | Hỏi người dùng 4 câu ở mục 2.3; không tự đặt giọng |
| `03_chinh-sach-ban-hang.pdf` | Giao hàng (mục 1), đổi trả (mục 2), bảo hành (mục 3), thanh toán (mục 4) | Không nhắc chính sách trong bài |
| `CLAUDE.md` | Luật an toàn, người duyệt | Nhắc người dùng tạo trước |

### 2.2. Tùy dạng bài

| Dạng bài | Cần thêm | Thiếu thì |
|---|---|---|
| A, B | Có thể dùng kết quả nghiên cứu Buổi 3 (nỗi lo, câu hỏi của khách) | Viết theo Thông số chính, Chất liệu trong kho |
| C: Phản hồi khách | Phản hồi thật của khách (ảnh chụp, văn bản) và xác nhận khách đồng ý chia sẻ | **Không viết.** Không tự sáng tác lời khách |
| D: Khuyến mãi | Sản phẩm có ô "Giá khuyến mãi (VNĐ)" khác trống, ngày đăng nằm trong thời hạn ở sheet "Ghi chú"; hoặc chương trình mới người duyệt đã chốt bằng văn bản | **Không viết.** Hỏi người dùng |
| E: Hậu trường | Mô tả hoạt động thật (đóng gói, kiểm hàng, đội ngũ) hoặc ảnh người dùng gửi | Hỏi người dùng 1 tình huống có thật |
| F: Hỏi đáp | Câu hỏi khách hay gặp (`tu-van-khach` hoặc nghiên cứu Buổi 3); chính sách trong `03_chinh-sach-ban-hang.pdf` | Dùng câu hỏi mở về thói quen nấu nướng, không cần số liệu |
| Viết theo lô | Tệp kế hoạch đã duyệt `02-ket-qua/NN_ke-hoach-noi-dung-*.xlsx` | Hỏi người dùng có muốn chạy `content-plan` trước không |

Tệp Word, PDF người dùng đưa thêm: Claude Code đọc trực tiếp; không đọc được thì chạy `markitdown "tep"` để xem. Ảnh chụp phản hồi khách: đọc nội dung, che tên và ảnh đại diện của khách khi trích.

### 2.3. Câu hỏi khi thiếu tài liệu thương hiệu

1. Cửa hàng xưng là gì, gọi khách là gì?
2. Ba tính từ mô tả giọng văn?
3. Những từ, cách nói không bao giờ dùng?
4. Thẻ hashtag cố định của cửa hàng?

Câu trả lời ghi vào `CLAUDE.md` mục Giọng văn (sau khi người dùng đồng ý), không sửa tệp gốc trong `01-kho-du-lieu`.

## 3. Các bước

### 3.1. Viết bài lẻ (1 đến 5 bài)

1. Xác định: kênh, dạng bài, Mã SP, mục tiêu bài (Nhận biết, Tương tác, Tin nhắn, Chuyển đổi). Người dùng chưa nói thì hỏi một lượt.
2. Đọc dòng sản phẩm trong sheet "Sản phẩm" (ghi lại số dòng Excel để làm nguồn), đọc `02_thuong-hieu.docx`, đọc tệp phụ theo mục 2.2.
3. Kiểm ba điều kiện trước khi viết:
   - Tồn kho bằng 0: không viết dạng A, D cho sản phẩm đó.
   - Kênh của bài có trong cột "Kênh đang bán"; không có thì bài không kêu gọi mua trên kênh đó.
   - Bảo hành (tháng) bằng 0: bài không nhắc bảo hành; nếu cần nói về hậu mãi thì dẫn chính sách đổi trả mục 2.
4. Mở khuôn dạng bài trong `references/khuon-dang-bai.md`, viết theo khuôn của đúng kênh.
5. Với mỗi bài, viết 2 phương án câu mở đầu để người duyệt chọn.
6. Lập bảng **Nguồn dữ liệu** cuối mỗi bài: mỗi con số, thông số, chính sách kèm tệp, sheet, dòng, cột hoặc số mục.
7. Tự rà theo checklist mục 7, rồi giao agent `soat-noi-dung` soát.
8. Ghi bài vào `02-ket-qua/NN_bai-dang-<chu-de>.md` theo khuôn `templates/bai-dang-mau.md`, trạng thái "Chờ duyệt".

### 3.2. Viết theo lô từ kế hoạch (chia subagent theo tuần)

1. Đọc tệp kế hoạch, sheet "Lịch 4 tuần". Kiểm sheet Tổng quan có trạng thái "Đã duyệt"; chưa duyệt thì hỏi người dùng có muốn viết trước bản nháp không.
2. Lọc các bài cần viết (theo tuần hoặc theo kênh người dùng yêu cầu). Kiểm trước điều kiện dữ liệu: bài dạng C thiếu phản hồi thật, bài dạng D không có giá khuyến mãi còn hạn ở ngày đăng, bài gắn sản phẩm Tồn kho bằng 0 thì đánh dấu "Bỏ qua, thiếu dữ liệu" và báo người dùng, không giao cho subagent.
3. Chia việc: **mỗi tuần một subagent**. Gọi công cụ Agent cho các tuần **trong cùng một lượt trả lời** để chạy song song. Bản giao việc dùng khuôn `references/giao-viec-subagent.md`, ghi rõ danh sách mã bài, đường dẫn tuyệt đối tới kho và tới tệp khuôn.
4. Mỗi subagent ghi đúng một tệp `02-ket-qua/_tam/viet-bai-dang/tuan-0X.md`.
5. Khi đủ các tệp, đọc lại, kiểm **tính nhất quán giữa các tuần**: không lặp câu mở đầu, không lặp cùng một mẹo, cùng sản phẩm thì cùng thông số, cùng khuyến mãi thì cùng giá và thời hạn.
6. Giao agent `soat-noi-dung` soát toàn bộ lô (có thể gọi một agent soát cho mỗi tuần, chạy song song).
7. Sửa lỗi, liệt kê `02-ket-qua` lấy số tiếp theo, gộp thành `02-ket-qua/NN_bai-dang-<thang>-tuan-<x>-<y>.md`, mỗi bài một mục, trạng thái "Chờ duyệt". Cập nhật cột Trạng thái của kế hoạch thành "Đã viết, chờ duyệt" (chuyển bản Excel cũ vào `_backup` trước khi sửa).
8. Dừng, báo người dùng.

Thư mục `_tam/` giữ nguyên, không xóa.

## 4. Khuôn đầu ra

Mỗi bài trong tệp đầu ra có cấu trúc:

```
## [Mã bài] [Kênh] Dạng [X]: [chủ đề]
Ngày đăng dự kiến: [dd/mm/yyyy, khung giờ] | Sản phẩm: [Mã SP, Tên sản phẩm] | Mục tiêu: [..]
Trạng thái: Chờ duyệt

### Câu mở đầu (chọn 1)
1. ...
2. ...

### Nội dung
[bài hoàn chỉnh, sẵn để sao chép]

### Hashtag

### Gợi ý hình ảnh, video
[mô tả ngắn; tên tệp ảnh lấy từ cột "Ảnh" nếu có; màu theo 02_thuong-hieu.docx mục 5]

### Nguồn dữ liệu
| Chi tiết trong bài | Nguồn |
|---|---|
| [chi tiết] | 01_san-pham.xlsx, sheet "Sản phẩm", dòng [n], cột [x] |

### Ghi chú cho người duyệt
```

Khuôn chi tiết từng dạng bài, từng kênh: `references/khuon-dang-bai.md`.

## 5. Ví dụ với cửa hàng An Gia

**Yêu cầu:** "Viết bài Facebook dạng B cho AG01."

Claude đọc dòng 5 của sheet "Sản phẩm" (AG01, nhóm Chảo, có Thông số chính, Chất liệu, Bảo hành (tháng), Kênh đang bán gồm Trang Facebook), `02_thuong-hieu.docx` (xưng "An Gia", gọi khách "anh/chị", không xưng "shop", không gọi "bạn") và `03_chinh-sach-ban-hang.pdf` mục 3.4 (các trường hợp không bảo hành, trong đó có lớp chống dính trầy do dụng cụ kim loại hoặc đun chảo rỗng ở nhiệt độ quá cao).

Bản nháp (minh họa cấu trúc; phần trong ngoặc vuông điền nguyên văn từ kho):

```
## FB-T1-01 Facebook Dạng B: giữ lớp chống dính bền lâu
Ngày đăng dự kiến: 04/01/2027, 20:00 | Sản phẩm: AG01, [Tên sản phẩm] | Mục tiêu: Tương tác
Trạng thái: Chờ duyệt

### Câu mở đầu (chọn 1)
1. Lớp chống dính của chảo nhanh trầy: phần lớn do thói quen khi nấu.
2. Hai thói quen nhỏ giúp chảo chống dính dùng bền hơn.

### Nội dung
Lớp chống dính của chảo nhanh trầy: phần lớn do thói quen khi nấu.

An Gia gợi ý anh/chị hai điều nên tránh:

1. Dùng sạn, muôi kim loại khi đảo thức ăn. Nên thay bằng sạn gỗ hoặc sạn silicon.
2. Đun chảo rỗng ở lửa lớn. Nên cho dầu hoặc thực phẩm vào trước khi tăng nhiệt.

Đây cũng là hai trường hợp không thuộc phạm vi bảo hành lớp chống dính theo chính sách của An Gia.

Chảo [Tên sản phẩm AG01] có [Chất liệu], [Thông số chính], bảo hành [Bảo hành (tháng)] tháng.

Anh/chị có thêm kinh nghiệm giữ chảo bền? Mời anh/chị chia sẻ cùng An Gia dưới bình luận.

### Hashtag
#GiaDungAnGia #MeoBep

### Nguồn dữ liệu
| Chi tiết trong bài | Nguồn |
|---|---|
| Tên, chất liệu, thông số | 01_san-pham.xlsx, sheet "Sản phẩm", dòng 5, cột B, F, G |
| Thời hạn bảo hành | 01_san-pham.xlsx, sheet "Sản phẩm", dòng 5, cột H |
| Trường hợp không bảo hành | 03_chinh-sach-ban-hang.pdf, mục 3.4 |
| Xưng hô | 02_thuong-hieu.docx, mục 4 |

### Ghi chú cho người duyệt
Hashtag chưa có quy định trong 02_thuong-hieu.docx; đề nghị xác nhận bộ hashtag cố định.
```

## 6. Lỗi thường gặp

| Lỗi | Cách tránh |
|---|---|
| Gọi khách "bạn", xưng "shop" theo thói quen mạng xã hội | Theo mục 4 của `02_thuong-hieu.docx` (An Gia: "An Gia", "anh/chị") |
| Tự sáng tác lời khen của khách cho bài dạng C | Chỉ dùng phản hồi thật, có đồng ý chia sẻ |
| Viết giá khuyến mãi cho ngày đăng sau thời hạn ở sheet "Ghi chú" | Kiểm thời hạn trước khi viết dạng D |
| Thêm thông số "chịu nhiệt 250 độ" không có trong kho | Mọi thông số phải có dòng nguồn; không có thì bỏ |
| Ghi "bảo hành" cho sản phẩm có Bảo hành (tháng) bằng 0 | Đọc ý nghĩa giá trị 0 ở sheet "Ghi chú" |
| Kêu gọi "đặt ngay trên Trang" cho sản phẩm không bán trên Trang Facebook | Đọc cột "Kênh đang bán" |
| "Chống dính vĩnh viễn", "tốt nhất", "cam kết 100%" | Từ cấm ở mục 6 của `02_thuong-hieu.docx`, dùng cách thay thế ghi trong bảng |
| Caption TikTok dài như bài Facebook | Theo khuôn kênh: TikTok ngắn, câu đầu là điểm thu hút |
| Bài Shopee Feed không gắn sản phẩm | Mọi bài Shopee gắn Mã SP và tên đúng cột "Tên sản phẩm" |
| 30 bài cùng một kiểu câu mở đầu | Kiểm nhất quán giữa các tuần ở bước 3.2.5 |
| Tạo khan hiếm giả ("chỉ còn vài suất") | Mục 3 của `02_thuong-hieu.docx`: không thúc ép bằng khan hiếm không có thật |

## 7. Checklist trước khi giao

- [ ] Mọi con số, giá, thông số, chính sách đều có dòng trong bảng Nguồn dữ liệu (tệp, sheet, dòng, cột hoặc mục).
- [ ] Không có từ cấm; xưng hô đúng `02_thuong-hieu.docx`.
- [ ] Biểu tượng cảm xúc ở mức tối thiểu theo tài liệu thương hiệu.
- [ ] Dạng C có phản hồi thật và đồng ý chia sẻ; dạng D có giá khuyến mãi còn hạn ở ngày đăng dự kiến.
- [ ] Sản phẩm trong dạng A, D có Tồn kho lớn hơn 0; kênh của bài có trong "Kênh đang bán".
- [ ] Mỗi bài có 2 phương án câu mở đầu, có lời kêu gọi hành động đúng mục tiêu bài.
- [ ] Không chứa thông tin cá nhân của khách.
- [ ] Agent `soat-noi-dung` đã soát, kết luận "Đạt" hoặc lỗi đã sửa.
- [ ] Tệp đầu ra có trạng thái "Chờ duyệt", đã báo đường dẫn tuyệt đối.

## 8. Chỗ dừng chờ người duyệt

- Sau khi giao bản nháp: người duyệt chọn câu mở đầu, sửa nếu cần, đổi trạng thái thành "Đã duyệt (tên, ngày)".
- Skill không đăng bài, không lên lịch đăng trên nền tảng. Việc đăng (thủ công hoặc qua trình duyệt AI ở Buổi 4) chỉ thực hiện với bài đã "Đã duyệt", và quy trình đăng vẫn dừng ở bước xác nhận cuối cùng.

## Tài liệu đi kèm

- `references/khuon-dang-bai.md`: khuôn sáu dạng bài cho ba kênh.
- `references/giao-viec-subagent.md`: khuôn giao việc cho subagent viết một tuần.
- `templates/bai-dang-mau.md`: khuôn tệp đầu ra.
