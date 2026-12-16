---
name: opusclip-video
description: Dùng OpusClip (opus.pro) để cắt video dài như livestream bán hàng, video đánh giá sản phẩm thành nhiều clip ngắn dọc 9:16 có phụ đề; Claude hỗ trợ chuẩn bị video nguồn, chọn đoạn xử lý, chọn clip theo điểm viral và theo kho dữ liệu, soát phụ đề, viết tiêu đề, chú thích, hashtag, lập lịch đăng có duyệt. Dùng khi người dùng nói "OpusClip", "Opus Clip", "opus", "tạo video bằng opus", "cắt livestream thành clip", "cắt video dài thành video ngắn", "cắt clip viral", "điểm viral", "virality score", "làm clip ngắn từ video review", "lên lịch đăng clip". Không tự đăng, không đăng nhập hộ, không bịa tính năng hay giá của OpusClip.
---

# Cắt video dài thành clip ngắn bằng OpusClip

> **Ghi chú về tên công cụ.** Giảng viên nói "tạo video bằng opus". Skill này đang hiểu là **OpusClip** (trang `opus.pro`), công cụ cắt video dài thành clip ngắn có phụ đề. [Cần xác nhận lại] với giảng viên trước khi dạy; nếu "opus" là công cụ khác, skill này cần viết lại.

> **Thông tin OpusClip tra ngày 16/12/2026** trên trang chính thức `opus.pro/pricing` và trang trợ giúp `help.opus.pro`. Bảng đầy đủ kèm nguồn ở `references/tinh-nang-va-goi-gia.md`. Giao diện và gói giá có thể thay đổi; trước mỗi buổi học, mở lại trang chính thức để đối chiếu. Mục nào chưa tra được gắn [Cần xác nhận lại].

Skill này giúp cửa hàng tận dụng video dài đã có (livestream bán hàng, video đánh giá, video hướng dẫn) để ra nhiều clip ngắn dọc cho TikTok, Reels, YouTube Shorts, Shopee Video. OpusClip làm phần cắt, đóng khung lại theo người nói, phụ đề tự động. Claude làm phần chuẩn bị, chọn lọc, viết chữ và soát.

Nguyên tắc gốc: **OpusClip chọn đoạn theo khả năng thu hút, không biết đoạn nào nói sai giá hay hứa quá mức**. Mọi clip phải được soát với kho dữ liệu trước khi đăng.

## 1. Khi nào dùng

| Tình huống | Dùng |
|---|---|
| Có livestream bán hàng 30 đến 120 phút, muốn ra nhiều clip ngắn | Skill này |
| Có video đánh giá, hướng dẫn dài vài phút đến vài chục phút | Skill này |
| Có các clip ngắn rời và kịch bản, cần dựng thành một video | `edit-video` |
| Chưa có video, cần viết kịch bản | `kich-ban-video` |
| Video toàn cảnh sản phẩm, không có người nói | Thường cho kết quả kém, vì công cụ dựa nhiều vào lời nói; cân nhắc `edit-video` |

## 2. Dữ liệu đầu vào

| Đầu vào | Mô tả | Bắt buộc |
|---|---|---|
| Video nguồn | Tệp trên máy hoặc đường dẫn công khai (YouTube, Facebook, Google Drive...) | Có |
| Mục tiêu | Số clip cần, nền tảng đăng, sản phẩm muốn đẩy | Có |
| Kho dữ liệu | Thư mục `01-kho-du-lieu/` của dự án cửa hàng: `01_san-pham.xlsx` (sheet "Sản phẩm": `Mã SP`, `Tên sản phẩm`, `Giá bán (VNĐ)`, `Giá khuyến mãi (VNĐ)`, `Thông số chính`, `Chất liệu`, `Bảo hành (tháng)`, `Tồn kho`, `Kênh đang bán`; sheet "Ghi chú": thời hạn khuyến mãi), `02_thuong-hieu.docx`, `03_chinh-sach-ban-hang.pdf` | Có, để soát |
| Tài khoản OpusClip | Người dùng **tự tạo, tự đăng nhập**; chọn gói phù hợp | Có |
| Logo, font, màu | Theo `02_thuong-hieu.docx` mục 5 (An Gia: xanh rêu `#2F5D50`, kem sữa `#F4EFE6`, cam đất `#D9822B`, font Be Vietnam Pro; logo `logo-an-gia.png` là tệp giả định, cần tệp thật), để tạo mẫu thương hiệu (brand template) | Nên có |

