---
name: tu-van-khach
description: Tư vấn và chăm sóc khách hàng cho cửa hàng trực tuyến chỉ dựa trên kho dữ liệu: xây bộ câu hỏi thường gặp, soạn mẫu trả lời bình luận công khai, tin nhắn (Messenger, TikTok, Shopee Chat), xử lý phàn nàn, trả lời một câu hỏi cụ thể của khách. Thông tin không có trong kho thì nói rõ là chưa có và chuyển người phụ trách, không đoán. Dùng khi người dùng nói "trả lời khách", "trả lời bình luận", "soạn tin nhắn cho khách", "khách hỏi giá", "khách phàn nàn", "xử lý khiếu nại", "bộ câu hỏi thường gặp", "FAQ cửa hàng", "kịch bản tư vấn", "/tu-van-khach".
---

# tu-van-khach: câu hỏi thường gặp, trả lời bình luận, tin nhắn, phàn nàn

Skill này giúp cửa hàng trả lời khách nhanh, đúng, cùng một giọng trên mọi kênh. Nguyên tắc cốt lõi: **chỉ trả lời theo kho dữ liệu**. Khi kho không có thông tin, câu trả lời nói rõ cửa hàng sẽ kiểm tra và phản hồi lại, đồng thời báo người phụ trách. Một câu trả lời sai về giá, bảo hành hay đổi trả gây thiệt hại lớn hơn một câu trả lời chậm.

Skill chỉ soạn bản nháp. Người phụ trách đọc, sửa nếu cần và tự gửi.

## 1. Khi nào dùng

Skill có bốn chế độ:

| Chế độ | Khi nào | Đầu ra |
|---|---|---|
| 1. Bộ câu hỏi thường gặp | Thiết lập lần đầu, hoặc khi kho thay đổi | `02-ket-qua/NN_cau-hoi-thuong-gap.md` |
| 2. Mẫu trả lời | Cần bộ câu trả lời dùng lại cho bình luận, tin nhắn | `02-ket-qua/NN_mau-tra-loi-khach.md` |
| 3. Trả lời tình huống | Người dùng dán bình luận hoặc tin nhắn cụ thể của khách | Bản nháp trong chat, kèm nguồn |
| 4. Xử lý phàn nàn | Khách phàn nàn, đánh giá thấp, yêu cầu đổi trả, hoàn tiền | Bản nháp trả lời và hướng xử lý nội bộ |

**Không dùng khi:**
- Viết bài đăng: dùng `viet-bai-dang`.
- Viết mô tả sản phẩm: dùng `mo-ta-san-pham`.
- Gửi tin nhắn, bình luận thay người dùng: skill không gửi.

## 2. Dữ liệu đầu vào

Cấu trúc kho, cách đọc từng tệp, quy ước ghi nguồn: xem `CLAUDE.md` của dự án (mẫu: `templates/CLAUDE.md` của bộ skill).

### 2.1. Bắt buộc (trong `01-kho-du-lieu`)

| Tệp | Lấy gì | Thiếu thì |
|---|---|---|
| `01_san-pham.xlsx`, sheet "Sản phẩm" (đọc với `header=3`) | Tên sản phẩm, Giá bán, Giá khuyến mãi, Thông số chính, Chất liệu, Bảo hành (tháng), Tồn kho, Kênh đang bán | Không trả lời câu hỏi về sản phẩm; báo người dùng |
| `01_san-pham.xlsx`, sheet "Ghi chú" | Thời hạn giá khuyến mãi; ý nghĩa Bảo hành bằng 0, Tồn kho bằng 0, giá đã gồm VAT | Không nêu giá khuyến mãi khi chưa rõ thời hạn |
| `03_chinh-sach-ban-hang.pdf` | Giao hàng (mục 1), đổi trả (mục 2), bảo hành (mục 3), thanh toán (mục 4) | Mọi câu hỏi về chính sách trả lời bằng mẫu "chưa có thông tin" và báo người phụ trách |
| `02_thuong-hieu.docx` | Giọng văn (mục 3), xưng hô (mục 4), từ cấm (mục 6) | Hỏi người dùng cách xưng hô với khách |

### 2.2. Nên có

| Tệp | Dùng cho |
|---|---|
| Kết quả nghiên cứu Buổi 3 (bình luận đã thu thập, chân dung khách hàng) | Biết khách hay hỏi gì để xây bộ câu hỏi |
| Lịch sử tin nhắn, bình luận cũ (xuất ra Excel, CSV, ảnh chụp) | Câu hỏi thật của khách; cách cửa hàng từng trả lời |
| Danh sách người phụ trách và kênh liên hệ nội bộ | Chuyển tiếp các trường hợp vượt thẩm quyền |

