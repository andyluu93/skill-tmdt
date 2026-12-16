---
name: mo-ta-san-pham
description: Viết mô tả sản phẩm theo chuẩn từng kênh bán: Shopee, TikTok Shop và website (tiêu đề sản phẩm, gạch ý lợi ích, bảng thông số, hướng dẫn sử dụng, bảo hành, đổi trả, từ khóa tìm kiếm, thẻ tiêu đề và mô tả SEO cho website), chỉ dùng dữ liệu trong kho. Viết một sản phẩm hoặc cả danh mục, mỗi sản phẩm một subagent chạy song song (ví dụ 10 sản phẩm cùng lúc). Dùng khi người dùng nói "viết mô tả sản phẩm", "mô tả Shopee", "mô tả TikTok Shop", "mô tả cho website", "tối ưu tiêu đề sản phẩm", "viết lại mô tả cả danh mục", "chuẩn hóa mô tả 10 sản phẩm", "/mo-ta-san-pham".
---

# mo-ta-san-pham: mô tả sản phẩm chuẩn Shopee, TikTok Shop, website

Skill này lấy một dòng sản phẩm trong `01_san-pham.xlsx` và viết bản mô tả cho từng kênh sản phẩm đang bán, cùng một bộ dữ kiện nhưng khác cách trình bày: Shopee cần tiêu đề rõ loại sản phẩm và mô tả đầy đủ, TikTok Shop cần ngắn gọn dễ đọc trên điện thoại, website cần cấu trúc rõ ràng và phần SEO. Mọi chi tiết đều truy được về ô trong kho hoặc mục trong chính sách.

Đây là nghiệp vụ trọng tâm của Buổi 2: "Subagent viết mô tả cho 10 sản phẩm".

## 1. Khi nào dùng

**Dùng khi:**
- Đưa sản phẩm mới lên sàn hoặc website.
- Chuẩn hóa mô tả cả danh mục cho thống nhất giữa các kênh.
- Giá, thông số trong kho vừa thay đổi, cần cập nhật mô tả.
- Mô tả cũ thiếu thông số, thiếu từ khóa, sai giọng thương hiệu.

**Không dùng khi:**
- Viết bài quảng bá trên mạng xã hội: dùng `viet-bai-dang`.
- Trả lời câu hỏi của khách về sản phẩm: dùng `tu-van-khach`.
- Nghiên cứu từ khóa, đối thủ trên sàn: dùng `nghien-cuu-doi-thu` trước, rồi đưa kết quả vào skill này.

## 2. Dữ liệu đầu vào

Cấu trúc kho, cách đọc từng tệp, quy ước ghi nguồn: xem `CLAUDE.md` của dự án (mẫu: `templates/CLAUDE.md` của bộ skill).

### 2.1. Bắt buộc (trong `01-kho-du-lieu`)

| Dữ liệu | Nguồn | Thiếu thì |
|---|---|---|
| Mã SP, Tên sản phẩm, Nhóm hàng, Thông số chính, Chất liệu, Bảo hành (tháng), Tồn kho, Kênh đang bán, Ảnh | `01_san-pham.xlsx`, sheet "Sản phẩm" (đọc với `header=3`) | Ô "Tên sản phẩm" hoặc "Thông số chính" trống: không viết sản phẩm đó, báo người dùng |
| Ý nghĩa các cột, giá trị 0 của Bảo hành và Tồn kho | `01_san-pham.xlsx`, sheet "Ghi chú" | Hỏi người dùng |
| Giọng văn, xưng hô, từ cấm | `02_thuong-hieu.docx`, mục 3, 4, 6 | Hỏi người dùng; không tự đặt giọng |
| Giao hàng, đổi trả, bảo hành, thanh toán | `03_chinh-sach-ban-hang.pdf`, mục 1 đến 4 | Bỏ phần chính sách khỏi mô tả, ghi `[Chờ bổ sung]` ở Ghi chú |

### 2.2. Nên có

