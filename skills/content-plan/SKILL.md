---
name: content-plan
description: Lập kế hoạch nội dung 4 tuần cho cửa hàng trực tuyến trên Facebook, TikTok và Shopee Feed, gồm trụ cột nội dung, tần suất, lịch đăng theo từng ngày, mục tiêu từng bài, KPI, xuất tệp Excel. Mỗi kênh giao một subagent lập lịch song song, sau đó gộp và cân lịch giữa các kênh. Dùng khi người dùng nói "lên content plan", "kế hoạch nội dung tháng", "lịch đăng bài 4 tuần", "kế hoạch kênh", "lịch nội dung Facebook TikTok Shopee", "content calendar", "/content-plan", hoặc cần kế hoạch làm đầu vào cho skill viet-bai-dang.
---

# content-plan: kế hoạch nội dung 4 tuần đa kênh

Skill này biến kho dữ liệu cửa hàng (sản phẩm, thương hiệu, chính sách, nghiên cứu khách hàng) thành một kế hoạch nội dung 4 tuần có thể thực hiện ngay: mỗi bài có ngày, kênh, trụ cột, dạng bài, sản phẩm, mục tiêu, KPI. Kết quả là tệp Excel để người duyệt chốt, sau đó skill `viet-bai-dang` viết bài theo lô từ chính tệp này.

Skill không viết bài, không đăng bài. Skill chỉ lập kế hoạch.

## 1. Khi nào dùng

**Dùng khi:**
- Bắt đầu một tháng nội dung mới, cần lịch đăng cho Facebook, TikTok, Shopee Feed.
- Vừa có báo cáo nghiên cứu khách hàng, đối thủ (skill `nghien-cuu-doi-thu`, Buổi 3) và cần chuyển thành kế hoạch kênh.
- Có chương trình khuyến mãi, sản phẩm mới, cần sắp nội dung quanh mốc đó.
- Cần cân lại lịch đang có (quá nhiều bài cùng sản phẩm, thiếu trụ cột, dồn bài vào một ngày).

**Không dùng khi:**
- Chỉ cần viết một vài bài lẻ: dùng `viet-bai-dang`.
- Cần mô tả sản phẩm trên sàn: dùng `mo-ta-san-pham`.
- Cần kịch bản video chi tiết: dùng `kich-ban-video` (kế hoạch này chỉ ghi ý tưởng và câu mở đầu dự kiến cho bài video).

## 2. Dữ liệu đầu vào

Cấu trúc kho và cách đọc từng tệp ghi trong `CLAUDE.md` của dự án (mẫu: `templates/CLAUDE.md` của bộ skill).

### 2.1. Bắt buộc (đọc từ `01-kho-du-lieu`)

| Tệp | Lấy gì | Thiếu thì |
|---|---|---|
| `01_san-pham.xlsx`, sheet "Sản phẩm" (tiêu đề ở dòng 4, đọc với `header=3`) | Mã SP, Tên sản phẩm, Nhóm hàng, Giá khuyến mãi (VNĐ), Thông số chính, Chất liệu, Tồn kho, Kênh đang bán | Dừng, báo người dùng; không lập kế hoạch khi chưa có danh mục |
| `01_san-pham.xlsx`, sheet "Ghi chú" | Thời hạn áp dụng của cột Giá khuyến mãi | Coi như chưa rõ hạn khuyến mãi; hỏi người dùng trước khi xếp bài khuyến mãi |
| `02_thuong-hieu.docx` | Khách hàng mục tiêu (mục 2), giọng văn (mục 3), thông điệp chính (mục 1) | Hỏi người dùng 3 câu: khách hàng là ai, cửa hàng muốn được nhớ vì điều gì, giọng văn |
| `CLAUDE.md` của dự án | Luật an toàn, kênh đang bán, người duyệt | Nhắc người dùng tạo CLAUDE.md trước (Buổi 1) |

### 2.2. Nên có

