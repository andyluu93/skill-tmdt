---
name: nghien-cuu-doi-thu
description: Thu thập dữ liệu công khai trên Shopee, TikTok, Facebook về sản phẩm cạnh tranh (giá, lượt bán, đánh giá, bình luận), phân tích 03 đối thủ, gom bình luận thành nỗi lo và lý do mua, dựng chân dung khách hàng cho cửa hàng trực tuyến. Chia việc cho subagent theo từng đối thủ hoặc từng nền tảng. Dùng khi người dùng nói "nghiên cứu đối thủ", "phân tích đối thủ", "cào dữ liệu Shopee", "thu thập bình luận", "sản phẩm cạnh tranh", "đối thủ bán giá bao nhiêu", "chân dung khách hàng", "khách hàng lo gì", "nghiên cứu thị trường", "bảng 20 sản phẩm cạnh tranh", hoặc khi chuẩn bị dữ liệu Buổi 3. Tuân thủ điều khoản nền tảng, không lách captcha, không đăng nhập hộ.
---

# Nghiên cứu đối thủ và chân dung khách hàng

Skill này biến một nhóm hàng của cửa hàng thành bộ hồ sơ nghiên cứu có nguồn: bảng sản phẩm cạnh tranh, bảng phân tích 03 đối thủ, tổng hợp bình luận thành nỗi lo và lý do mua, chân dung khách hàng. Kết quả là bản nháp trong `02-ket-qua/` của dự án cửa hàng (thư mục `AI-TMDT`). Sau khi người duyệt đồng ý, báo cáo chính được chép vào `01-kho-du-lieu/` với số tiếp theo (ví dụ `04_bao-cao-doi-thu-va-chan-dung.md`, theo mục 2.4 trong `CLAUDE.md` của dự án cửa hàng) để các skill khác (`content-plan`, `mo-ta-san-pham`, `kich-ban-video`, `tu-van-khach`) dùng lại.

Nguyên tắc gốc: **chỉ ghi điều nhìn thấy trên trang công khai, kèm đường dẫn và ngày thu thập**. Con số nào không đọc được thì để trống và ghi lý do, không ước lượng.

## 1. Khi nào dùng

| Tình huống | Dùng skill này? |
|---|---|
| Sắp ra mắt sản phẩm, cần biết đối thủ bán giá bao nhiêu, lượt bán ra sao | Có |
| Cần biết khách phàn nàn gì về loại sản phẩm này để viết nội dung đánh trúng nỗi lo | Có |
| Cần chân dung khách hàng làm nền cho kế hoạch nội dung, kịch bản video | Có |
| Theo dõi định kỳ (mỗi tháng) giá và lượt bán của 03 đối thủ chính | Có, chạy lại với cùng danh sách đối thủ |
| Cần số liệu nội bộ của đối thủ (doanh thu thật, tỉ lệ chuyển đổi) | Không. Dữ liệu này không công khai; không suy đoán |
| Muốn tự động thả tim, bình luận, nhắn tin cho khách của đối thủ | Không. Ngoài phạm vi và vi phạm điều khoản nền tảng |

## 2. Dữ liệu đầu vào

Hỏi người dùng (mỗi lượt một câu, có phương án đề xuất) nếu thiếu:

1. **Nhóm hàng và sản phẩm của mình**: đọc từ `01-kho-du-lieu/01_san-pham.xlsx` (cột `Mã SP`, `Tên sản phẩm`, `Nhóm hàng`, `Giá bán (VNĐ)`). Sheet "Sản phẩm", dòng 4 là tiêu đề cột, dữ liệu AG01 đến AG10. Ví dụ An Gia: `AG01 Chảo chống dính đáy từ 26 cm` (nhóm hàng Chảo).
2. **Từ khóa tìm kiếm**: 02 đến 04 từ khóa khách thật sự gõ, ví dụ "chảo chống dính 26cm", "chảo đáy từ", "chảo không dính".
3. **Khoảng giá so sánh**: mặc định lấy cột `Giá bán (VNĐ)` của sản phẩm mình cộng trừ 40%; ghi thêm cột `Giá khuyến mãi (VNĐ)` nếu ô có giá trị (thời hạn khuyến mãi xem sheet "Ghi chú"). Người dùng nói mơ hồ ("tầm vài trăm nghìn") thì tự chọn khoảng hợp lý và nói rõ đã chọn khoảng nào.
4. **Nền tảng**: Shopee, TikTok, Facebook (mặc định cả ba).
5. **Danh sách 03 đối thủ** (tùy chọn): tên gian hàng hoặc đường dẫn. Chưa có thì bước 4 tự đề xuất 03 đối thủ từ bảng sản phẩm cạnh tranh, **dừng để người dùng chọn**.
6. **Quy mô**: mặc định theo khóa học là 20 sản phẩm cạnh tranh, khoảng 200 bình luận, 03 đối thủ.

Công cụ thu thập có thể dùng (theo thứ tự ưu tiên, xem chi tiết ở `references/nguon-du-lieu-va-tuan-thu.md`):

| Công cụ | Dùng cho | Ghi chú |
|---|---|---|
| Trình duyệt AI dùng hồ sơ Chrome đã đăng nhập của người dùng (ví dụ skill `browser-own-profile`) | Shopee theo từ khóa và khoảng giá; bình luận một video TikTok | Người dùng tự đăng nhập; gặp trang xác minh thì dừng |
| Apify (công cụ thu thập dữ liệu công khai khối lượng lớn) | Khối lượng lớn, nhiều video, nhiều trang | Cần tài khoản Apify của người dùng; chi phí theo bảng giá Apify, hỏi trước khi chạy |
| Người dùng tự xuất hoặc tự chép | Mọi nền tảng | Phương án dự phòng chắc chắn nhất |
| Bộ dữ liệu mẫu dự phòng do giảng viên phát | Giờ học khi nền tảng chặn truy cập | Ghi rõ "dữ liệu mẫu" trong báo cáo |

Không có công cụ nào kết nối được thì không cố viết mã cào trang. Chuyển sang phương án người dùng tự chép hoặc dữ liệu mẫu.

## 3. Ranh giới bắt buộc

- **Chỉ dữ liệu công khai**: trang sản phẩm, trang gian hàng, video, bài đăng ai cũng xem được. Không vào nhóm kín, không đọc tin nhắn, không dùng tài khoản người khác.
- **Không lách cơ chế bảo vệ**: gặp captcha, trang "xác minh bạn không phải robot", thông báo giới hạn truy cập thì **dừng ngay, báo người dùng**. Không giải captcha, không đổi IP, không giả dấu vân tay trình duyệt, không chạy lại liên tục.
- **Tốc độ như người dùng thật**: mỗi lần chạy giới hạn số trang; nghỉ giữa các lượt; không mở hàng chục tab song song trên cùng một nền tảng.
- **Quyền riêng tư**: tên người bình luận không đưa vào báo cáo. Ghi "Khách A", "Khách B" hoặc bỏ hẳn. Không lưu ảnh đại diện, số điện thoại, địa chỉ xuất hiện trong bình luận.
- **Bản quyền**: ảnh, video, mô tả của đối thủ chỉ dùng để phân tích, không chép vào nội dung của cửa hàng. Trích bình luận ngắn để minh họa nỗi lo là được, không chép nguyên văn số lượng lớn vào tài liệu công khai.
- **Không kết luận vượt dữ liệu**: "lượt bán" trên sàn là con số sàn hiển thị (có thể làm tròn như "1,2k"), ghi đúng như hiển thị, không quy đổi thành doanh thu.
- Không tự cài Playwright, Puppeteer hay thư viện điều khiển trình duyệt khi chưa hỏi người dùng.