| Dữ liệu | Dùng cho |
|---|---|
| Hướng dẫn sử dụng, tờ thông tin của nhà sản xuất (PDF, Word, ảnh) | Hướng dẫn sử dụng, lưu ý an toàn, chứng nhận |
| Kết quả nghiên cứu từ khóa, đối thủ (skill `nghien-cuu-doi-thu`, Buổi 3) | Từ khóa tìm kiếm, cách khách gọi tên sản phẩm |
| Bộ câu hỏi thường gặp (skill `tu-van-khach`) | Phần "Câu hỏi thường gặp" trên website |
| Chứng nhận, giấy tờ nguồn gốc | Chỉ khi có mới được viết "chứng nhận", "xuất xứ" |

Tệp Word, PDF người dùng đưa thêm: Claude Code đọc trực tiếp; không đọc được thì chạy `markitdown "tep"` để xem. PDF quét chỉ có ảnh: báo người dùng, không đoán.

### 2.3. Câu hỏi khi chưa rõ

1. Viết cho kênh nào (mặc định: các kênh ghi trong cột "Kênh đang bán" của từng sản phẩm, trong số Shopee, TikTok Shop, Website)?
2. Viết những mã nào (mặc định toàn bộ sản phẩm có Tồn kho lớn hơn 0)?
3. Có danh sách từ khóa ưu tiên không (từ Buổi 3 hoặc từ công cụ gợi ý tìm kiếm của sàn)?

## 3. Các bước

### Bước 1. Đọc và kiểm dữ liệu

1. Đọc sheet "Sản phẩm" (kèm cột "Dòng Excel" theo lệnh ở CLAUDE.md mục 2.1), sheet "Ghi chú", liệt kê các mã cần viết.
2. Với mỗi mã, lập bảng kiểm:
   - Cột bắt buộc có đủ không.
   - **Kênh cần viết** = giao của kênh người dùng yêu cầu và cột "Kênh đang bán". Ví dụ sản phẩm không có "Website" trong cột J thì không viết bản website.
   - Tồn kho bằng 0: hỏi người dùng có viết trước để chuẩn bị khi có hàng không.
   - Bảo hành (tháng) bằng 0: phần bảo hành ghi theo chính sách mục 3.1 (không được bảo hành), phần đổi trả vẫn áp dụng mục 2.
   - Ngoại lệ đổi trả theo nhóm hàng (với An Gia: bộ dao và thớt gỗ đã bóc niêm phong, mục 2.4).
3. Báo bảng kiểm cho người dùng; mã thiếu dữ liệu không giao subagent cho tới khi người dùng bổ sung hoặc đồng ý.

### Bước 2. Chốt khuôn (lần đầu dùng skill trong dự án)

Viết thử **một** sản phẩm theo khuôn `references/chuan-kenh.md`, đưa người dùng duyệt cách trình bày. Người dùng sửa gì thì ghi lại thành quy ước trong `CLAUDE.md` của dự án (mục Giọng văn, sau khi người dùng đồng ý), để các subagent dùng chung. Không sửa tệp gốc trong `01-kho-du-lieu`.

### Bước 3. Giao subagent, mỗi sản phẩm một subagent

Gọi công cụ Agent cho tất cả sản phẩm **trong cùng một lượt trả lời** để chạy song song (10 sản phẩm là 10 subagent). Bản giao việc dùng khuôn `references/giao-viec-subagent.md`, ghi rõ Mã SP, dòng Excel, kênh cần viết, đường dẫn tuyệt đối tới kho, khuôn kênh, quy ước đã duyệt ở bước 2.

Mỗi subagent ghi đúng một tệp `02-ket-qua/_tam/mo-ta-san-pham/<Mã SP>.md` theo khuôn `templates/mo-ta-mau.md`.

### Bước 4. Gộp và kiểm nhất quán