Tệp Word, PDF người dùng đưa thêm: Claude Code đọc trực tiếp; không đọc được thì chạy `markitdown "tep"` để xem. Ảnh chụp tin nhắn: đọc nội dung, không chép số điện thoại, địa chỉ của khách vào tệp đầu ra.

### 2.3. Câu hỏi khi thiếu

1. Ai là người được quyết định đổi trả, hoàn tiền? Liên hệ nội bộ thế nào?
2. Thời gian phản hồi cửa hàng cam kết với khách (nếu có)?
3. Có câu nào cửa hàng tuyệt đối không nói với khách?

## 3. Các bước

### Chế độ 1. Bộ câu hỏi thường gặp

1. Đọc toàn bộ kho. Nếu có bình luận, tin nhắn cũ, gom các câu hỏi thật theo nhóm.
2. Lập danh sách câu hỏi theo 7 nhóm trong `references/nhom-cau-hoi.md`: sản phẩm, giá và ưu đãi, đặt hàng và thanh toán, giao hàng, đổi trả, bảo hành, sử dụng và bảo quản.
3. Với mỗi câu hỏi, viết câu trả lời **chỉ từ kho**, ghi nguồn (tệp, sheet, dòng, cột hoặc số mục). Câu hỏi kho không trả lời được: ghi `Tài liệu không đề cập`, đưa vào danh sách "Cần cửa hàng bổ sung thông tin".
4. Câu hỏi về từng sản phẩm: danh mục lớn thì chia subagent theo nhóm hàng chạy song song; danh mục 10 sản phẩm như An Gia thì làm trực tiếp.
5. Giao agent `soat-noi-dung` soát, sửa lỗi, ghi tệp, trạng thái "Chờ duyệt".

### Chế độ 2. Mẫu trả lời

Soạn theo khuôn `references/mau-tra-loi.md`, mỗi tình huống có hai bản: **bình luận công khai** (ngắn, không hỏi thông tin cá nhân, mời nhắn tin) và **tin nhắn riêng** (đầy đủ, có thể hỏi mã đơn hàng). Chỗ cần điền ghi rõ cột hoặc mục nguồn để người dùng thay đúng.

### Chế độ 3. Trả lời tình huống

1. Đọc câu của khách. Xác định: kênh (bình luận hay tin nhắn; đơn trên sàn hay đơn website, Trang Facebook), câu hỏi chính, sản phẩm liên quan, cảm xúc của khách.
2. Tra kho theo thứ tự: sản phẩm có trong danh mục không, **Tồn kho**, rồi mới tới giá, thông số, chính sách. Sản phẩm Tồn kho bằng 0 phải báo trước tiên.
3. Chia ba trường hợp:
   - **Kho có đủ:** trả lời ngắn, đúng con số, đủ điều kiện, theo giọng thương hiệu.
   - **Kho có một phần:** trả lời phần có, nói rõ phần còn lại cửa hàng sẽ kiểm tra.
   - **Kho không có:** dùng mẫu "chưa có thông tin" (mục 4.3), ghi việc cần người phụ trách trả lời.
4. Bình luận công khai có hỏi tình trạng đơn, thông tin cá nhân: trả lời phần chung, mời khách nhắn tin riêng.
5. Đưa bản nháp kèm bảng nguồn. Không gửi.

### Chế độ 4. Xử lý phàn nàn

Theo quy trình 5 bước trong `references/xu-ly-phan-nan.md`:
1. Ghi nhận và cảm ơn khách đã phản hồi.
2. Xin lỗi về trải nghiệm (không kết luận lỗi khi chưa kiểm tra).
3. Đề nghị thông tin cần để kiểm tra (mã đơn hàng, ảnh hoặc video) qua tin nhắn riêng.
4. Nêu hướng xử lý **đúng chính sách trong kho**, đủ điều kiện; không hứa đền bù, quà tặng ngoài chính sách.
5. Hẹn phản hồi theo cam kết của cửa hàng (nếu có), chuyển người phụ trách.

Các trường hợp **bắt buộc chuyển người phụ trách**, skill chỉ soạn câu ghi nhận ban đầu:
- Yêu cầu hoàn tiền, đền bù, đổi trả ngoài điều kiện chính sách.
- Phản ánh về an toàn: bỏng, cháy nổ, vỡ, chập điện, nghi ngộ độc.
- Khách đe dọa đăng tải, khiếu nại lên cơ quan chức năng, báo chí, hoặc dùng lời lẽ xúc phạm.
- Nghi ngờ hàng giả, hàng không đúng mô tả.
- Đánh giá 1 sao trên sàn kèm nội dung nghiêm trọng.

