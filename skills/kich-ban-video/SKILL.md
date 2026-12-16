---
name: kich-ban-video
description: Viết kịch bản video ngắn dọc 9:16 dài 15 đến 45 giây cho sản phẩm của cửa hàng trực tuyến, chia theo cảnh, kèm 03 phương án câu mở đầu, lời thoại, chữ trên màn hình, gợi ý cảnh quay và prompt Google Flow giữ sản phẩm nhất quán giữa các cảnh. Dùng khi người dùng nói "viết kịch bản video", "kịch bản TikTok", "kịch bản Reels", "kịch bản Shopee Video", "kịch bản quay sản phẩm", "câu mở đầu video", "hook video", "phân cảnh video", "prompt Google Flow", "làm clip sản phẩm", hoặc khi chuẩn bị video ở Buổi 4. Không bịa công dụng, giá, khuyến mãi ngoài kho dữ liệu.
---

# Kịch bản video ngắn 9:16

Skill này viết kịch bản cho một video dọc 15 đến 45 giây về **một sản phẩm**, dựa trên kho dữ liệu cửa hàng và báo cáo nghiên cứu khách hàng. Đầu ra dùng được ngay cho ba việc: quay bằng điện thoại, tạo cảnh bằng Google Flow, và hoàn thiện bằng skill `edit-video`.

Nguyên tắc gốc: **mỗi lời thoại, mỗi chữ trên màn hình về sản phẩm phải truy được về kho dữ liệu**. Cảnh đẹp đến đâu cũng không được nói điều sản phẩm không có.

## 1. Khi nào dùng

- Cần video giới thiệu, video giải quyết nỗi lo, video hướng dẫn dùng, video so sánh trước và sau cho một sản phẩm.
- Cần nhiều phương án câu mở đầu để thử trên TikTok, Reels, Shopee Video.
- Cần bộ prompt Google Flow để tạo cảnh quay chuyển động từ ảnh sản phẩm.

Không dùng cho: video dài trên 60 giây, video quảng cáo có người nổi tiếng, video livestream (dùng `opusclip-video` để cắt livestream đã có).

## 2. Dữ liệu đầu vào

| Đầu vào | Lấy ở đâu | Bắt buộc |
|---|---|---|
| Thông tin sản phẩm | `01-kho-du-lieu/01_san-pham.xlsx`, sheet "Sản phẩm" (dòng 4 là tiêu đề cột; một dòng theo `Mã SP`, AG01 đến AG10): `Thông số chính`, `Chất liệu`, `Bảo hành (tháng)`, `Tồn kho`, `Kênh đang bán` | Có |
| Giọng văn, xưng hô, màu, font, logo, từ cấm | `01-kho-du-lieu/02_thuong-hieu.docx` (mục 3 giọng văn, mục 4 xưng hô, mục 5 màu và font, mục 6 từ cấm), mục 4 trong `CLAUDE.md` của dự án cửa hàng | Có |
| Chính sách (giao hàng mục 1, đổi trả mục 2, bảo hành mục 3, thanh toán mục 4) | `01-kho-du-lieu/03_chinh-sach-ban-hang.pdf` | Khi kịch bản nhắc đến |
| Khuyến mãi | Cột `Giá khuyến mãi (VNĐ)` trong `01_san-pham.xlsx`, thời hạn ở sheet "Ghi chú" | Chỉ khi ô có giá trị, còn hạn và người dùng muốn nói giá; ô trống thì không nói khuyến mãi |
| Nỗi lo, lý do mua, chân dung | Báo cáo của skill `nghien-cuu-doi-thu` (bản nháp trong `02-ket-qua/` hoặc bản đã duyệt trong `01-kho-du-lieu/`); chân dung giả định ở `02_thuong-hieu.docx` mục 2 | Nên có; thiếu thì hỏi người dùng |
| Ảnh sản phẩm | Cột `Ảnh` trong `01_san-pham.xlsx` ghi tên tệp (ví dụ `AG01_chao-26.jpg`); theo sheet "Ghi chú", bộ dữ liệu mẫu chưa kèm tệp ảnh, người dùng cần chụp ảnh thật hoặc dùng ảnh tạo ở Buổi 3 | Cần cho Google Flow |
| Nền tảng đăng | Người dùng chọn: TikTok, Reels, Shopee Video | Có (mặc định cả ba) |
| Thời lượng | Người dùng chọn 15, 30 hoặc 45 giây | Mặc định 30 giây |
| Cách sản xuất | Quay thật, Google Flow, hay kết hợp | Mặc định kết hợp |