| Tệp hoặc thông tin | Dùng cho |
|---|---|
| `03_chinh-sach-ban-hang.pdf` | Bài về giao hàng (mục 1), đổi trả (mục 2), bảo hành (mục 3), thanh toán (mục 4) |
| Kết quả của skill `nghien-cuu-doi-thu` (Buổi 3: chân dung khách hàng, đối thủ) | Nỗi lo, lý do mua, câu hỏi hay gặp của khách: nguồn cho trụ cột và ý tưởng bài |
| Chương trình khuyến mãi mới người duyệt đã chốt (văn bản hoặc tệp bổ sung) | Mốc khuyến mãi ngoài cột Giá khuyến mãi |
| Số liệu trang cũ (xuất từ Meta Business Suite, TikTok Studio, Kênh Người Bán Shopee) dạng Excel, CSV hoặc PDF | Đặt KPI có cơ sở, chọn khung giờ đăng |

Tệp Word, PDF người dùng đưa thêm: Claude Code đọc trực tiếp; không đọc được thì chạy `markitdown "tep"` để xem nội dung. PDF chỉ có ảnh quét: báo người dùng, không đoán nội dung.

### 2.3. Thông tin phải hỏi nếu chưa có

Hỏi gọn trong một lượt, mỗi câu kèm lựa chọn gợi ý. Không tự điền thay.

1. **Ngày bắt đầu kế hoạch** (thứ Hai của tuần 1).
2. **Mục tiêu chính của tháng**: (a) tăng nhận biết thương hiệu, (b) tăng tương tác và người theo dõi, (c) tăng tin nhắn hỏi mua, (d) đẩy doanh số một nhóm hàng hoặc chương trình khuyến mãi.
3. **Năng lực sản xuất**: mỗi tuần nhóm làm được tối đa bao nhiêu bài viết, bao nhiêu video. Đây là giới hạn cứng của lịch.
4. **Sản phẩm trọng tâm** (tối đa 3 mã) và sản phẩm không quảng bá.
5. **Mốc trong tháng**: khuyến mãi đã chốt, ngày lễ cửa hàng muốn tham gia, ngày ra sản phẩm mới. Chỉ ghi mốc người dùng xác nhận; không tự thêm chương trình giảm giá.
6. **Số liệu nền để đặt KPI** (lượt tiếp cận trung bình mỗi bài, tương tác, tin nhắn, đơn mỗi tuần của tháng trước). Không có thì KPI để `[Chờ bổ sung]`, chỉ ghi chỉ số cần đo.

## 3. Các bước

### Bước 1. Đọc kho và tóm tắt đầu vào

1. Đọc `CLAUDE.md`, `02_thuong-hieu.docx`, sheet "Sản phẩm" và sheet "Ghi chú" của `01_san-pham.xlsx` (lệnh đọc trong CLAUDE.md mục 2.1, có cột "Dòng Excel" để ghi nguồn), các tệp nên có nếu tồn tại.
2. Lập bảng tóm tắt đầu vào trong chat:
   - Số sản phẩm; sản phẩm có Tồn kho bằng 0.
   - Sản phẩm đang có Giá khuyến mãi và thời hạn khuyến mãi theo sheet "Ghi chú". So thời hạn với 4 tuần của kế hoạch: khuyến mãi hết hạn trước tuần nào thì từ tuần đó không có bài khuyến mãi.
   - Kênh đang bán của từng sản phẩm (cột J).
   - Chân dung khách hàng mục tiêu (`02_thuong-hieu.docx` mục 2) và kết quả nghiên cứu nếu có, mỗi ý ghi nguồn.
3. Liệt kê thông tin còn thiếu theo mục 2.3 và hỏi người dùng. Chưa có câu trả lời cho câu 1 và câu 3 thì không đi tiếp.

### Bước 2. Chốt khung kế hoạch (dừng để người dùng duyệt)

Đề xuất trong chat, chờ người dùng đồng ý rồi mới giao subagent:

- **Trụ cột nội dung** (4 đến 5 trụ, xem `references/tru-cot-va-tan-suat.md`): tên trụ, mục đích, tỷ lệ phần trăm số bài, dạng bài tương ứng (A đến F theo skill `viet-bai-dang`), chân dung khách hàng nhắm tới.
- **Tần suất mỗi kênh mỗi tuần**, không vượt năng lực sản xuất ở câu hỏi 3.
- **Chủ đề từng tuần**: mỗi tuần một chủ đề gắn với sản phẩm trọng tâm hoặc mốc trong tháng.
- **Quy tắc cân lịch** sẽ áp dụng ở bước 4.

### Bước 3. Giao subagent theo kênh, chạy song song

Gọi công cụ Agent ba lần **trong cùng một lượt trả lời** để ba subagent chạy song song:

| Subagent | Kênh | Đầu ra |
|---|---|---|
| 1 | Facebook (Trang, nhóm nếu có) | `02-ket-qua/_tam/content-plan/facebook.json` |
| 2 | TikTok (video 9:16) | `02-ket-qua/_tam/content-plan/tiktok.json` |
| 3 | Shopee Feed | `02-ket-qua/_tam/content-plan/shopee.json` |

Chỉ giao kênh cửa hàng đang dùng. Subagent không thấy cuộc trò chuyện, nên bản giao việc phải tự đủ: dùng khuôn `references/giao-viec-subagent.md`, điền đường dẫn tuyệt đối của kho, khung đã duyệt ở bước 2, ngày bắt đầu, tần suất, cấu trúc JSON (`templates/ke-hoach-mau.json`).

Mỗi subagent chỉ đọc kho và ghi đúng một tệp JSON của kênh mình, không sửa tệp khác.

### Bước 4. Gộp và cân lịch

Khi đủ các tệp JSON, đọc lại và gộp thành một danh sách. Áp dụng quy tắc cân lịch:

1. **Không vượt năng lực**: tổng bài viết, tổng video mỗi tuần không vượt con số người dùng đưa ở câu hỏi 3.
2. **Một sản phẩm, một ngày**: cùng một sản phẩm không xuất hiện quá 2 bài trong một ngày trên tất cả kênh, trừ ngày mở khuyến mãi.
3. **Khuyến mãi đúng kho, đúng hạn**: bài khuyến mãi chỉ dùng sản phẩm có Giá khuyến mãi trong kho (hoặc chương trình người duyệt đã chốt), ngày đăng nằm trong thời hạn ghi ở sheet "Ghi chú"; ba kênh dùng cùng mức giá, cùng thời hạn.
4. **Đúng kênh bán**: bài có lời kêu gọi mua trên kênh nào thì sản phẩm phải có kênh đó trong cột "Kênh đang bán". Ví dụ bài Shopee Feed chỉ gắn sản phẩm có "Shopee"; bài Facebook kêu gọi nhắn tin đặt hàng chỉ dùng sản phẩm có "Trang Facebook".
5. **Giãn trụ cột**: không quá 2 bài liên tiếp cùng trụ cột trên một kênh.
6. **Phủ sản phẩm, tôn trọng tồn kho**: mọi sản phẩm trọng tâm có ít nhất 1 bài mỗi tuần; sản phẩm có Tồn kho bằng 0 không có bài giới thiệu hay khuyến mãi (chính sách của An Gia, mục 1.6: không nhận đặt trước).
7. **Tái sử dụng có chủ đích**: một ý tưởng có thể đi qua nhiều kênh, ghi rõ ở cột "Tái sử dụng từ".
8. **Tỷ lệ trụ cột** sai lệch không quá 10 điểm phần trăm so với khung đã duyệt.

Ghi lại mọi thay đổi khi cân lịch (bài nào dời ngày, bài nào bỏ, lý do) để báo người dùng.

### Bước 5. Đặt mục tiêu và KPI