## 4. Quy trình

### Bước 0. Chuẩn bị (bắt buộc)

1. Đọc `CLAUDE.md` của dự án cửa hàng, dòng sản phẩm trong `01-kho-du-lieu/01_san-pham.xlsx` và `01-kho-du-lieu/02_thuong-hieu.docx` (mục 2 Khách hàng mục tiêu, mục 6 Từ cấm).
2. Liệt kê `02-ket-qua/` để tìm số thứ tự tiếp theo (số lớn nhất cộng 1, dùng chung cho tệp và thư mục). Tạo thư mục dữ liệu thô `02-ket-qua/NN-du-lieu-tho-[nhom-hang]/` (ví dụ `06-du-lieu-tho-chao/`), gọi tắt là `<tho>` trong các bước sau.
3. Xác nhận phạm vi với người dùng bằng một đoạn ngắn: nhóm hàng, từ khóa, khoảng giá, nền tảng, quy mô, công cụ sẽ dùng.

**Điểm dừng 1**: người dùng đồng ý phạm vi mới chạy thu thập.

### Bước 1. Thu thập sản phẩm cạnh tranh trên Shopee

- Tìm theo từng từ khóa trong khoảng giá đã chốt, sắp theo "Bán chạy".
- Lấy tối đa 20 sản phẩm không trùng, mỗi sản phẩm một dòng theo khuôn `templates/bang-san-pham-canh-tranh.md`: tên, gian hàng, giá hiển thị, giá gốc nếu có, lượt bán hiển thị, điểm đánh giá, số lượt đánh giá, nơi gửi hàng, điểm nổi bật trong tiêu đề, đường dẫn, ngày thu thập.
- Lưu dạng `.csv` (UTF-8 có BOM để Excel đọc đúng tiếng Việt) và bản `.md` để đọc nhanh.

### Bước 2. Thu thập nội dung và bình luận trên TikTok, Facebook

- TikTok: 05 đến 10 video tương tác cao theo từ khóa; mỗi video ghi đường dẫn, kênh, lượt xem, lượt thích, số bình luận hiển thị, ý chính của 03 giây đầu, dạng video (đánh giá, hướng dẫn, so sánh, livestream cắt lại).
- Facebook: bài đăng công khai trên Trang của đối thủ, câu hỏi trong nhóm cộng đồng công khai liên quan đến nhóm hàng.
- Bình luận: tổng cộng khoảng 200 bình luận từ Shopee (phần đánh giá), TikTok, Facebook. Mỗi bình luận một dòng: nền tảng, nguồn (đường dẫn), nội dung đã ẩn tên, số sao nếu có, ngày.

### Bước 3. Chia việc cho subagent (khi khối lượng lớn)

Thu thập là việc độc lập, nên chia song song. Chọn **một** trong hai cách, chi tiết lời giao việc mẫu ở `references/giao-viec-subagent.md`:

| Cách chia | Khi nào | Số subagent |
|---|---|---|
| Mỗi nền tảng một subagent | Chưa có danh sách đối thủ, cần quét thị trường rộng (bước 1, 2) | 03: Shopee, TikTok, Facebook |
| Mỗi đối thủ một subagent | Đã chốt 03 đối thủ, cần hồ sơ sâu từng đối thủ (bước 5) | 03: mỗi đối thủ một subagent |

Quy tắc khi giao:
- Mỗi subagent nhận đủ bối cảnh trong lời giao việc (nhóm hàng, từ khóa, khoảng giá, khuôn đầu ra, ranh giới mục 3), vì subagent không đọc được cuộc trò chuyện.
- Mỗi subagent ghi đúng **một tệp riêng** (ví dụ `<tho>/shopee.csv`), không ghi chung tệp để tránh ghi đè.
- Hai subagent không cùng điều khiển một cửa sổ trình duyệt. Nếu công cụ trình duyệt chỉ có một phiên, cho các subagent dùng trình duyệt chạy **lần lượt**, chỉ phần phân tích chạy song song.
- Subagent gặp trang xác minh thì dừng và báo về, agent chính tổng hợp lại cho người dùng.