Thiếu thông tin bắt buộc: hỏi người dùng một câu mỗi lượt, có phương án "(Đề xuất)" đặt đầu.

## 3. Cấu trúc thời lượng

| Thời lượng | Số cảnh | Nhịp gợi ý |
|---|---|---|
| 15 giây | 03 đến 04 | Mở đầu 0 đến 3 giây; vấn đề và giải pháp 3 đến 12 giây; kêu gọi hành động 12 đến 15 giây |
| 30 giây | 05 đến 07 | Mở đầu 0 đến 3 giây; vấn đề 3 đến 8 giây; sản phẩm giải quyết 8 đến 22 giây; bằng chứng 22 đến 26 giây; kêu gọi 26 đến 30 giây |
| 45 giây | 07 đến 09 | Như 30 giây, thêm phần hướng dẫn dùng hoặc trước và sau |

Quy tắc:
- 03 giây đầu quyết định người xem có ở lại không: câu mở đầu phải nói ngay nỗi lo hoặc kết quả, không chào hỏi, không giới thiệu tên shop.
- Lời thoại tiếng Việt đọc tự nhiên khoảng 3 đến 4 chữ mỗi giây. Cảnh 4 giây thì lời thoại tối đa khoảng 14 đến 16 chữ. Đây là ước lượng để viết, đo lại khi có giọng đọc thật.
- Chữ trên màn hình tối đa khoảng 8 chữ mỗi cảnh, đọc được trong 1 giây rưỡi.
- Mỗi cảnh một ý. Đổi cảnh khoảng 2 đến 5 giây một lần.
- Chừa vùng an toàn: chữ không đặt sát mép trên, mép dưới và cạnh phải, vì giao diện nút, chú thích của nền tảng che các vùng này.

## 4. Quy trình

### Bước 0. Đọc dữ liệu

1. Đọc `CLAUDE.md` của dự án cửa hàng, `01-kho-du-lieu/02_thuong-hieu.docx`, dòng sản phẩm trong `01-kho-du-lieu/01_san-pham.xlsx` (đọc bằng pandas với `header=3` như hướng dẫn trong `CLAUDE.md`), báo cáo nghiên cứu (nếu có).
2. Liệt kê sự thật dùng được: mỗi dòng một sự thật, kèm nguồn dạng tệp, sheet, dòng, cột. Ví dụ AG01: "Đường kính 26 cm" và "Dùng được bếp từ, bếp gas, bếp hồng ngoại" (`01_san-pham.xlsx`, sheet "Sản phẩm", dòng 5, cột F `Thông số chính`); "Phủ chống dính 3 lớp, đáy từ inox 430" (dòng 5, cột G `Chất liệu`). Đây là **danh sách sự thật**; kịch bản chỉ được dùng những gì trong danh sách này.
3. Liệt kê thư mục `02-ket-qua/` để lấy số tệp tiếp theo.

### Bước 1. Chọn góc nhìn

Đề xuất 02 đến 03 góc nhìn, mỗi góc gắn với một nỗi lo hoặc lý do mua có trong báo cáo nghiên cứu. Ví dụ: "Chảo mới mua vài tháng đã tróc", "Bếp từ kén chảo", "Rửa chảo sau khi chiên".