1. Đọc lại toàn bộ tệp. Kiểm:
   - Cấu trúc tiêu đề giống nhau giữa các sản phẩm cùng nhóm hàng.
   - Cùng chính sách thì cùng câu chữ, cùng số mục nguồn.
   - Không có hai sản phẩm dùng cùng một đoạn mở đầu.
2. Giao agent `soat-noi-dung` soát (có thể chia 2 đến 3 agent soát song song, mỗi agent một nhóm sản phẩm).
3. Sửa lỗi, liệt kê `02-ket-qua` lấy số tiếp theo, gộp thành `02-ket-qua/NN_mo-ta-san-pham.md`; nếu người dùng cần, xuất thêm bảng Excel (một dòng một sản phẩm, cột theo kênh) để dán vào công cụ đăng hàng loạt.

### Bước 5. Dừng chờ duyệt

Báo người dùng: số sản phẩm và số bản mô tả đã viết theo kênh, sản phẩm hoặc kênh bỏ qua và lý do, các điểm cần xác nhận, đường dẫn tuyệt đối tệp đầu ra. Không đăng lên sàn, không sửa trang sản phẩm.

Thư mục `_tam/` giữ nguyên, không xóa.

## 4. Khuôn đầu ra (tóm tắt)

Chi tiết từng kênh ở `references/chuan-kenh.md`. Mỗi sản phẩm gồm các kênh có trong "Kênh đang bán":

```
# [Mã SP] [Tên sản phẩm]
Trạng thái: Chờ duyệt | Kênh viết: [..] | Kênh bỏ qua: [.., lý do]

## Shopee
Tiêu đề: [Loại sản phẩm] [Thương hiệu] [Đặc điểm chính] [Thông số then chốt] [Công dụng]
Mô tả: mở đầu 2 câu; 4 đến 6 gạch ý lợi ích; thông số; hướng dẫn sử dụng; bảo hành, đổi trả; từ khóa
Từ khóa: [5 đến 10 cụm]

## TikTok Shop
Tiêu đề ngắn hơn bản Shopee; 3 đến 5 gạch ý; thông số then chốt; bảo hành

## Website
Thẻ tiêu đề SEO, mô tả SEO, đường dẫn; tiêu đề trang; giới thiệu; lợi ích; thông số; hướng dẫn; câu hỏi thường gặp; chính sách

## Nguồn dữ liệu
| Chi tiết | Nguồn (tệp, sheet, dòng, cột hoặc mục) |

## Ghi chú cho người duyệt
```

## 5. Ví dụ với cửa hàng An Gia

**Yêu cầu:** "Viết mô tả cả 10 sản phẩm An Gia cho các kênh đang bán."

1. Claude đọc sheet "Sản phẩm" (AG01 ở dòng 5 đến AG10 ở dòng 14) và lập bảng kiểm:
   - AG06 có Tồn kho bằng 0; Claude hỏi có viết trước không. Người dùng: vẫn viết, ghi chú "tạm hết hàng" cho người duyệt.
   - Cột "Kênh đang bán" khác nhau giữa các mã: ví dụ AG08 chỉ bán trên Shopee và Trang Facebook nên chỉ viết bản Shopee (Trang Facebook không có trang mô tả sản phẩm, dùng skill `viet-bai-dang`).
   - AG08, AG10 có Bảo hành (tháng) bằng 0: phần bảo hành ghi theo mục 3.1, nêu đổi trả theo mục 2.
   - AG05, AG08 thuộc nhóm Dao, thớt: phần đổi trả nêu ngoại lệ mục 2.4.
2. Viết thử AG01, người dùng duyệt, yêu cầu tiêu đề Shopee không viết in hoa toàn bộ. Quy ước ghi vào `CLAUDE.md`.
3. Claude gọi 9 subagent còn lại trong một lượt, mỗi subagent một mã.
4. Gộp, phát hiện AG02 và AG03 cùng mở đầu "Gian bếp gọn gàng hơn với...", yêu cầu viết lại AG03. Agent soát bắt bản AG07 ghi "tiết kiệm điện" trong khi kho không có thông tin này; bỏ câu đó.
5. Xuất `02-ket-qua/NN_mo-ta-san-pham.md`, trạng thái "Chờ duyệt".