### Bước 4. Chọn 03 đối thủ

Từ bảng sản phẩm cạnh tranh, đề xuất 03 gian hàng theo tiêu chí: cùng khoảng giá, lượt bán cao, có mặt trên từ hai nền tảng trở lên, nhóm khách gần với mình. Trình bày bảng ngắn kèm lý do chọn.

**Điểm dừng 2**: người dùng chọn hoặc thay đối thủ.

### Bước 5. Phân tích 03 đối thủ

Theo khuôn `templates/bao-cao-doi-thu.md`, mỗi đối thủ:
- Sản phẩm chủ lực, khoảng giá, cách định giá (giá gốc gạch ngang, combo, quà tặng) đúng như trang hiển thị.
- Thông điệp chính (điều họ nhấn mạnh nhất trong tiêu đề, ảnh bìa, video).
- Dạng nội dung hiệu quả nhất (dựa trên tương tác hiển thị).
- Điểm mạnh và điểm yếu **theo lời khách** (trích từ bình luận, không phải nhận định của AI).
- Khoảng trống cửa hàng mình có thể lấp, chỉ đề xuất điều mà kho dữ liệu của mình chứng minh được.

### Bước 6. Gom bình luận thành nỗi lo và lý do mua

1. Đọc toàn bộ bình luận, gán mỗi bình luận vào một hoặc nhiều nhãn.
2. Nhãn chia hai nhóm: **Nỗi lo** (điều khiến khách ngần ngại, phàn nàn sau khi mua) và **Lý do mua** (điều khách khen, điều khiến khách quyết định).
3. Đếm số bình luận mỗi nhãn, tính tỉ lệ trên tổng số bình luận đã phân loại (ghi công thức, ví dụ "38/200 = 19,0%", làm tròn một chữ số thập phân ở bước hiển thị).
4. Mỗi nhãn kèm 01 đến 02 trích dẫn ngắn đã ẩn tên và nguồn.
5. Sắp xếp giảm dần theo số lượng; chỉ giữ nhãn có từ 03 bình luận trở lên, phần còn lại gộp vào "Khác".

### Bước 7. Chân dung khách hàng

Dựng 01 đến 02 chân dung theo khuôn ở `templates/bao-cao-doi-thu.md`, mục Chân dung. Mỗi đặc điểm phải chỉ ra căn cứ (nhãn bình luận nào, video nào). Đặc điểm không có căn cứ (tuổi, thu nhập) thì ghi `Tài liệu không đề cập` hoặc "giả định cần kiểm chứng", không tự điền.

### Bước 8. Soát và giao

- Chạy checklist ở mục 8.
- Gọi agent `soat-noi-dung` nếu báo cáo sẽ chia sẻ cho người khác.
- Ghi dòng `Trạng thái: Chờ duyệt` ở đầu mỗi tệp.

**Điểm dừng 3**: người dùng duyệt báo cáo, đổi trạng thái thành `Đã duyệt (tên, ngày)` trước khi các skill khác dùng.

## 5. Khuôn đầu ra

```
AI-TMDT\
├── 01-kho-du-lieu\                         chỉ đọc; báo cáo đã duyệt mới chép vào đây (04_...)
└── 02-ket-qua\
    ├── NN-du-lieu-tho-[nhom-hang]\         dữ liệu thô từ subagent (không sửa tay)
    │   ├── shopee.csv, shopee-danh-gia.csv
    │   ├── tiktok-video.csv, tiktok-binh-luan.csv
    │   └── facebook-bai-dang.csv, facebook-binh-luan.csv
    ├── NN_bang-san-pham-canh-tranh.csv     20 sản phẩm, UTF-8 có BOM
    ├── NN_bang-binh-luan.csv               khoảng 200 bình luận đã ẩn tên, có nhãn
    └── NN_bao-cao-doi-thu-va-chan-dung.md  báo cáo chính theo templates/bao-cao-doi-thu.md
```

