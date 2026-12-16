---
name: edit-video
description: Hoàn thiện video dọc 9:16 từ các clip có sẵn trên máy bằng Claude Code và ffmpeg: cắt ghép, sắp cảnh theo kịch bản, ghép giọng đọc tiếng Việt, tạo và đốt phụ đề .srt, nhạc nền tự hạ khi có lời, chuẩn âm lượng, chèn logo, màu thương hiệu, xuất MP4 cho TikTok, Reels, Shopee Video. Dùng khi người dùng nói "edit video", "dựng video", "ghép clip", "cắt ghép video", "chèn phụ đề", "làm phụ đề", "đốt phụ đề", "thêm nhạc nền", "chèn logo vào video", "xuất video 9:16", "hoàn thiện video", "ffmpeg", hoặc khi đã có kịch bản từ skill kich-ban-video và các clip quay thật, clip Google Flow. Không cài phần mềm khi người dùng chưa đồng ý.
---

# Hoàn thiện video 9:16 bằng ffmpeg

Skill này lấy các clip đã có trên máy (quay điện thoại, cảnh Google Flow) cùng kịch bản, rồi dựng thành một video dọc hoàn chỉnh: cảnh đúng thứ tự, giọng đọc, phụ đề, nhạc nền, logo, cảnh kết màu thương hiệu, âm lượng chuẩn. Công cụ chính là **ffmpeg**, chương trình dòng lệnh miễn phí xử lý video và âm thanh; Claude Code viết lệnh, chạy, kiểm tra kết quả.

Nguyên tắc gốc: **không sửa, không xóa clip gốc**. Mọi tệp trung gian nằm trong thư mục `tam/` của dự án video; video cuối là bản nháp chờ duyệt.

## 1. Khi nào dùng

| Tình huống | Dùng |
|---|---|
| Có kịch bản và các clip, cần ra video hoàn chỉnh | Skill này |
| Có một video dài (livestream, video đánh giá) cần cắt thành nhiều clip ngắn | `opusclip-video` |
| Chưa có kịch bản | `kich-ban-video` trước |
| Chỉ cần đăng video đã hoàn thiện | Không cần skill này; đăng qua quy trình có bước xác nhận |

## 2. Kiểm tra ffmpeg (bắt buộc ở lần đầu trong phiên)

```powershell
ffmpeg -version
ffprobe -version
```

- In ra dòng `ffmpeg version ...`: chạy thêm `ffmpeg -hide_banner -filters` để chắc bản đang cài có đủ bộ lọc (danh sách ở `references/lenh-ffmpeg.md` mục 8; một số bản rút gọn đi kèm phần mềm khác thiếu cả bộ lọc phụ đề). Đủ thì chuyển sang mục 3.
- Báo không tìm thấy lệnh: **dừng, hỏi người dùng có đồng ý cài không**. Không tự cài.

Cách cài theo tài liệu chính thức (tra ngày 16/12/2026). Trang tải chính thức `ffmpeg.org/download.html` không phát hành bộ cài, mà dẫn tới các bản dựng sẵn: Windows từ gyan.dev và BtbN; macOS từ evermeet.cx.

| Hệ điều hành | Lệnh | Nguồn |
|---|---|---|
| Windows 10, 11 | `winget install ffmpeg` (bản đầy đủ); bản gọn: `winget install "FFmpeg (Essentials Build)"` | Trang bản dựng gyan.dev (`gyan.dev/ffmpeg/builds`), được liên kết từ ffmpeg.org |
| macOS | `brew install ffmpeg` (cần Homebrew đã cài) | `formulae.brew.sh/formula/ffmpeg` |

Sau khi cài trên Windows: **đóng và mở lại cửa sổ dòng lệnh** (hoặc khởi động lại Claude Desktop) để nhận đường dẫn mới, rồi chạy lại `ffmpeg -version`. Người dùng không muốn cài thì dừng skill và đề xuất ghép bằng phần mềm dựng video họ đang dùng.

## 3. Dữ liệu đầu vào