**Điểm dừng 1**: người dùng chọn góc nhìn (hoặc nói "tự chọn", khi đó chọn góc có nhiều bình luận nhất và nói rõ).

### Bước 2. Viết 03 phương án câu mở đầu

Theo công thức ở `references/cong-thuc-cau-mo-dau.md`, mỗi phương án một công thức khác nhau. Mỗi phương án gồm: câu nói, chữ trên màn hình, hình ảnh 03 giây đầu, lý do chọn (nỗi lo nào, nguồn).

### Bước 3. Viết kịch bản theo cảnh

Theo khuôn `templates/kich-ban.md`. Mỗi cảnh có: thời điểm bắt đầu và kết thúc, hình ảnh, lời thoại, chữ trên màn hình, âm thanh, cách sản xuất (quay thật hoặc Google Flow), nguồn sự thật.

### Bước 4. Viết prompt Google Flow

Chỉ cho các cảnh đánh dấu "Google Flow". Theo hướng dẫn ở `references/prompt-google-flow.md`:
- Một **khối mô tả sản phẩm cố định** dùng nguyên văn trong mọi prompt (màu, chất liệu, hình dáng, chi tiết nhận diện) để sản phẩm không đổi giữa các cảnh.
- Dùng ảnh sản phẩm thật của cửa hàng làm ảnh tham chiếu.
- Mỗi prompt mô tả: khung hình, chuyển động máy quay, ánh sáng, bối cảnh, hành động, tỉ lệ 9:16.
- Không yêu cầu Flow vẽ chữ, logo, giá lên hình; phần chữ do `edit-video` chèn sau.

### Bước 5. Danh sách cảnh cần quay thật

Gom các cảnh quay thật thành danh sách quay: góc máy, đạo cụ, ánh sáng, thời lượng mỗi đoạn (quay dư 2 giây đầu và cuối để cắt).

### Bước 6. Soát

- So từng lời thoại, chữ trên màn hình với danh sách sự thật ở bước 0.
- Quét từ cấm theo `CLAUDE.md` mục 4.
- Cộng thời lượng các cảnh, khớp thời lượng đã chọn.
- Gọi agent `soat-noi-dung` trước khi chuyển sang sản xuất.

**Điểm dừng 2**: người dùng chọn một phương án câu mở đầu và duyệt kịch bản. Chỉ sau đó mới tạo cảnh Google Flow (tốn lượt tạo của gói trả phí) hoặc đi quay.

## 5. Khuôn đầu ra

Tệp `02-ket-qua/NN_kich-ban-[ma-sp]-[goc-nhin].md` (ví dụ `07_kich-ban-ag01-bep-tu.md`) theo `templates/kich-ban.md`, gồm:

1. Dòng `Trạng thái: Chờ duyệt`.
2. Thông tin chung: sản phẩm, nền tảng, thời lượng, góc nhìn, chân dung khách hàng nhắm tới.
3. Danh sách sự thật kèm nguồn.
4. 03 phương án câu mở đầu.
5. Bảng kịch bản theo cảnh.
6. Prompt Google Flow từng cảnh, khối mô tả sản phẩm cố định.
7. Danh sách quay thật.
8. Gợi ý chú thích bài đăng và hashtag (nháp, chuyển `viet-bai-dang` hoàn thiện nếu cần).
9. Ghi chú chuyển cho `edit-video`: font, màu theo `02_thuong-hieu.docx`, vị trí logo, nhạc nền gợi ý.

## 6. Ví dụ An Gia (minh họa cách trình bày)

> Sự thật sản phẩm trong ví dụ lấy từ `01_san-pham.xlsx` của An Gia (sheet "Sản phẩm", dòng 5, AG01); nỗi lo trong báo cáo nghiên cứu là giả định để minh họa. Ví dụ không nêu giá; giá chỉ đọc từ kho tại thời điểm viết. Xưng hô theo `02_thuong-hieu.docx` mục 4: An Gia gọi khách "anh/chị", không gọi "bạn".

