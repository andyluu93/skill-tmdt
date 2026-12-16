# Âm thanh: giọng đọc, nhạc nền, chuẩn âm lượng

## 1. Giọng đọc tiếng Việt

Các nguồn giọng đọc, theo thứ tự đề xuất:

| Nguồn | Ưu điểm | Lưu ý |
|---|---|---|
| Chủ cửa hàng tự thu bằng điện thoại | Giọng thật, tạo tin cậy, không tốn phí | Thu nơi yên tĩnh, điện thoại cách miệng khoảng 20 cm, mỗi cảnh một tệp |
| Công cụ chuyển văn bản thành giọng nói người dùng đã có (ví dụ skill `giong-doc` nếu máy đã cài) | Nhanh, sửa lời dễ | Kiểm tra quyền dùng thương mại của công cụ; nghe lại phát âm số, tên riêng |
| Thuê người đọc | Chất lượng cao | Có hợp đồng quyền sử dụng |

Không tự cài thư viện chuyển văn bản thành giọng nói khi người dùng chưa đồng ý.

Chuyển tệp ghi âm điện thoại về định dạng thống nhất, lọc tiếng ù tần số thấp và giảm tạp âm nhẹ:

```
ffmpeg -y -i "giong/giong-01.m4a" -af "highpass=f=80,afftdn=nf=-25" -ar 48000 -ac 2 tam/g01-sach.wav
```

Đệm khoảng lặng cho tệp giọng bằng đúng độ dài cảnh (ví dụ cảnh dài 3 giây):

```
ffmpeg -y -i tam/g01-sach.wav -af "apad=whole_dur=3" -t 3 -ar 48000 -ac 2 tam/g01.wav
```

Cảnh không có lời: tạo khoảng lặng đúng độ dài:

```
ffmpeg -y -f lavfi -i "anullsrc=r=48000:cl=stereo" -t 2 tam/g99.wav
```

Ghép các tệp giọng theo thứ tự cảnh: tạo `ds-giong.txt` (`file 'tam/g01.wav'`...), rồi:

```
ffmpeg -y -f concat -safe 0 -i ds-giong.txt -c:a pcm_s16le tam/giong.wav
```

Tổng độ dài `tam/giong.wav` phải bằng tổng độ dài hình `tam/ghep.mp4` (đo bằng `ffprobe`).

## 2. Nhạc nền

- Chỉ dùng nhạc có quyền sử dụng (nhạc tự mua bản quyền, thư viện miễn phí bản quyền có điều khoản rõ, nhạc tự tạo bằng công cụ cho phép dùng thương mại). Ghi nguồn nhạc vào ghi chú dự án.
- Nếu định dùng nhạc trong thư viện của nền tảng khi đăng: xuất video không nhạc nền, thêm nhạc ở bước đăng.

Trộn giọng và nhạc, nhạc tự hạ khi có lời (sidechain), lặp nhạc cho đủ độ dài, mờ dần 3 giây cuối (video 30 giây, bắt đầu mờ ở giây 27):

```
ffmpeg -y -i tam/giong.wav -stream_loop -1 -i "nguon/nhac.mp3" -filter_complex "[0:a]asplit=2[g1][g2];[1:a]volume=0.35,afade=t=out:st=27:d=3[n0];[n0][g1]sidechaincompress=threshold=0.03:ratio=10:attack=20:release=400[n1];[g2][n1]amix=inputs=2:duration=first:normalize=0[a]" -map "[a]" -ar 48000 -ac 2 tam/tron.wav
```

| Thành phần | Ý nghĩa |
|---|---|
| `-stream_loop -1` đặt trước `-i nhac` | Lặp nhạc vô hạn; `duration=first` cắt theo độ dài giọng |
| `volume=0.35` | Mức nhạc nền khi không có lời; chỉnh 0,2 đến 0,5 |
| `sidechaincompress` | Giọng điều khiển việc hạ nhạc; `ratio` càng lớn nhạc hạ càng sâu |
| `amix=...:normalize=0` | Trộn không tự giảm âm lượng từng nguồn (tùy chọn `normalize` có từ ffmpeg 4.4; bản cũ hơn bỏ tùy chọn này và tăng `volume` bù) |

Video không có giọng đọc, chỉ có nhạc: bỏ phần sidechain, dùng `[1:a]volume=0.8,afade=...` và cắt theo độ dài hình bằng `-t`.

## 3. Chuẩn âm lượng hai lượt (loudnorm)

Mục tiêu dùng trong khóa học: độ to tích hợp -14 LUFS, đỉnh thật tối đa -1,5 dBTP, dải độ to 11 LU. Đây là mức phổ biến cho video mạng xã hội; các nền tảng có thể tự điều chỉnh âm lượng khi phát.

Lượt 1, đo:

```
ffmpeg -i tam/tron.wav -af loudnorm=I=-14:TP=-1.5:LRA=11:print_format=json -f null -
```

Cuối kết quả có khối JSON: `input_i`, `input_tp`, `input_lra`, `input_thresh`, `target_offset`.

Lượt 2, chuẩn hóa bằng số đo được (thay các giá trị trong ngoặc vuông):

```
ffmpeg -y -i tam/tron.wav -af loudnorm=I=-14:TP=-1.5:LRA=11:measured_I=[input_i]:measured_TP=[input_tp]:measured_LRA=[input_lra]:measured_thresh=[input_thresh]:offset=[target_offset]:linear=true -ar 48000 tam/am-thanh-chuan.wav
```

`loudnorm` có thể đổi tần số lấy mẫu, nên luôn đặt lại `-ar 48000` ở đầu ra.

Đo lại video cuối để xác nhận:

```
ffmpeg -i tam/ban-cuoi.mp4 -af ebur128=peak=true -f null -
```

Đọc dòng `I:` (độ to tích hợp) và `Peak:` trong phần tóm tắt cuối. Chênh lệch nhỏ (trong khoảng 1 LU) là bình thường.

## 4. Giữ tiếng gốc của một cảnh

Cảnh cần tiếng thật (tiếng dầu xèo, tiếng dao thái) thì ở bước cắt cảnh không dùng `-an`, mà tách tiếng của cảnh đó:

```
ffmpeg -y -ss 2 -i "nguon/IMG_0420.MOV" -t 4 -vn -ar 48000 -ac 2 tam/g03-goc.wav
```

Dùng `tam/g03-goc.wav` (có thể trộn thêm giọng đọc của cảnh bằng `amix`) thay cho tệp giọng của cảnh 3 khi ghép `ds-giong.txt`.