| Đầu vào | Mô tả | Bắt buộc |
|---|---|---|
| Kịch bản | `02-ket-qua/NN_kich-ban-...md` từ `kich-ban-video`, đã duyệt | Nên có; không có thì người dùng nêu thứ tự cảnh |
| Clip | Tệp `.mp4`, `.mov` trên máy, đường dẫn tuyệt đối | Có |
| Giọng đọc | Tệp ghi âm từng cảnh, hoặc một tệp cho cả video | Tùy chọn |
| Nhạc nền | Tệp `.mp3`, `.wav` có quyền sử dụng | Tùy chọn |
| Logo | Tệp `.png` nền trong suốt; tên tệp theo `02_thuong-hieu.docx` mục 5 (An Gia: `logo-an-gia.png`, ghi là tệp giả định, nên người dùng phải cung cấp tệp thật) | Tùy chọn |
| Màu, font | `01-kho-du-lieu/02_thuong-hieu.docx` mục 5 (An Gia: màu chính xanh rêu `#2F5D50`, màu nền kem sữa `#F4EFE6`, màu nhấn cam đất `#D9822B` tối đa 10% diện tích, font Be Vietnam Pro) | Có khi dùng cảnh kết, khung phụ đề màu |
| Thông tin sản phẩm trên chữ, phụ đề | `01-kho-du-lieu/01_san-pham.xlsx`, sheet "Sản phẩm" (đối chiếu khi soát phụ đề) | Có |

Hỏi người dùng (mỗi lượt một câu) những gì còn thiếu. Không tìm thấy nhạc có quyền sử dụng thì làm video không nhạc và ghi chú để người dùng thêm nhạc từ thư viện của nền tảng khi đăng.

## 4. Thư mục làm việc

```
AI-TMDT\02-ket-qua\
├── NN-video-[ten]\     thư mục làm việc (thư mục đánh số dạng NN-)
│   ├── nguon/          bản sao clip gốc, logo (không sửa)
│   ├── giong/          giong-01.wav, giong-02.wav ... (mỗi cảnh một tệp)
│   ├── tam/            tệp trung gian do ffmpeg tạo
│   ├── phu-de.srt      phụ đề
│   └── ds-canh.txt     danh sách cảnh để ghép
└── NN_video-[ten]_9x16.mp4   video cuối, chờ duyệt (số tiếp theo sau thư mục làm việc)
```

Liệt kê `02-ket-qua/` trước để lấy số thứ tự tiếp theo (số lớn nhất cộng 1, dùng chung cho tệp và thư mục). Không ghi gì vào `01-kho-du-lieu/`. Không xóa tệp trong `tam/`; khi xong, báo người dùng thư mục này có thể tự dọn nếu muốn.

## 5. Quy trình

Lệnh đầy đủ, giải thích từng tham số ở `references/lenh-ffmpeg.md`. Chạy lệnh từ trong thư mục dự án video để dùng đường dẫn tương đối (tránh lỗi dấu `:` của ổ đĩa Windows trong bộ lọc phụ đề).

### Bước 1. Kiểm kê clip

Chạy `ffprobe` cho từng clip: thời lượng, độ phân giải, tỉ lệ, số khung hình mỗi giây, có âm thanh không. Lập bảng đối chiếu clip với cảnh trong kịch bản: cảnh nào thiếu clip, clip nào ngang (16:9) cần xử lý.

**Điểm dừng 1**: người dùng xác nhận bảng ghép cảnh (clip nào cho cảnh nào, cắt từ giây nào đến giây nào).

### Bước 2. Chuẩn hóa và cắt từng cảnh

Mỗi cảnh xuất thành `tam/c01.mp4`, `tam/c02.mp4`... cùng thông số: 1080x1920, 30 khung hình mỗi giây, H.264, không âm thanh gốc (âm thanh làm riêng ở bước 4). Clip dọc: phóng và cắt vừa khung. Clip ngang: đặt giữa khung, nền là chính clip đó làm mờ.

### Bước 3. Ghép cảnh

Ghi `ds-canh.txt` theo thứ tự kịch bản, ghép bằng concat demuxer, không mã hóa lại. Đo tổng thời lượng, so với kịch bản.

### Bước 4. Âm thanh: giọng đọc, nhạc nền, chuẩn âm lượng

Chi tiết ở `references/am-thanh.md`.
1. **Giọng đọc**: mỗi cảnh một tệp, đệm khoảng lặng cho bằng độ dài cảnh, ghép thành `tam/giong.wav`.
2. **Nhạc nền**: lặp cho đủ độ dài, nhạc tự hạ khi có lời (sidechain), mờ dần 2 đến 3 giây cuối.
3. **Chuẩn âm lượng**: đo rồi chuẩn hóa hai lượt bằng bộ lọc `loudnorm`, mục tiêu -14 LUFS, đỉnh thật không quá -1,5 dBTP. Mức -14 LUFS là mức phổ biến cho video mạng xã hội, không phải quy định chính thức của TikTok, Meta hay Shopee.