- Mỗi bài có **một** mục tiêu chính: Nhận biết, Tương tác, Tin nhắn, Chuyển đổi.
- Mỗi mục tiêu có chỉ số đo tương ứng (xem `references/tru-cot-va-tan-suat.md`, mục KPI).
- Con số mục tiêu chỉ đặt khi có số liệu nền ở câu hỏi 6. Công thức: mục tiêu bằng trung bình tháng trước nhân hệ số tăng người dùng chọn; ghi công thức và nguồn số vào cột "Cơ sở KPI". Không có số liệu nền thì ghi `[Chờ bổ sung]`.

### Bước 6. Xuất Excel

1. Ghi danh sách đã gộp vào `02-ket-qua/_tam/content-plan/ke-hoach-gop.json` theo cấu trúc `templates/ke-hoach-mau.json`.
2. Liệt kê thư mục `02-ket-qua` để lấy số thứ tự tiếp theo (bỏ qua `_backup`, `_tam`), rồi chạy:

```
python "<thư mục skill>/scripts/xuat-excel.py" "02-ket-qua/_tam/content-plan/ke-hoach-gop.json" "02-ket-qua/NN_ke-hoach-noi-dung-<thang>.xlsx" "01-kho-du-lieu/01_san-pham.xlsx"
```

Tham số thứ ba (tùy chọn) là tệp sản phẩm: script đối chiếu mọi Mã SP trong lịch với cột "Mã SP" của sheet "Sản phẩm", dừng nếu có mã không tồn tại hoặc mã có Tồn kho bằng 0. Script cần `openpyxl` và `pandas`. Tệp Excel có 5 sheet: Tổng quan, Lịch 4 tuần, Trụ cột, KPI, Câu hỏi mở.

3. Mở tệp Excel kiểm tra: đủ số bài, không ô ngày trống, không dòng trùng mã bài.

### Bước 7. Soát và dừng chờ duyệt

1. Giao agent `soat-noi-dung` soát tệp `ke-hoach-gop.json`: mã sản phẩm, giá khuyến mãi, thời hạn, kênh bán nêu trong kế hoạch có khớp kho không.
2. Sửa lỗi agent báo, ghi trạng thái "Chờ duyệt" ở sheet Tổng quan.
3. **Dừng.** Gửi người dùng tóm tắt (mục 4.2) và chờ duyệt. Chưa duyệt thì không chuyển sang `viet-bai-dang`.

Thư mục `_tam/` giữ nguyên sau khi xuất (không xóa), để lần sau đối chiếu.

## 4. Khuôn đầu ra

### 4.1. Cột của sheet "Lịch 4 tuần"

| Cột | Ví dụ An Gia |
|---|---|
| Mã bài | `FB-T1-01` (kênh, tuần, số thứ tự) |
| Tuần | 1 |
| Ngày | 04/01/2027 |
| Thứ | Thứ Hai |
| Khung giờ | 20:00 (nguồn: số liệu trang; không có thì ghi "đề xuất, cần kiểm chứng") |
| Kênh | Facebook |
| Trụ cột | Mẹo bếp, cách dùng và bảo quản |
| Dạng bài | B: Mẹo dùng |
| Mã SP | AG01 |
| Chủ đề, ý tưởng | Giữ lớp chống dính bền: không dùng dụng cụ kim loại, không đun chảo rỗng ở nhiệt độ cao |
| Câu mở đầu dự kiến | "Lớp chống dính của chảo nhanh trầy: phần lớn do thói quen khi nấu." |
| Định dạng | Ảnh đơn, album, video 9:16, bài chữ |
| Mục tiêu | Tương tác |
| KPI | Lượt tương tác, lượt lưu bài |
| Mục tiêu KPI | `[Chờ bổ sung]` |
| Cơ sở KPI | Chưa có số liệu nền |
| Tái sử dụng từ | TT-T1-02 |
| Nguồn dữ liệu | 01_san-pham.xlsx, sheet "Sản phẩm", dòng 5; 03_chinh-sach-ban-hang.pdf, mục 3.4 |
| Trạng thái | Chờ duyệt |