Không ghi, không sửa tệp nào trong `01-kho-du-lieu/` khi người duyệt chưa đồng ý.

Khuôn chi tiết:
- `templates/bang-san-pham-canh-tranh.md`: cột của bảng sản phẩm và bảng bình luận.
- `templates/bao-cao-doi-thu.md`: báo cáo 03 đối thủ, nỗi lo, lý do mua, chân dung, bảng nguồn.

## 6. Ví dụ An Gia (dữ liệu minh họa cách trình bày)

> Các con số dưới đây chỉ minh họa định dạng, không phải số liệu thị trường. Khi chạy thật, mọi con số lấy từ trang nền tảng kèm đường dẫn và ngày thu thập.

Yêu cầu của người dùng: "Nghiên cứu đối thủ cho chảo chống dính 26 cm của An Gia."

Phạm vi Claude xác nhận:
- Sản phẩm của mình: `AG01 Chảo chống dính đáy từ 26 cm`, `01_san-pham.xlsx`, sheet "Sản phẩm", dòng 5; giá bán đọc ở cột D, giá khuyến mãi ở cột E (không chép giá vào báo cáo khi chưa cần).
- Từ khóa: "chảo chống dính 26cm", "chảo đáy từ 26cm", "chảo không dính bếp từ".
- Khoảng giá: `Giá bán (VNĐ)` của AG01 cộng trừ 40%.
- Nền tảng: Shopee, TikTok, Facebook. Quy mô: 20 sản phẩm, khoảng 200 bình luận, 03 đối thủ.
- Chia việc: 03 subagent theo nền tảng cho bước 1 và 2.

Trích bảng nỗi lo (minh họa):

| Nhóm | Nhãn | Số bình luận | Tỉ lệ | Trích dẫn (đã ẩn tên) | Nguồn |
|---|---|---|---|---|---|
| Nỗi lo | Lớp chống dính bong sau vài tháng | [số đếm] | [số đếm]/[tổng] | "Dùng được 3 tháng là tróc" | [đường dẫn], [ngày] |
| Nỗi lo | Không dùng được bếp từ dù quảng cáo có | [số đếm] | ... | ... | ... |
| Lý do mua | Nhẹ, cầm không mỏi tay | [số đếm] | ... | ... | ... |
| Lý do mua | Rửa nhanh, không bám dầu | [số đếm] | ... | ... | ... |

Gợi ý khai thác (chỉ khi kho của An Gia chứng minh được): cột `Thông số chính` của AG01 ghi dùng được bếp từ, bếp gas, bếp hồng ngoại, nên nỗi lo "không dùng được bếp từ" trả lời được bằng thông số. Nỗi lo "tróc lớp chống dính" chỉ trả lời bằng đúng số tháng ở cột `Bảo hành (tháng)` và điều kiện bảo hành ở `03_chinh-sach-ban-hang.pdf` mục 3, kể cả các trường hợp không bảo hành ở mục 3.4 (lớp chống dính trầy xước do dùng sai cách); không hứa "bền trọn đời" (từ cấm theo `02_thuong-hieu.docx` mục 6).

Đối chiếu chân dung: `02_thuong-hieu.docx` mục 2 đã có hai chân dung giả định của cửa hàng (chị Lan, nội trợ; Minh, người trẻ ở riêng). Báo cáo nghiên cứu ghi rõ chân dung nào được bình luận thực tế củng cố, điểm nào khác với giả định, không tự sửa tệp thương hiệu.

## 7. Lỗi thường gặp