## 4. Khuôn đầu ra

### 4.1. Bộ câu hỏi thường gặp

Khuôn tệp: `templates/cau-hoi-thuong-gap-mau.md`. Mỗi câu gồm câu hỏi (giữ cách khách hỏi), câu trả lời, nguồn; cuối tệp là bảng "Cần cửa hàng bổ sung thông tin".

### 4.2. Trả lời tình huống (chế độ 3, 4)

```
Kênh: [bình luận / tin nhắn; sàn / website, Trang Facebook] | Loại: [hỏi thông tin / phàn nàn] | Mức độ: [thường / cần chuyển người phụ trách / khẩn]

Bản nháp trả lời:
[..]

Nguồn:
| Chi tiết | Nguồn |

Việc nội bộ (nếu có): [ai cần làm gì]
```

### 4.3. Mẫu "chưa có thông tin" (xưng hô theo An Gia)

Bình luận: `Dạ, An Gia cảm ơn anh/chị đã quan tâm. Thông tin này An Gia cần kiểm tra lại cho chính xác, anh/chị vui lòng nhắn tin cho Trang để An Gia phản hồi ạ.`

Tin nhắn: `Dạ, câu hỏi này An Gia chưa có thông tin chính xác để trả lời ngay. An Gia xin phép kiểm tra và phản hồi lại anh/chị. An Gia cảm ơn anh/chị.`

Cửa hàng khác thay xưng hô theo tài liệu thương hiệu của mình.

## 5. Ví dụ với cửa hàng An Gia

Các tình huống dưới đây trùng chủ đề với bộ câu hỏi kiểm chứng của Buổi 1; câu trả lời minh họa cấu trúc, con số điền nguyên văn từ kho.

**Tình huống 1, bình luận:** "Chảo chống dính 26 cm giá bao nhiêu, cho vào lò nướng được không?"

Claude tra sheet "Sản phẩm": AG01 ở dòng 5, Tồn kho lớn hơn 0; có Giá bán (cột D), Giá khuyến mãi (cột E) và thời hạn ở sheet "Ghi chú"; cột "Thông số chính" ghi các loại bếp dùng được, không nhắc lò nướng.

```
Dạ, chảo [Tên sản phẩm AG01] có giá [cột D] đồng, đang ưu đãi còn [cột E] đồng đến hết [thời hạn ở sheet "Ghi chú"] ạ. Về việc dùng trong lò nướng, An Gia xin phép kiểm tra lại thông tin chính xác và nhắn tin cho anh/chị ạ.
```
Việc nội bộ: bổ sung thông tin dùng trong lò nướng (nếu có từ nhà sản xuất). Nếu ngày trả lời đã quá thời hạn khuyến mãi thì bỏ vế "đang ưu đãi".

**Tình huống 2, tin nhắn:** "Tôi ở Đà Nẵng, muốn đặt máy xay sinh tố 1,5 lít qua website, phí ship bao nhiêu?"

Claude tra: AG06 ở dòng 10 có Tồn kho bằng 0; chính sách mục 1.6: tạm hết hàng, không nhận đặt trước. Câu trả lời báo hết hàng trước, sau đó mới nêu thông tin giao hàng tham khảo (mục 1.2, 1.4) nếu khách muốn biết.

```
Dạ, An Gia cảm ơn anh/chị đã quan tâm. Hiện máy xay sinh tố 1,5 lít đang tạm hết hàng và An Gia chưa nhận đặt trước ạ. Khi có hàng trở lại, đơn đặt qua website giao tới Đà Nẵng mất [thời gian mục 1.2]; đơn từ [mức mục 1.4] được miễn phí giao hàng. An Gia cảm ơn anh/chị.
```

**Tình huống 3, bình luận:** "Shop có bán máy rửa bát mini không?"

Sản phẩm không có trong sheet "Sản phẩm". Trả lời: `Dạ, hiện An Gia chưa kinh doanh máy rửa bát mini ạ. An Gia cảm ơn anh/chị đã quan tâm.` Không nêu giá, bảo hành giả định; không gợi ý sản phẩm thay thế không liên quan.

**Tình huống 4, tin nhắn phàn nàn:** "Tôi nhận bộ nồi bị móp, giao hàng kiểu gì vậy?"

Chính sách mục 2.1 (thời hạn đổi trả), 2.2 (hư hỏng khi vận chuyển: đổi mới hoặc hoàn tiền, An Gia chịu phí vận chuyển hai chiều).