Cấu trúc tiêu đề Shopee của AG01 (giá trị điền nguyên văn từ cột "Thông số chính", "Chất liệu" dòng 5):
`Chảo chống dính An Gia [đường kính] [chất liệu lớp phủ, đáy] dùng [các loại bếp ghi trong Thông số chính]`

## 6. Lỗi thường gặp

| Lỗi | Cách tránh |
|---|---|
| Viết bản website cho sản phẩm không bán trên website | Kênh cần viết lấy từ cột "Kênh đang bán" |
| Thêm "dùng được bếp từ" cho sản phẩm vì đa số cùng loại dùng được | Chỉ ghi khi cột "Thông số chính" có; không suy diễn |
| Ghi "bảo hành" cho sản phẩm có Bảo hành (tháng) bằng 0 | Theo sheet "Ghi chú" và chính sách mục 3.1 |
| Ghi "đổi trả 7 ngày" mà bỏ điều kiện | Trích đủ điều kiện mục 2.3 và ngoại lệ mục 2.4 |
| Ghi phí, thời gian giao trong mô tả Shopee, TikTok Shop | Chính sách mục 1: đơn trên sàn theo quy định của sàn |
| Tiêu đề nhồi từ khóa lặp lại | Mỗi từ khóa một lần; tiêu đề đọc thành câu tự nhiên |
| Ghi "đạt chứng nhận", "không độc hại tuyệt đối" không có giấy tờ | Từ cấm ở mục 6 của `02_thuong-hieu.docx`; nêu đúng chất liệu thay thế |
| Giá ghi trong phần mô tả trên sàn | Không ghi giá trong mô tả sàn (giá do hệ thống sàn quản lý) |
| Bảng thông số khác nhau giữa các kênh | Một bộ thông số từ kho, các kênh chỉ khác cách trình bày |
| Đọc Excel với dòng 1 làm tiêu đề, ra các cột "Unnamed" | Đọc với `header=3` |

## 7. Checklist trước khi giao

- [ ] Mọi thông số, chất liệu, bảo hành có nguồn ô trong kho (sheet, dòng, cột).
- [ ] Chỉ viết cho kênh có trong "Kênh đang bán"; kênh bỏ qua có ghi lý do.
- [ ] Các kênh dùng cùng một bộ dữ kiện.
- [ ] Bảo hành đúng cột H và mục 3; đổi trả đủ điều kiện mục 2, kể cả ngoại lệ 2.4.
- [ ] Không có từ cấm, không có cam kết không có căn cứ, xưng hô đúng tài liệu thương hiệu.
- [ ] Tiêu đề đọc tự nhiên, có loại sản phẩm và đặc điểm chính; từ khóa không chứa tên thương hiệu khác.
- [ ] Sản phẩm thiếu dữ liệu, tạm hết hàng đã được báo.
- [ ] Agent `soat-noi-dung` đã soát, lỗi đã sửa.
- [ ] Trạng thái "Chờ duyệt", đã báo đường dẫn tuyệt đối.

## 8. Chỗ dừng chờ người duyệt

1. Sau bước 1: duyệt bảng kiểm (mã nào viết, kênh nào).
2. Sau bước 2: duyệt khuôn với một sản phẩm viết thử.
3. Sau bước 5: duyệt toàn bộ mô tả. Người phụ trách tự dán lên Kênh Người Bán Shopee, TikTok Shop, trang quản trị website; skill không đăng, không sửa trang sản phẩm.

## Tài liệu đi kèm

- `references/chuan-kenh.md`: khuôn chi tiết Shopee, TikTok Shop, website.
- `references/giao-viec-subagent.md`: khuôn giao việc cho subagent một sản phẩm.
- `templates/mo-ta-mau.md`: khuôn tệp đầu ra một sản phẩm.