Sản phẩm: `AG01 Chảo chống dính đáy từ 26 cm`. Nền tảng: TikTok, Reels. Thời lượng: 30 giây. Góc nhìn: "Bếp từ kén chảo" (nỗi lo hạng 2 trong báo cáo nghiên cứu, giả định).

**03 phương án câu mở đầu**

| Phương án | Công thức | Lời nói | Chữ trên màn hình | Hình 03 giây đầu |
|---|---|---|---|---|
| A | Nêu nỗi lo | "Mua chảo về, đặt lên bếp từ không nhận?" | Bếp từ không nhận chảo? | Bếp từ nhấp nháy báo lỗi, tay nhấc chảo cũ ra |
| B | Kết quả trước | "Chảo đáy từ 26 cm, đặt lên bếp từ là nấu được ngay." | Dùng ngay trên bếp từ | Cận đáy chảo đặt xuống mặt bếp từ, bếp sáng |
| C | Câu hỏi | "Bếp nhà anh chị là bếp từ, bếp gas hay bếp hồng ngoại?" | Bếp từ, gas hay hồng ngoại? | Ba loại bếp đặt cạnh nhau, chảo đặt lần lượt lên từng bếp |

**Trích bảng cảnh (phương án B)**

| Cảnh | Thời gian | Hình ảnh | Lời thoại | Chữ trên màn hình | Sản xuất | Nguồn |
|---|---|---|---|---|---|---|
| 1 | 0:00 đến 0:03 | Cận đáy chảo đặt xuống bếp từ, bếp sáng | "Chảo đáy từ 26 cm, đặt lên bếp từ là nấu được ngay." | Dùng ngay trên bếp từ | Quay thật | Dòng 5, cột F `Thông số chính` |
| 2 | 0:03 đến 0:08 | Lật đáy chảo, lướt chậm | "Đáy từ inox 430, dùng được bếp từ, bếp gas, bếp hồng ngoại." | Bếp từ, gas, hồng ngoại | Google Flow | Dòng 5, cột F và G |
| 3 | 0:08 đến 0:14 | Cận mặt chảo dưới ánh sáng bên | "Lòng chảo phủ chống dính 3 lớp." | Chống dính 3 lớp | Google Flow | Dòng 5, cột G `Chất liệu` |
| 4 | 0:14 đến 0:20 | Chảo trên bếp, đặt cạnh thước đo | "Đường kính 26 cm, sâu 5,5 cm." | 26 cm, sâu 5,5 cm | Quay thật | Dòng 5, cột F |
| 5 | 0:20 đến 0:26 | Tem bảo hành trên hộp | "Bảo hành [số tháng theo cột H] tháng." | Bảo hành [..] tháng | Quay thật | Dòng 5, cột H; điều kiện ở `03_chinh-sach-ban-hang.pdf` mục 3 |
| 6 | 0:26 đến 0:30 | Chảo trên kệ bếp, logo An Gia góc trên | "Anh chị bấm giỏ hàng để xem chi tiết." | Xem trong giỏ hàng | Quay thật | Không chứa sự thật sản phẩm |

**Khối mô tả sản phẩm cố định (ví dụ)**: "a 26 cm round non-stick frying pan, 5.5 cm deep, cast aluminum body, [màu lớp chống dính theo ảnh], [màu, chất liệu tay cầm theo ảnh], flat stainless steel induction base, exactly as in the reference image". Kích thước, chất liệu lấy từ cột F, G dòng 5; màu sắc, tay cầm lấy từ ảnh thật vì kho không ghi; không thêm chi tiết ảnh không có.

## 7. Lỗi thường gặp