### 4.2. Tóm tắt gửi người dùng trong chat

```
Kế hoạch nội dung 4 tuần, bắt đầu [ngày]
Tệp: [đường dẫn tuyệt đối tệp Excel]

Tổng số bài: [n] (Facebook [a], TikTok [b], Shopee Feed [c])
Tỷ lệ trụ cột: [trụ 1] [x]%, [trụ 2] [y]%...
Sản phẩm trọng tâm: [mã, tên], số bài mỗi sản phẩm
Khuyến mãi: [sản phẩm, thời hạn theo sheet "Ghi chú"] hoặc "không có trong thời gian kế hoạch"
Sản phẩm loại khỏi lịch: [mã, lý do: tồn kho bằng 0, không bán trên kênh...]

Điều chỉnh khi cân lịch: [liệt kê]
Kết quả soát: [số lỗi đã sửa, số điểm còn mở]
Câu hỏi mở: [liệt kê, trùng với sheet Câu hỏi mở]

Trạng thái: Chờ duyệt. Sau khi duyệt, gọi skill viet-bai-dang để viết bài theo lô.
```

## 5. Ví dụ với cửa hàng An Gia

**Yêu cầu:** "Lên content plan tháng 1 cho An Gia, 3 kênh, tập trung nhóm chảo và nồi."

**Bước 1:** Claude đọc kho và báo:
- 10 sản phẩm AG01 đến AG10; AG06 có Tồn kho bằng 0, không xếp bài.
- Nhóm Chảo, Nồi gồm AG01, AG02, AG03 (theo cột Nhóm hàng).
- Cột Giá khuyến mãi có giá trị cho một số mã, nhưng sheet "Ghi chú" ghi thời hạn áp dụng tới hết tháng 12/2026; kế hoạch tháng 1 vì vậy không có bài khuyến mãi, trừ khi người duyệt chốt chương trình mới.
- AG04 không bán trên Trang Facebook; AG08 chỉ bán trên Shopee và Trang Facebook (cột Kênh đang bán).
- Chân dung khách hàng theo `02_thuong-hieu.docx` mục 2: "Chị Lan" (nội trợ, quan tâm chất liệu an toàn, bảo hành, mua trên Shopee và Trang Facebook) và "Minh" (người trẻ ở riêng, quan tâm giá, phí giao, mua trên TikTok Shop và Shopee).

**Câu hỏi:** ngày bắt đầu; mỗi tuần làm được bao nhiêu bài viết, bao nhiêu video; tháng 1 có chương trình khuyến mãi mới không; có số liệu trang tháng trước không.

**Người dùng trả lời:** bắt đầu 04/01/2027; 8 bài viết, 4 video mỗi tuần; chưa có khuyến mãi; chưa có số liệu.

**Bước 2, khung đề xuất:**

| Trụ cột | Tỷ lệ | Dạng bài | Nhắm tới |
|---|---|---|---|
| Sản phẩm trong căn bếp | 35% | A | Cả hai chân dung |
| Mẹo bếp, cách dùng và bảo quản | 30% | B | Chị Lan (Facebook), Minh (TikTok) |
| Chính sách rõ ràng: giao hàng, đổi trả, bảo hành | 15% | F | Chị Lan |
| Hậu trường An Gia | 10% | E | Cả hai |
| Hỏi đáp, tương tác | 10% | F | Cả hai |

Trụ "Ưu đãi" (dạng D) không xuất hiện vì không có khuyến mãi còn hạn. KPI chỉ ghi chỉ số cần đo, mục tiêu để `[Chờ bổ sung]`.

**Bước 3 đến 6:** ba subagent lập lịch, Claude gộp; dời một bài Shopee Feed từ thứ Ba sang thứ Năm vì thứ Ba đã có 2 bài AG03; đổi một bài Facebook kêu gọi đặt AG04 thành bài mẹo dùng không kêu gọi đặt hàng, vì AG04 không bán trên Trang Facebook. Xuất `02-ket-qua/NN_ke-hoach-noi-dung-thang-01.xlsx`.