| Lỗi | Hậu quả | Cách tránh |
|---|---|---|
| Ghi "lượt bán 1,2k" thành "1.200 sản phẩm" rồi nhân giá ra doanh thu | Kết luận sai, không có căn cứ | Ghi đúng như trang hiển thị; không tính doanh thu |
| Không ghi ngày thu thập | Giá, lượt bán thay đổi hằng ngày, không đối chiếu được | Mỗi dòng có cột `ngay_thu_thap` |
| Gặp captcha thì chạy lại liên tục | Tài khoản bị khóa, vi phạm điều khoản | Dừng ở lần đầu gặp, báo người dùng |
| Gộp bình luận quảng cáo, bình luận rác vào phân tích | Nỗi lo bị lệch | Loại bình luận chỉ có ký tự, chỉ gắn thẻ người khác, quảng cáo |
| Chân dung khách hàng tự điền tuổi, thu nhập | Bịa số liệu | Chỉ ghi đặc điểm có căn cứ; phần còn lại ghi "giả định cần kiểm chứng" |
| Hai subagent ghi chung một tệp | Mất dữ liệu | Mỗi subagent một tệp riêng trong thư mục dữ liệu thô |
| Đưa tên người bình luận vào báo cáo | Vi phạm quyền riêng tư | Ẩn tên ngay ở bước thu thập |
| Đề xuất "nói mình tốt hơn đối thủ X" | Vi phạm luật cấm hạ thấp đối thủ trong `CLAUDE.md` của dự án cửa hàng và `02_thuong-hieu.docx` mục 3 | Chỉ đề xuất điểm mạnh của chính mình có căn cứ trong kho |
| Lấy 20 sản phẩm toàn của cùng một gian hàng | Bảng không đại diện thị trường | Tối đa 03 sản phẩm mỗi gian hàng |

## 8. Checklist trước khi giao

- [ ] Phạm vi (từ khóa, khoảng giá, nền tảng, quy mô) đã được người dùng đồng ý.
- [ ] Mỗi dòng dữ liệu có đường dẫn nguồn và ngày thu thập.
- [ ] Không có tên, ảnh, số điện thoại của người bình luận.
- [ ] Con số ghi đúng như trang hiển thị; không có số ước lượng.
- [ ] Mỗi tỉ lệ có công thức (tử số, mẫu số).
- [ ] 03 đối thủ do người dùng chọn hoặc xác nhận.
- [ ] Đề xuất khai thác chỉ dựa trên thông tin có trong kho dữ liệu của cửa hàng.
- [ ] Không có từ cấm, không hạ thấp đối thủ.
- [ ] Ghi rõ phần nào là dữ liệu mẫu (nếu dùng bộ dự phòng).
- [ ] Tệp đặt tên `NN_...`, dòng đầu `Trạng thái: Chờ duyệt`.
- [ ] Đã báo người dùng: số trang thu được, số trang bị chặn hoặc bỏ qua, lý do.

## 9. Điểm dừng để người duyệt

| Điểm dừng | Người duyệt quyết định |
|---|---|
| Sau bước 0 | Phạm vi, công cụ, chi phí (nếu dùng Apify) |
| Gặp trang xác minh bất kỳ lúc nào | Dừng hẳn, đổi sang dữ liệu tự chép hoặc dữ liệu mẫu |
| Sau bước 4 | Chọn 03 đối thủ |
| Sau bước 8 | Duyệt báo cáo trước khi skill khác dùng |

## 10. Tài liệu đi kèm

- `references/nguon-du-lieu-va-tuan-thu.md`: dữ liệu lấy được ở từng nền tảng, cách lấy, giới hạn, nguyên tắc tuân thủ.
- `references/giao-viec-subagent.md`: lời giao việc mẫu cho subagent theo nền tảng và theo đối thủ.
- `templates/bang-san-pham-canh-tranh.md`: cột bảng sản phẩm, bảng bình luận.
- `templates/bao-cao-doi-thu.md`: khuôn báo cáo chính.
