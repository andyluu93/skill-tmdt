# Phụ đề .srt: tạo, kiểm tra, đốt vào video

## 1. Định dạng .srt

Mỗi khối gồm: số thứ tự, dòng thời gian `giờ:phút:giây,mili-giây --> giờ:phút:giây,mili-giây`, 01 đến 02 dòng chữ, một dòng trống.

```
1
00:00:00,000 --> 00:00:02,800
Đây là cái chảo
đặt lên bếp từ là chạy.

2
00:00:03,000 --> 00:00:07,600
Đáy từ, dùng được
cả bếp ga lẫn bếp từ.
```

- Dấu phẩy trước mili-giây (không phải dấu chấm).
- Lưu tệp dạng UTF-8 để giữ dấu tiếng Việt.
- Hai khối không chồng thời gian.

## 2. Tính thời gian từ tệp giọng (không đoán)

Cách làm khi mỗi cảnh có một tệp giọng riêng:

1. Biết thời điểm bắt đầu mỗi cảnh trong video (cộng dồn độ dài các cảnh trước, lấy từ bảng ghép cảnh).
2. Đo độ dài tệp giọng của cảnh:
   ```
   ffprobe -v error -show_entries format=duration -of default=nw=1:nk=1 giong/giong-02.wav
   ```
3. Khối phụ đề của cảnh: bắt đầu = thời điểm bắt đầu cảnh; kết thúc = bắt đầu + độ dài giọng (không vượt quá điểm kết thúc cảnh).
4. Lời thoại dài hơn khoảng 32 ký tự mỗi dòng hoặc hơn 02 dòng: chia thành nhiều khối, chia thời gian theo tỉ lệ số ký tự của từng phần (đây là ước lượng; xem lại bằng mắt ở bước kiểm tra).

Claude Code có thể viết một đoạn Python ngắn đọc bảng ghép cảnh, lời thoại từ kịch bản và độ dài các tệp giọng để sinh `phu-de.srt`. Chỉ dùng thư viện chuẩn của Python và `ffprobe`, không cài thêm gói.

Khi chỉ có một tệp giọng cho cả video, thời gian từng câu không đo được trực tiếp. Hai cách:
- Người dùng ghi lại thời điểm bắt đầu mỗi câu khi nghe (chính xác, tốn công).
- Dùng công cụ nhận dạng giọng nói để lấy mốc thời gian từng câu (ví dụ Whisper). Việc này cần cài thêm thư viện: **hỏi người dùng trước**, không tự cài.

## 3. Quy tắc trình bày

| Quy tắc | Giá trị |
|---|---|
| Ký tự mỗi dòng | Tối đa khoảng 32 |
| Số dòng mỗi khối | Tối đa 02 |
| Thời gian hiện mỗi khối | 1 đến 6 giây |
| Ngắt dòng | Theo cụm nghĩa, không tách số với đơn vị ("26 cm"), không tách tên sản phẩm |
| Nội dung | Khớp lời đọc; con số, tên sản phẩm đúng kho dữ liệu |
| Vị trí | Giữa, phía dưới nhưng cao hơn vùng chú thích của nền tảng (`MarginV` khoảng 60 đến 80) |

## 4. Đốt phụ đề và định dạng màu

Bộ lọc `subtitles` của ffmpeg (dùng thư viện libass) đọc `.srt` và vẽ chữ lên hình. Kiểu chữ chỉnh qua `force_style`:

| Khóa | Ý nghĩa | Ví dụ |
|---|---|---|
| `FontName` | Tên font đã cài trên máy, có tiếng Việt | `Arial`, `Be Vietnam Pro` |
| `FontSize` | Cỡ chữ, được nhân theo chiều cao video | 9 đến 12 cho video cao 1920 |
| `Bold` | Đậm | `1` |
| `PrimaryColour` | Màu chữ | `&H00FFFFFF` (trắng) |
| `OutlineColour` | Màu viền; khi `BorderStyle=3` đây là màu khung nền phía sau chữ | `&H00000000` (đen) |
| `BackColour` | Màu bóng đổ (với `BorderStyle=1`); không phải màu khung | |
| `BorderStyle` | `1`: viền quanh chữ; `3`: khung đặc phía sau chữ | |
| `Outline` | Độ dày viền | `2` |
| `Alignment` | `2` là giữa dưới; `5` là chính giữa; `8` là giữa trên | |
| `MarginV` | Khoảng cách tới mép dưới (được nhân theo chiều cao) | `70` |

**Đổi mã màu thương hiệu sang định dạng phụ đề**: màu `#RRGGBB` viết thành `&HAABBGGRR`, tức đảo thứ tự thành xanh dương, xanh lá, đỏ và thêm độ trong suốt `AA` ở đầu (`00` là đặc, `FF` là trong suốt hoàn toàn).

Ví dụ màu chính xanh rêu của An Gia `#2F5D50` (`02_thuong-hieu.docx` mục 5): RR = `2F`, GG = `5D`, BB = `50`, viết thành `&H00505D2F` (đặc) hoặc `&H40505D2F` (hơi trong).

Khung nền màu thương hiệu phía sau chữ:

```
subtitles=phu-de.srt:force_style='FontName=Arial,FontSize=11,Bold=1,PrimaryColour=&H00FFFFFF,OutlineColour=&H00505D2F,BorderStyle=3,Outline=6,Shadow=0,Alignment=2,MarginV=70'
```

Với `BorderStyle=3`, khung lấy màu từ `OutlineColour` và giá trị `Outline` là độ dày phần đệm quanh chữ. Đã chạy thử ngày 16/12/2026 với ffmpeg 6.1.1 (bản dựng gyan.dev): ghi màu vào `BackColour` thì khung vẫn ra màu đen, ghi vào `OutlineColour` thì khung ra đúng màu.

## 5. Lỗi thường gặp

- **Không mở được tệp phụ đề trên Windows**: đường dẫn tuyệt đối có `C:` làm bộ lọc hiểu sai. Chạy ffmpeg trong thư mục chứa `phu-de.srt` và chỉ ghi tên tệp.
- **Ra ô vuông thay chữ có dấu**: font không có ký tự tiếng Việt, hoặc tên font viết sai (libass tự thay font khác). Kiểm tra tên font đã cài.
- **Phụ đề lệch giọng**: tính lại thời gian từ độ dài tệp giọng; không dùng thời gian ước lượng trong kịch bản.
- **Muốn sửa phụ đề sau khi đã đốt**: phải đốt lại từ `tam/co-am.mp4`. Vì vậy luôn giữ tệp này và để người dùng đọc lại phụ đề trước khi đốt.