Claude không nhận mật khẩu, không đăng nhập thay người dùng, không tự mua gói.

## 3. Quy trình

### Bước 1. Chuẩn bị video nguồn (Claude hỗ trợ)

1. **Kiểm tra quyền**: video do cửa hàng sở hữu. Không dùng video của đối thủ, video tải về từ kênh khác.
2. **Kiểm tra thông tin cá nhân**: livestream thường hiện tên, số điện thoại, địa chỉ khách trong bình luận hoặc khi chốt đơn. Ghi lại các mốc thời gian có thông tin này để loại hoặc che sau.
3. **Kiểm tra thông tin hết hạn**: giá khuyến mãi, mã giảm giá chỉ đúng trong ngày livestream. Ghi các mốc thời gian nhắc giá, khuyến mãi để đối chiếu cột `Giá khuyến mãi (VNĐ)` và thời hạn ở sheet "Ghi chú" của `01_san-pham.xlsx` ở bước 4.
4. **Cắt bớt phần không dùng** (tùy chọn): phần chờ đầu livestream, phần chốt đơn đọc thông tin khách. Có thể dùng thanh chọn đoạn xử lý (Processing timeframe) của OpusClip, hoặc cắt trước trên máy bằng ffmpeg (không mã hóa lại, nhanh):
   ```
   ffmpeg -ss 00:05:00 -to 00:52:30 -i "livestream-goc.mp4" -c copy "livestream-cat.mp4"
   ```
   Cắt bớt cũng giảm số phút bị tính phí (OpusClip tính theo phút video gốc đưa vào xử lý, xem mục 4). Không sửa, không xóa tệp gốc.
5. **Tóm tắt nội dung** (nếu có bản ghi lời nói hoặc người dùng mô tả): Claude lập bảng mốc thời gian, chủ đề từng đoạn, sản phẩm được nhắc, để bước 4 chọn clip có căn cứ.

**Điểm dừng 1**: người dùng xác nhận đoạn video sẽ đưa vào xử lý và các mốc cần loại.

### Bước 2. Tải video lên và đặt thông số (người dùng thao tác, Claude hướng dẫn)

Thứ tự thao tác chung (tên nút có thể khác trên giao diện hiện tại):
1. Đăng nhập OpusClip, tải tệp lên hoặc dán đường dẫn công khai.
2. Chọn ngôn ngữ video là tiếng Việt. Theo trang trợ giúp, tiếng Việt đang ở mức thử nghiệm (beta): biểu tượng cảm xúc, từ khóa tô sáng có thể chưa chính xác, nên phải soát phụ đề kỹ.
3. Chọn **tỉ lệ 9:16** cho TikTok, Reels, Shorts, Shopee Video.
4. Chọn **thời lượng clip**: mặc định "Auto (0m-3m)". Với video bán hàng, nên chọn khoảng ngắn nhất hiện có quanh 15 đến 60 giây nếu danh sách có; các mức cụ thể trong danh sách [Cần xác nhận lại].
5. Chọn **đoạn xử lý** nếu chưa cắt ở bước 1.
6. Chọn mẫu thương hiệu (logo, font, màu phụ đề) nếu đã tạo.
7. Chọn mô hình cắt (trang trợ giúp nhắc hai mô hình ClipAnything và ClipBasic). ClipAnything cho phép nhập mô tả đoạn cần tìm, ví dụ "đoạn hướng dẫn vệ sinh chảo chống dính", "đoạn so sánh chảo trên bếp từ". Phạm vi gói được dùng từng mô hình [Cần xác nhận lại].

### Bước 3. Nhận danh sách clip

OpusClip trả về danh sách clip. Theo trang trợ giúp, số clip phụ thuộc độ dài video, ví dụ video 30 đến 60 phút thường cho khoảng 23 đến 32 clip. Ở gói Starter, Pro, mỗi clip có **điểm viral** (Virality Score) từ 0 đến 99, chấm theo bốn mặt: câu mở đầu (Hook), mạch nội dung (Flow), giá trị (Value), xu hướng (Trend). Gói Free không xem được điểm này.