### Bước 5. Phụ đề

Chi tiết ở `references/phu-de-srt.md`.
1. Tạo `phu-de.srt` từ lời thoại trong kịch bản và độ dài thật của từng tệp giọng (đo bằng `ffprobe`), không đoán thời gian.
2. Mỗi dòng phụ đề tối đa khoảng 32 ký tự, tối đa 02 dòng, mỗi khối hiện từ 1 đến 6 giây.
3. Mở `phu-de.srt` đối chiếu lời thoại, chính tả tiếng Việt có dấu.

**Điểm dừng 2**: người dùng đọc lại phụ đề (lỗi chính tả trên video rất khó sửa sau khi đốt).

### Bước 6. Logo, phụ đề đốt vào hình, cảnh kết màu thương hiệu

Một lệnh cuối gồm: chèn logo góc trên phải, đốt phụ đề với font hỗ trợ tiếng Việt và màu theo `02_thuong-hieu.docx`, (tùy chọn) nối cảnh kết nền màu thương hiệu kèm dòng kêu gọi hành động.

### Bước 7. Xuất và kiểm tra

Xuất MP4: H.264, `yuv420p`, 30 khung hình mỗi giây, âm thanh AAC 192 kbps, cờ `+faststart`. Sau khi xuất:
- `ffprobe` lại: 1080x1920, đúng thời lượng, có một luồng hình và một luồng tiếng.
- Đo lại độ to (lệnh ở `references/am-thanh.md`).
- Trích 3 đến 5 khung hình (giây 1, giữa video, 2 giây cuối) ra `tam/kiem-tra-*.jpg`, mở xem: logo không che sản phẩm, phụ đề không bị cắt, không có khung đen.
- Mở video bằng trình phát mặc định để người dùng xem.

**Điểm dừng 3**: người dùng duyệt video. Ghi `Trạng thái: Chờ duyệt` vào tệp ghi chú cùng thư mục; chỉ người phụ trách mới đăng.

## 6. Thông số xuất theo nền tảng

| Mục | Thiết lập dùng chung | Ghi chú |
|---|---|---|
| Khung hình | 1080x1920, tỉ lệ 9:16 | Dùng chung cho TikTok, Reels, Shopee Video |
| Mã hóa hình | H.264 (`libx264`), `yuv420p`, CRF 18 đến 22 | Tương thích rộng |
| Khung hình mỗi giây | 30 | |
| Âm thanh | AAC, 48 kHz, 192 kbps | |
| Giới hạn dung lượng, thời lượng tối đa từng nền tảng | Không ghi ở đây | [Cần xác nhận lại]: tra trang trợ giúp của TikTok, Meta, Shopee tại thời điểm đăng |

Video 15 đến 45 giây với thiết lập trên thường có dung lượng nhỏ; nếu nền tảng báo vượt giới hạn thì tăng CRF lên 23 đến 26 và xuất lại.

## 7. Ví dụ An Gia (minh họa)

Đầu vào: kịch bản `02-ket-qua/07_kich-ban-ag01-bep-tu.md` (30 giây, 06 cảnh); clip quay điện thoại `IMG_0412.MOV` (cảnh 1, 6), clip Google Flow `flow-c2.mp4`, `flow-c3.mp4`...; giọng đọc tự thu `giong-01.m4a` đến `giong-06.m4a`; logo `logo-an-gia.png` do người dùng cung cấp, chép vào `nguon/`; màu chính xanh rêu `#2F5D50` và font Be Vietnam Pro theo `02_thuong-hieu.docx` mục 5; nội dung phụ đề đối chiếu `01_san-pham.xlsx`, sheet "Sản phẩm", dòng 5 (AG01).

Bảng ghép cảnh Claude trình người dùng ở bước 1:

| Cảnh | Clip | Cắt từ | Độ dài | Ghi chú |
|---|---|---|---|---|
| 1 | `IMG_0412.MOV` | 00:00:02 | 3 giây | Dọc, 1080x1920 |
| 2 | `flow-c2.mp4` | 00:00:00 | 5 giây | Dọc, từ Google Flow |
| 3 | `flow-c3.mp4` | 00:00:01 | 6 giây | |
| ... | | | | |
| 6 | `IMG_0412.MOV` | 00:00:41 | 4 giây | Thêm cảnh kết màu thương hiệu 2 giây |

