# Lệnh ffmpeg mẫu

Mọi lệnh chạy trong thư mục làm việc của video (`AI-TMDT/02-ket-qua/NN-video-[ten]/`). Lệnh viết trên một dòng chạy được cả PowerShell (Windows) lẫn Terminal (macOS). Khi lệnh dài, Claude Code nên chạy nguyên một dòng thay vì dùng ký tự xuống dòng (PowerShell dùng dấu `` ` ``, macOS dùng `\`, dễ nhầm).

Quy ước: `-y` ghi đè tệp đầu ra **trong `tam/`** khi chạy lại. Không dùng `-y` với tệp nằm ngoài `tam/`; tệp cuối nếu đã tồn tại thì chuyển bản cũ vào `_backup/` trước.

## 1. Kiểm kê clip

```
ffprobe -v error -show_entries format=duration:stream=codec_type,width,height,r_frame_rate -of compact=p=0 "nguon/IMG_0412.MOV"
```

Đọc kết quả: `codec_type=video|width=1080|height=1920|r_frame_rate=30/1`, `codec_type=audio`, `duration=...`. Clip điện thoại đôi khi có thông tin xoay (rotation); ffmpeg tự xoay khi xử lý, nhưng `width`, `height` có thể hiện ngược. Trích một khung hình để chắc:

```
ffmpeg -y -ss 1 -i "nguon/IMG_0412.MOV" -frames:v 1 tam/xem-IMG_0412.jpg
```

## 2. Cắt và chuẩn hóa một cảnh

### Clip dọc (hoặc gần dọc): phóng vừa khung rồi cắt phần thừa

```
ffmpeg -y -ss 2 -i "nguon/IMG_0412.MOV" -t 3 -vf "scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,fps=30,setsar=1" -an -c:v libx264 -preset medium -crf 18 -pix_fmt yuv420p tam/c01.mp4
```

| Tham số | Ý nghĩa |
|---|---|
| `-ss 2` đặt trước `-i` | Bắt đầu từ giây thứ 2 (tìm nhanh) |
| `-t 3` | Lấy 3 giây |
| `scale=...:force_original_aspect_ratio=increase` | Phóng tới khi phủ kín 1080x1920 |
| `crop=1080:1920` | Cắt phần thừa, giữ chính giữa |
| `fps=30,setsar=1` | Đồng nhất khung hình mỗi giây và tỉ lệ điểm ảnh để ghép không lỗi |
| `-an` | Bỏ tiếng gốc (âm thanh làm riêng) |
| `-crf 18` | Chất lượng cao cho tệp trung gian |

### Clip ngang 16:9: đặt giữa, nền là chính clip làm mờ

```
ffmpeg -y -ss 0 -i "nguon/review-ngang.mp4" -t 5 -filter_complex "[0:v]scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,boxblur=20:2[nen];[0:v]scale=1080:-2[truoc];[nen][truoc]overlay=(W-w)/2:(H-h)/2,fps=30,setsar=1[v]" -map "[v]" -an -c:v libx264 -preset medium -crf 18 -pix_fmt yuv420p tam/c04.mp4
```

### Làm chậm hoặc làm nhanh một cảnh

Chậm còn một nửa tốc độ: thêm `setpts=2.0*PTS` vào đầu chuỗi `-vf`. Nhanh gấp đôi: `setpts=0.5*PTS`. Lưu ý `-t` tính theo clip gốc.

## 3. Ghép cảnh

Tệp `ds-canh.txt` (mỗi dòng một cảnh, đúng thứ tự):

```
file 'tam/c01.mp4'
file 'tam/c02.mp4'
file 'tam/c03.mp4'
```

```
ffmpeg -y -f concat -safe 0 -i ds-canh.txt -c copy tam/ghep.mp4
```

Đo tổng thời lượng:

```
ffprobe -v error -show_entries format=duration -of default=nw=1:nk=1 tam/ghep.mp4
```

Chuyển cảnh mờ dần (tùy chọn, mã hóa lại): giữa cảnh 1 (3 giây) và cảnh 2, chuyển cảnh 0,3 giây bắt đầu ở giây 2,7:

```
ffmpeg -y -i tam/c01.mp4 -i tam/c02.mp4 -filter_complex "[0:v][1:v]xfade=transition=fade:duration=0.3:offset=2.7,format=yuv420p[v]" -map "[v]" -c:v libx264 -crf 18 tam/c01-02.mp4
```

Chuyển cảnh làm tổng thời lượng ngắn đi bằng độ dài chuyển cảnh; với video bán hàng ngắn, cắt thẳng thường đủ.

## 4. Gắn âm thanh vào hình

Sau khi có `tam/am-thanh-chuan.wav` (xem `am-thanh.md`):

```
ffmpeg -y -i tam/ghep.mp4 -i tam/am-thanh-chuan.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 192k -ar 48000 -shortest tam/co-am.mp4
```

## 5. Lệnh cuối: logo, phụ đề, xuất

```
ffmpeg -y -i tam/co-am.mp4 -i "nguon/logo-an-gia.png" -filter_complex "[1:v]scale=180:-1[logo];[0:v][logo]overlay=W-w-48:140[v1];[v1]subtitles=phu-de.srt:force_style='FontName=Arial,FontSize=11,Bold=1,PrimaryColour=&H00FFFFFF,OutlineColour=&H00000000,BorderStyle=1,Outline=2,Shadow=0,Alignment=2,MarginV=70'[v]" -map "[v]" -map 0:a -c:v libx264 -preset medium -crf 20 -pix_fmt yuv420p -r 30 -c:a copy -movflags +faststart tam/ban-cuoi.mp4
```

| Thành phần | Ý nghĩa |
|---|---|
| `scale=180:-1` | Logo rộng 180 điểm ảnh, giữ tỉ lệ |
| `overlay=W-w-48:140` | Góc trên phải, cách mép phải 48, mép trên 140 (tránh vùng giao diện trên cùng) |
| `subtitles=phu-de.srt` | Đốt phụ đề; tên tệp tương đối |
| `force_style` | Kiểu chữ; màu viết dạng `&HAABBGGRR` (xem `phu-de-srt.md`) |
| `-movflags +faststart` | Video phát được ngay khi đang tải |

Logo chép vào `nguon/` trước khi chạy. Tên tệp theo `02_thuong-hieu.docx` mục 5; với An Gia, `logo-an-gia.png` là tệp giả định nên người dùng phải cung cấp tệp thật. Nếu máy đã cài font Be Vietnam Pro (font của An Gia theo mục 5), đổi `FontName=Arial` thành `FontName=Be Vietnam Pro`.

Kiểm tra xong thì chép `tam/ban-cuoi.mp4` thành `../NN_video-[ten]_9x16.mp4`, tức nằm thẳng trong `02-ket-qua/` với số tiếp theo (liệt kê `02-ket-qua/` trước). Tệp cùng tên đã có thì chuyển bản cũ vào `_backup/` trước.

## 6. Cảnh kết nền màu thương hiệu (tùy chọn)

Tạo cảnh kết 2 giây, nền màu chính, logo giữa, một dòng chữ. Chữ để trong tệp `chu-ket.txt` (UTF-8) để tránh lỗi ký tự đặc biệt.

Windows:

```
ffmpeg -y -f lavfi -i "color=c=0x2F5D50:s=1080x1920:d=2:r=30" -i "nguon/logo-an-gia.png" -filter_complex "[1:v]scale=420:-1[logo];[0:v][logo]overlay=(W-w)/2:(H-h)/2-120,drawtext=fontfile='C\:/Windows/Fonts/arialbd.ttf':textfile=chu-ket.txt:fontcolor=white:fontsize=64:x=(w-text_w)/2:y=h/2+160,format=yuv420p[v]" -map "[v]" -c:v libx264 -crf 18 tam/c99-ket.mp4
```

macOS: thay `fontfile` bằng đường dẫn font trên máy, ví dụ `fontfile='/System/Library/Fonts/Supplemental/Arial Bold.ttf'`.

`0x2F5D50` là màu chính xanh rêu của An Gia (`02_thuong-hieu.docx` mục 5, `#2F5D50`); cửa hàng khác thay bằng mã màu trong tệp thương hiệu của mình (bỏ dấu `#`, thêm `0x`). Thêm `file 'tam/c99-ket.mp4'` vào cuối `ds-canh.txt` trước bước ghép, và tính thêm 2 giây khi làm âm thanh.

Cảnh kết đã có logo lớn ở giữa, nên ở lệnh cuối (mục 5) tắt logo góc trong 2 giây cuối bằng `enable`, ví dụ video dài 32 giây: `overlay=W-w-48:140:enable='lt(t,30)'`.

## 8. Kiểm tra bản ffmpeg có đủ bộ lọc

Một số bản ffmpeg rút gọn (đi kèm phần mềm khác hoặc tự biên dịch) thiếu bộ lọc và báo `No such filter`. Kiểm tra:

```
ffmpeg -hide_banner -filters
```

Cần có: `subtitles`, `drawtext`, `sidechaincompress`, `loudnorm`, `ebur128`, `afftdn`, `xfade`, `boxblur`, `apad`, `color`, `anullsrc`. Thiếu thì đề xuất người dùng cài bản đầy đủ theo `SKILL.md` mục 2 (hỏi trước khi cài).

Toàn bộ lệnh trong tệp này đã chạy thử ngày 16/12/2026 trên Windows với ffmpeg 6.1.1 (bản dựng gyan.dev, gói essentials) bằng clip tổng hợp: cắt, chuẩn hóa clip dọc và ngang, cảnh kết có chữ tiếng Việt, ghép, chuyển cảnh, giọng, nhạc tự hạ, chuẩn âm lượng hai lượt (đo lại đạt -14,0 LUFS), logo, đốt phụ đề tiếng Việt.

## 7. Trích khung hình kiểm tra

```
ffmpeg -y -ss 1 -i tam/ban-cuoi.mp4 -frames:v 1 tam/kiem-tra-01.jpg
ffmpeg -y -ss 15 -i tam/ban-cuoi.mp4 -frames:v 1 tam/kiem-tra-02.jpg
ffmpeg -y -sseof -2 -i tam/ban-cuoi.mp4 -frames:v 1 tam/kiem-tra-03.jpg
```

Mở ảnh và video cho người dùng xem: Windows `Start-Process "đường dẫn"`, macOS `open "đường dẫn"`.