Người dùng chép cho Claude danh sách clip theo khuôn `templates/danh-sach-clip.md` (tiêu đề OpusClip gợi ý, thời lượng, điểm viral, mốc thời gian trong video gốc, lời nói chính), hoặc chụp màn hình danh sách.

### Bước 4. Chọn clip (Claude hỗ trợ)

Điểm viral chỉ là một tiêu chí. Claude chấm thêm theo bảng sau và xếp hạng:

| Tiêu chí | Câu hỏi | Loại ngay nếu |
|---|---|---|
| Điểm viral | Điểm OpusClip cao hay thấp | Không loại chỉ vì điểm thấp |
| Gắn sản phẩm | Clip nói về sản phẩm nào (AG01 đến AG10), có trong `01_san-pham.xlsx` không, kênh định đăng có trong cột `Kênh đang bán` không | Sản phẩm không có trong kho; cột `Tồn kho` bằng 0 thì tạm hoãn đăng (theo `03_chinh-sach-ban-hang.pdf` mục 1.6, An Gia không nhận đặt trước) |
| Đúng sự thật | Giá, thông số, công dụng trong clip có khớp kho không | Nói sai giá, sai thông số, công dụng không có căn cứ |
| Khuyến mãi | Clip có nhắc giá giảm, mã giảm giá không | Giá nói trong clip khác cột `Giá khuyến mãi (VNĐ)`, hoặc ngày đăng đã quá hạn ghi ở sheet "Ghi chú", hoặc mã giảm giá không có trong kho |
| Thông tin cá nhân | Có tên, số điện thoại, địa chỉ khách không | Có và không che được |
| Từ cấm | Có "tốt nhất", "rẻ nhất", "100%", hạ thấp đối thủ không | Có và không cắt bỏ được |
| Câu mở đầu | 03 giây đầu có nêu nỗi lo hoặc kết quả không | Mở đầu bằng chào hỏi dài: đề xuất chỉnh điểm bắt đầu |
| Trọn ý | Clip có kết thúc trọn câu không | Cắt giữa câu: đề xuất chỉnh điểm kết thúc |

Đầu ra: bảng xếp hạng clip theo `templates/danh-sach-clip.md`, cột "Quyết định" (Giữ, Chỉnh, Loại) kèm lý do.

**Điểm dừng 2**: người dùng chọn clip giữ lại.

### Bước 5. Chỉnh clip và phụ đề (người dùng thao tác trong OpusClip, Claude soát)

- Chỉnh điểm bắt đầu, kết thúc theo đề xuất ở bước 4.
- **Soát phụ đề**: người dùng chép bản phụ đề (hoặc chụp màn hình) cho Claude. Claude đối chiếu chính tả tiếng Việt có dấu, tên sản phẩm, con số với kho. Trang trợ giúp hướng dẫn sửa chữ bằng cách chọn từ hoặc câu rồi bấm Edit; đổi font, cỡ, màu, viền, bóng ở thẻ Captions; đổi vị trí ở thẻ Brand hoặc kéo trên khung hình.
- Font phụ đề phải hiển thị đủ dấu tiếng Việt; thử với các chữ "ặ, ữ, ợ, ỹ".
- Che hoặc cắt đoạn có thông tin cá nhân của khách.
- Màu phụ đề, logo, font theo `02_thuong-hieu.docx` mục 5; xưng hô trong tiêu đề theo mục 4 ("An Gia", "anh/chị").

### Bước 6. Viết tiêu đề, chú thích, hashtag (Claude)

Cho mỗi clip giữ lại, theo khuôn `templates/chu-thich-dang-bai.md`:
- **Tiêu đề trên clip** (nếu dùng): tối đa khoảng 8 chữ, nêu nỗi lo hoặc kết quả.
- **Chú thích bài đăng** theo từng nền tảng, theo giọng văn, xưng hô, từ cấm ở `02_thuong-hieu.docx` mục 3, 4, 6; chỉ nhắc khuyến mãi khi cột `Giá khuyến mãi (VNĐ)` có giá trị và còn hạn vào ngày đăng.
- **Hashtag**: 03 đến 05 hashtag, gồm tên thương hiệu, nhóm hàng, nhu cầu. Không dùng hashtag không liên quan để câu lượt xem.
- **Lời kêu gọi**: dẫn về giỏ hàng, trang sản phẩm; không hứa điều kho không có.