```
Dạ, An Gia rất tiếc khi bộ nồi đến tay anh/chị không còn nguyên vẹn, và cảm ơn anh/chị đã báo cho An Gia.
Anh/chị vui lòng gửi giúp An Gia mã đơn hàng, ảnh chụp vết móp và ảnh thùng hàng khi nhận để An Gia kiểm tra.
Theo chính sách của An Gia, sản phẩm hư hỏng khi vận chuyển được đổi sản phẩm mới hoặc hoàn tiền, An Gia chịu phí vận chuyển hai chiều, áp dụng trong [thời hạn mục 2.1] kể từ ngày nhận hàng.
An Gia sẽ phản hồi anh/chị ngay sau khi kiểm tra.
```
Việc nội bộ: người phụ trách kiểm tra đơn, xác nhận hình thức đổi hay hoàn tiền.

## 6. Lỗi thường gặp

| Lỗi | Cách tránh |
|---|---|
| Gọi khách "bạn", xưng "shop", "mình" | Theo mục 4 của `02_thuong-hieu.docx` |
| Trả lời phí giao cho sản phẩm đang hết hàng | Kiểm Tồn kho trước tiên (đúng điểm soát của câu kiểm chứng Buổi 1) |
| Đoán "dùng được lò nướng ạ" vì đa số cùng loại dùng được | Kho không ghi thì dùng mẫu "chưa có thông tin" |
| Trả lời "đổi trả trong 7 ngày" mà bỏ điều kiện chưa qua sử dụng | Trích đủ mục 2.3, 2.4 |
| Áp bảng phí giao hàng cho đơn Shopee, TikTok Shop | Chính sách mục 1: đơn trên sàn theo quy định của sàn |
| Nêu giá khuyến mãi đã hết hạn | Đối chiếu thời hạn ở sheet "Ghi chú" với ngày trả lời |
| Hứa hoàn tiền ngoài điều kiện chính sách | Chỉ nêu hướng xử lý đúng chính sách; ngoài chính sách thì chuyển người phụ trách |
| Hỏi số điện thoại, địa chỉ khách trong bình luận công khai | Mời nhắn tin riêng |
| Tranh luận, đổ lỗi cho khách hoặc đơn vị vận chuyển | Ghi nhận, xin lỗi về trải nghiệm, kiểm tra rồi mới kết luận |
| Văn mẫu cứng nhắc, giống nhau cho mọi khách | Nhắc đúng sản phẩm, đúng vấn đề của khách |

## 7. Checklist trước khi giao

- [ ] Đã kiểm sản phẩm có trong danh mục và Tồn kho trước khi trả lời giá, giao hàng.
- [ ] Mọi con số (giá, số ngày, phí, mức miễn phí) khớp kho, có nguồn sheet, dòng, cột hoặc số mục.
- [ ] Giá khuyến mãi còn hạn ở ngày trả lời.
- [ ] Chính sách trích đủ điều kiện; phân biệt đơn trên sàn và đơn website, Trang Facebook.
- [ ] Phần kho không có đã dùng mẫu "chưa có thông tin", không đoán.
- [ ] Bình luận công khai không hỏi, không nhắc thông tin cá nhân.
- [ ] Trường hợp thuộc danh sách bắt buộc chuyển đã được đánh dấu.
- [ ] Xưng hô, giọng văn đúng `02_thuong-hieu.docx`.
- [ ] Bộ câu hỏi, mẫu trả lời dạng tệp đã qua agent `soat-noi-dung`.

## 8. Chỗ dừng chờ người duyệt

- Mọi câu trả lời là bản nháp. Người phụ trách đọc và tự gửi trên Trang Facebook, TikTok, Shopee Chat.
- Bộ câu hỏi thường gặp và mẫu trả lời chỉ đưa vào sử dụng (hoặc nạp vào công cụ trả lời tự động của nền tảng) sau khi người phụ trách đổi trạng thái thành "Đã duyệt".
- Phàn nàn thuộc danh sách bắt buộc chuyển: dừng ở câu ghi nhận ban đầu, chờ người phụ trách quyết định hướng xử lý.

## Tài liệu đi kèm

- `references/nhom-cau-hoi.md`: 7 nhóm câu hỏi và nguồn trả lời trong kho.
- `references/mau-tra-loi.md`: mẫu trả lời bình luận và tin nhắn theo tình huống.
- `references/xu-ly-phan-nan.md`: quy trình 5 bước và mức độ chuyển tiếp.
- `templates/cau-hoi-thuong-gap-mau.md`: khuôn tệp bộ câu hỏi.