## 6. Lỗi thường gặp

| Lỗi | Cách tránh |
|---|---|
| Đặt KPI "1.000 lượt tiếp cận mỗi bài" khi không có số liệu nền | KPI không có cơ sở thì để `[Chờ bổ sung]` |
| Dùng Giá khuyến mãi cho ngày đăng đã quá thời hạn ở sheet "Ghi chú" | Quy tắc cân lịch số 3 |
| Tự thêm "Flash sale 12.12, giảm 50%" | Chỉ dùng khuyến mãi có trong kho hoặc người duyệt chốt |
| Bài Shopee Feed gắn sản phẩm không bán trên Shopee | Quy tắc cân lịch số 4, đọc cột "Kênh đang bán" |
| Lịch 20 video mỗi tuần trong khi nhóm làm được 4 | Năng lực sản xuất là giới hạn cứng |
| Giới thiệu sản phẩm có Tồn kho bằng 0 | Kiểm cột "Tồn kho" trước khi xếp bài |
| Đọc Excel với dòng 1 làm tiêu đề, ra các cột "Unnamed" | Đọc với `header=3` như CLAUDE.md mục 2.1 |
| Khung giờ đăng ghi như sự thật chung của nền tảng | Ghi nguồn số liệu trang; không có thì ghi "đề xuất, cần kiểm chứng" |
| Bản giao việc subagent thiếu đường dẫn | Dùng khuôn giao việc, điền đường dẫn tuyệt đối |
| Xóa thư mục `_tam/` sau khi xuất | Giữ nguyên để đối chiếu |

## 7. Checklist trước khi giao

- [ ] Đã đọc đủ kho, mọi Mã SP trong lịch tồn tại trong sheet "Sản phẩm" (script kiểm khi chạy với tham số thứ ba).
- [ ] Không có giá, mức giảm, số liệu nào không truy được nguồn.
- [ ] Bài khuyến mãi nằm trong thời hạn ở sheet "Ghi chú".
- [ ] Mọi bài kêu gọi mua đúng kênh có trong cột "Kênh đang bán".
- [ ] Tổng bài mỗi tuần không vượt năng lực sản xuất.
- [ ] Tỷ lệ trụ cột khớp khung đã duyệt (sai lệch không quá 10 điểm).
- [ ] Mỗi bài có một mục tiêu, một KPI, cột cơ sở KPI có nguồn hoặc `[Chờ bổ sung]`.
- [ ] Không có sản phẩm Tồn kho bằng 0 trong bài giới thiệu, khuyến mãi.
- [ ] Agent `soat-noi-dung` đã soát, lỗi đã sửa.
- [ ] Tệp Excel mở được, đủ 5 sheet, trạng thái "Chờ duyệt"; đã báo đường dẫn tuyệt đối và câu hỏi mở.

## 8. Chỗ dừng chờ người duyệt

1. **Sau bước 2**: người dùng duyệt trụ cột, tần suất, chủ đề tuần.
2. **Sau bước 7**: người dùng duyệt toàn bộ lịch, đổi trạng thái thành "Đã duyệt" trong sheet Tổng quan hoặc trả lời "duyệt" trong chat.

Không gọi `viet-bai-dang`, không đăng bất cứ nội dung nào trước khi có duyệt.

## Tài liệu đi kèm

- `references/tru-cot-va-tan-suat.md`: gợi ý trụ cột, tần suất khởi điểm theo kênh, bảng mục tiêu và KPI.
- `references/giao-viec-subagent.md`: khuôn giao việc cho subagent từng kênh.
- `templates/ke-hoach-mau.json`: cấu trúc dữ liệu kế hoạch, đầu vào của script.
- `scripts/xuat-excel.py`: chuyển JSON kế hoạch thành Excel 5 sheet, đối chiếu Mã SP với kho.