OpusClip cũng tự sinh mô tả và hashtag khi lên lịch; nếu dùng, Claude vẫn soát lại theo các quy tắc trên.

### Bước 7. Soát cuối

- Chạy checklist mục 7.
- Gọi agent `soat-noi-dung` cho tiêu đề, chú thích, hashtag.
- Ghi tệp `02-ket-qua/NN_opusclip-[ten-video].md` với dòng `Trạng thái: Chờ duyệt`.

**Điểm dừng 3**: người phụ trách duyệt từng clip và từng chú thích.

### Bước 8. Xuất và lên lịch đăng (người dùng thao tác)

Hai cách, tùy gói:

| Cách | Khi nào | Lưu ý |
|---|---|---|
| Tải clip về máy rồi đăng | Mọi gói; bắt buộc với Shopee Video (không thấy trong danh sách nền tảng của bộ lên lịch OpusClip ngày tra) | Gói Free có hình mờ (watermark) và giới hạn thời gian xuất; đăng qua quy trình có bước xác nhận |
| Đăng hoặc lên lịch ngay trong OpusClip | Starter: đăng lên YouTube Shorts, TikTok, Instagram, chưa có bộ lên lịch. Pro: có bộ lên lịch cho YouTube Shorts, TikTok, Instagram, Facebook, LinkedIn, X, Pinterest, Threads, Bluesky | Người dùng tự kết nối tài khoản mạng xã hội. Đăng lên X tốn thêm 3 tín dụng mỗi clip mỗi tài khoản theo trang trợ giúp |

Claude đề xuất lịch đăng (ví dụ 01 clip mỗi ngày trong 2 tuần, giờ đăng theo kế hoạch của `content-plan`), **không tự bấm đăng, không tự lên lịch**. Lịch đăng và nội dung từng bài phải được người phụ trách xác nhận rõ ràng.

## 4. Gói và chi phí (tóm tắt, tra ngày 16/12/2026)

| Gói | Giá hiển thị trên `opus.pro/pricing` | Lượng xử lý mỗi tháng (trang trợ giúp "Plans and credits") |
|---|---|---|
| Free | 0 USD | 60 tín dụng, làm mới mỗi tháng, không cộng dồn |
| Starter | 15 USD mỗi tháng | 150 phút xử lý |
| Pro | 29 USD mỗi tháng | 300 phút xử lý mỗi tháng (gói tháng) hoặc 3.600 mỗi năm (gói năm) |
| Business | Liên hệ (Custom) | Không công bố |

- Cách tính: 1 tín dụng cho mỗi phút video gốc đưa vào xử lý; video dưới 1 phút làm tròn lên 1 phút; phần lẻ phút làm tròn xuống (trang trợ giúp "How are credits consumed").
- Giá gói năm, giá quy đổi tiền Việt, thuế: [Cần xác nhận lại].
- Quan hệ giữa "tín dụng" và "phút xử lý" của các gói trả phí: trang trợ giúp dùng hai đơn vị, không nêu cách quy đổi. [Cần xác nhận lại].

Ví dụ tính (theo cách tính trên): livestream 90 phút, cắt bớt còn 47 phút 30 giây trước khi đưa vào, tốn 47 tín dụng thay vì 90.

Chi phí là của người dùng: Claude báo ước tính trước khi người dùng xử lý video dài, không tự chọn gói.

## 5. Ví dụ An Gia (minh họa)

Video nguồn: livestream 75 phút của An Gia giới thiệu bộ nồi, chảo, hộp đựng thực phẩm. Mục tiêu: 10 clip cho TikTok và Reels trong 2 tuần, ưu tiên `AG01 Chảo chống dính đáy từ 26 cm`.

Bước 1, Claude lập bảng mốc (minh họa):

| Mốc | Nội dung | Sản phẩm | Ghi chú |
|---|---|---|---|
| 00:00 đến 04:50 | Chờ người xem vào | | Loại |
| 04:50 đến 18:20 | Giới thiệu chảo, đặt lên bếp từ, nêu kích thước, chất liệu | AG01 | Giữ |
| 31:10 đến 33:40 | Đọc tên, địa chỉ khách chốt đơn | | Loại, có thông tin cá nhân |
| 52:00 đến 55:30 | Nhắc mã giảm giá trong ngày | | Kho không có mã giảm giá; loại |

Bước 4, trích bảng chọn clip (điểm viral là số OpusClip trả về, ở đây để trống):