Kết quả: thư mục làm việc `02-ket-qua/08-video-ag01-bep-tu/` (có `phu-de.srt`, ảnh kiểm tra) và video cuối `02-ket-qua/09_video-ag01-bep-tu_9x16.mp4`.

## 8. Lỗi thường gặp

| Lỗi | Nguyên nhân | Cách xử lý |
|---|---|---|
| Báo `No such filter` | Bản ffmpeg rút gọn, thiếu bộ lọc | Kiểm tra theo `references/lenh-ffmpeg.md` mục 8; đề xuất cài bản đầy đủ (hỏi trước) |
| `concat` báo lỗi hoặc video giật ở chỗ nối | Các cảnh khác thông số | Chuẩn hóa mọi cảnh ở bước 2 bằng cùng một lệnh |
| Phụ đề lỗi dấu tiếng Việt, ra ô vuông | Font không có ký tự tiếng Việt, hoặc tệp `.srt` không phải UTF-8 | Dùng font có tiếng Việt (Arial, Be Vietnam Pro nếu đã cài); lưu `.srt` dạng UTF-8 |
| Bộ lọc `subtitles` báo không mở được tệp | Đường dẫn Windows có `C:` hoặc dấu cách | Chạy lệnh trong thư mục dự án, dùng tên tệp tương đối |
| Chữ phụ đề quá to hoặc quá nhỏ | Cỡ chữ của phụ đề `.srt` được nhân theo chiều cao video | Chỉnh `FontSize` (thường 9 đến 12 với video 1920 cao), xuất thử 5 giây |
| Nhạc át giọng | Nhạc chưa hạ | Dùng sidechain, giảm `volume` nhạc |
| Âm thanh bị méo sau chuẩn hóa | Chuẩn hóa một lượt, đỉnh vượt ngưỡng | Chuẩn hóa hai lượt với tham số đo ở lượt 1 |
| Video đen hoặc không phát trên điện thoại | Thiếu `-pix_fmt yuv420p` | Luôn thêm khi xuất |
| Logo che sản phẩm, che phụ đề | Vị trí cố định không hợp cảnh | Kiểm tra ảnh khung hình ở bước 7, đổi góc hoặc lề |
| Mất giọng thu gốc của clip khi cần giữ | Bước 2 bỏ âm thanh gốc | Nếu cảnh cần tiếng thật (tiếng chiên), xử lý riêng cảnh đó theo mục "Giữ tiếng gốc" trong `references/am-thanh.md` |

## 9. Checklist

- [ ] `ffmpeg -version` chạy được; nếu phải cài, người dùng đã đồng ý trước.
- [ ] Clip gốc không bị sửa, không bị xóa.
- [ ] Bảng ghép cảnh được người dùng xác nhận.
- [ ] Mọi cảnh trung gian cùng 1080x1920, 30 khung hình mỗi giây.
- [ ] Phụ đề khớp lời thoại, đúng chính tả, đúng thời gian, người dùng đã đọc lại.
- [ ] Nhạc nền có quyền sử dụng, không át giọng, mờ dần ở cuối.
- [ ] Độ to tích hợp khoảng -14 LUFS, đỉnh thật không quá -1,5 dBTP (đo lại sau khi xuất).
- [ ] Logo, màu đúng `02_thuong-hieu.docx`; logo không che sản phẩm, phụ đề.
- [ ] Video cuối: 1080x1920, H.264, `yuv420p`, AAC, `+faststart`, đúng thời lượng.
- [ ] Đã trích khung hình kiểm tra và mở video cho người dùng xem.
- [ ] Không tự đăng; trạng thái "Chờ duyệt".

## 10. Điểm dừng để người duyệt

| Điểm dừng | Người duyệt quyết định |
|---|---|
| ffmpeg chưa cài | Có cài không, cài bằng cách nào |
| Sau bước 1 | Bảng ghép cảnh |
| Sau bước 5 | Nội dung, chính tả phụ đề |
| Sau bước 7 | Duyệt video, cho phép chuyển sang bước đăng |

## 11. Tài liệu đi kèm

- `references/lenh-ffmpeg.md`: lệnh mẫu cho từng bước, giải thích tham số, mẫu cho PowerShell và macOS.
- `references/phu-de-srt.md`: định dạng `.srt`, cách tính thời gian từ tệp giọng, cách đốt phụ đề và định dạng màu.
- `references/am-thanh.md`: giọng đọc, nhạc nền tự hạ, chuẩn âm lượng hai lượt, giữ tiếng gốc.