| Lỗi | Cách tránh |
|---|---|
| Câu mở đầu chào hỏi, giới thiệu shop | 03 giây đầu chỉ nói nỗi lo hoặc kết quả |
| Lời thoại dài hơn cảnh | Đếm chữ theo nhịp 3 đến 4 chữ mỗi giây; cắt bớt hoặc kéo dài cảnh |
| Nói "chống dính vĩnh viễn", "bền trọn đời", "cam kết 100%", "tốt nhất" | Từ cấm theo `02_thuong-hieu.docx` mục 6; dùng cách thay thế ghi trong bảng đó |
| Gọi khách "bạn", "cả nhà", xưng "shop", "mình" | Theo `02_thuong-hieu.docx` mục 4: xưng "An Gia", gọi "anh/chị" |
| Nói công dụng kho không ghi (ví dụ "chiên không cần dầu") | Chỉ dùng câu có trong danh sách sự thật |
| Nói giá, phần trăm giảm không đúng kho hoặc đã hết hạn | Giá chỉ nói khi người dùng yêu cầu, lấy từ cột `Giá bán (VNĐ)`, `Giá khuyến mãi (VNĐ)`; giá khuyến mãi phải còn hạn theo sheet "Ghi chú"; video đăng sau hạn khuyến mãi thì không đưa giá khuyến mãi vào hình |
| Sản phẩm trong các cảnh Flow đổi màu, đổi tay cầm | Dùng khối mô tả cố định và cùng ảnh tham chiếu cho mọi cảnh |
| Nhờ Flow vẽ chữ, giá, logo | Chữ, logo chèn ở bước `edit-video` |
| Chữ trên màn hình nằm dưới cùng, bị nút và chú thích che | Đặt chữ ở phần giữa khung hình |
| Kịch bản so sánh nêu tên đối thủ | Không nêu tên, không hạ thấp đối thủ |
| Tạo cảnh Flow trước khi người dùng duyệt kịch bản | Tôn trọng điểm dừng 2 |

## 8. Checklist

- [ ] Tổng thời lượng các cảnh bằng thời lượng đã chọn (15, 30 hoặc 45 giây).
- [ ] 03 phương án câu mở đầu dùng 03 công thức khác nhau, đều gắn với nỗi lo hoặc lý do mua có nguồn.
- [ ] Mỗi lời thoại, chữ trên màn hình về sản phẩm có cột nguồn.
- [ ] Không có từ cấm; xưng hô đúng `02_thuong-hieu.docx` mục 4; giá, khuyến mãi (nếu có) đúng cột D, E và còn hạn.
- [ ] Lời thoại mỗi cảnh không vượt nhịp đọc.
- [ ] Chữ trên màn hình tối đa khoảng 8 chữ, nằm trong vùng an toàn.
- [ ] Prompt Google Flow dùng chung khối mô tả sản phẩm và ảnh tham chiếu, ghi tỉ lệ 9:16.
- [ ] Danh sách quay thật đủ góc máy, đạo cụ.
- [ ] Ghi chú chuyển cho `edit-video` có màu, font theo `02_thuong-hieu.docx`.
- [ ] Tệp đặt tên `NN_...`, dòng đầu `Trạng thái: Chờ duyệt`.

## 9. Điểm dừng để người duyệt

| Điểm dừng | Người duyệt quyết định |
|---|---|
| Sau bước 1 | Góc nhìn |
| Sau bước 6 | Phương án câu mở đầu, toàn bộ kịch bản; cho phép tạo cảnh Flow, đi quay |
| Sau khi có cảnh Flow | Cảnh nào giữ, cảnh nào tạo lại (mỗi lần tạo lại tốn lượt) |

## 10. Tài liệu đi kèm

- `references/cong-thuc-cau-mo-dau.md`: 08 công thức câu mở đầu kèm ví dụ ngành gia dụng.
- `references/prompt-google-flow.md`: cách viết prompt, giữ sản phẩm nhất quán, các chế độ tạo video của Flow (tra ngày 16/12/2026).
- `templates/kich-ban.md`: khuôn tệp kịch bản.