| Clip | Thời lượng | Điểm viral | Sản phẩm | Đúng kho | Quyết định | Lý do |
|---|---|---|---|---|---|---|
| "Đặt lên bếp từ là nấu được" | 0:32 | [điểm] | AG01 | Khớp `01_san-pham.xlsx`, dòng 5, cột F | Giữ | Mở đầu bằng kết quả |
| "Chảo này dùng cả đời" | 0:41 | [điểm] | AG01 | Không có căn cứ | Loại | "Bền trọn đời" là từ cấm (`02_thuong-hieu.docx` mục 6); kho chỉ ghi thời hạn ở cột H `Bảo hành (tháng)` |
| "Hôm nay giảm giá sâu" | 0:25 | [điểm] | Nhiều | Không đối chiếu được với cột E | Loại | Giá trong livestream không khớp kho hoặc đã hết hạn |

## 6. Lỗi thường gặp

| Lỗi | Cách tránh |
|---|---|
| Đăng clip điểm viral cao nhưng nói sai giá hoặc hứa quá mức | Bước 4 luôn đối chiếu kho, điểm viral chỉ là một tiêu chí |
| Clip nhắc khuyến mãi đã hết hạn | Ghi mốc khuyến mãi ở bước 1, loại hoặc cắt ở bước 4 |
| Lộ tên, số điện thoại, địa chỉ khách trong livestream | Ghi mốc ở bước 1, loại đoạn đó khỏi phần xử lý |
| Phụ đề tiếng Việt sai dấu, sai tên sản phẩm | Tiếng Việt đang ở mức thử nghiệm; soát từng clip ở bước 5 |
| Tốn tín dụng vì đưa cả video dài vào | Cắt phần không dùng ở bước 1 |
| Dùng gói Free cho clip đăng chính thức | Gói Free có hình mờ; cân nhắc gói trả phí hoặc dùng để thử |
| Đăng thẳng từ OpusClip mà chưa duyệt | Tuân thủ điểm dừng 3, không tự đăng |
| Dùng video không thuộc quyền của cửa hàng | Kiểm tra quyền ở bước 1 |
| Ghi giá, tính năng OpusClip theo trí nhớ | Mở lại trang chính thức, cập nhật `references/tinh-nang-va-goi-gia.md`, ghi ngày tra |

## 7. Checklist

- [ ] Đã xác nhận với giảng viên "opus" là OpusClip.
- [ ] Video nguồn thuộc quyền của cửa hàng.
- [ ] Đã loại các đoạn có thông tin cá nhân của khách.
- [ ] Đã ghi và xử lý các đoạn nhắc giá, khuyến mãi.
- [ ] Ước tính tín dụng đã báo người dùng trước khi xử lý.
- [ ] Tỉ lệ 9:16, ngôn ngữ tiếng Việt.
- [ ] Mỗi clip giữ lại: đúng kho, không từ cấm, trọn ý, phụ đề đúng chính tả.
- [ ] Font phụ đề hiển thị đủ dấu tiếng Việt; logo, màu theo `02_thuong-hieu.docx`.
- [ ] Tiêu đề, chú thích, hashtag qua agent `soat-noi-dung`.
- [ ] Lịch đăng do người phụ trách xác nhận; không tự đăng, không tự lên lịch.
- [ ] Thông tin gói, giá OpusClip trong tài liệu dạy đã tra lại, có ngày tra.

## 8. Điểm dừng để người duyệt

| Điểm dừng | Người duyệt quyết định |
|---|---|
| Sau bước 1 | Đoạn video đưa vào xử lý, đoạn loại; chi phí ước tính |
| Sau bước 4 | Clip giữ, chỉnh, loại |
| Sau bước 7 | Duyệt từng clip, chú thích, hashtag |
| Trước bước 8 | Lịch đăng, nền tảng, tài khoản đăng |

## 9. Tài liệu đi kèm

- `references/tinh-nang-va-goi-gia.md`: bảng tính năng, gói giá OpusClip tra ngày 16/12/2026, nguồn từng dòng, các mục [Cần xác nhận lại].
- `templates/danh-sach-clip.md`: khuôn danh sách clip và bảng chọn clip.
- `templates/chu-thich-dang-bai.md`: khuôn tiêu đề, chú thích, hashtag, lịch đăng.
