# Lời giao việc mẫu cho subagent

Subagent không đọc được cuộc trò chuyện chính và không đọc được `CLAUDE.md` của dự án cửa hàng nếu lời giao việc không nhắc, nên lời giao việc phải tự đủ: mục tiêu, phạm vi, nguồn, khuôn đầu ra, tệp được ghi, ranh giới. Thay phần trong `[...]`. Mọi đường dẫn tính từ thư mục dự án cửa hàng `AI-TMDT`. Subagent không ghi vào `01-kho-du-lieu`.

## Cách A. Mỗi nền tảng một subagent (quét thị trường)

Giao 03 subagent cùng lúc trong một lượt, mỗi subagent một khối dưới đây.

### Subagent Shopee

```
Mục tiêu: lập bảng sản phẩm cạnh tranh trên Shopee cho [nhóm hàng] của cửa hàng [tên cửa hàng].
Từ khóa: [từ khóa 1], [từ khóa 2], [từ khóa 3]. Khoảng giá: [từ] đến [đến] đồng. Sắp theo Bán chạy.
Số lượng: tối đa 20 sản phẩm không trùng, tối đa 03 sản phẩm mỗi gian hàng.
Mỗi sản phẩm lấy thêm tối đa [10] đánh giá có nội dung, ẩn tên người đánh giá.
Công cụ: [lệnh trình duyệt AI hoặc tệp người dùng đã chép].
Đầu ra: ghi DUY NHẤT hai tệp 02-ket-qua/[NN-du-lieu-tho-nhom-hang]/shopee.csv và shopee-danh-gia.csv,
đúng cột trong skills/nghien-cuu-doi-thu/templates/bang-san-pham-canh-tranh.md, UTF-8 có BOM.
Ranh giới: chỉ trang công khai; gặp captcha hoặc trang xác minh thì DỪNG và báo lại, không thử lại;
không đăng nhập hộ; không ước lượng con số; ô không hiển thị để trống kèm ghi chú.
Báo cáo trả về: số sản phẩm, số đánh giá đã lấy, số trang bị chặn hoặc bỏ qua và lý do, đường dẫn tệp.
```

### Subagent TikTok

```
Mục tiêu: tìm 05 đến 10 video TikTok tương tác cao về [nhóm hàng] và lấy bình luận.
Từ khóa: [...]. Với mỗi video ghi: đường dẫn, kênh, lượt xem, thích, số bình luận hiển thị,
ý chính 03 giây đầu, dạng video. Lấy tối đa [20] bình luận mỗi video, ẩn tên người bình luận.
Đầu ra: DUY NHẤT [thư mục thô]/tiktok-video.csv và tiktok-binh-luan.csv.
Ranh giới: như subagent Shopee. Không thích, không bình luận, không theo dõi tài khoản nào.
Báo cáo trả về: số video, số bình luận, các trang bị chặn, đường dẫn tệp.
```

### Subagent Facebook

```
Mục tiêu: tìm bài đăng công khai trên Trang của các gian hàng [nhóm hàng] và câu hỏi trong nhóm
cộng đồng CÔNG KHAI liên quan. Không vào nhóm kín.
Đầu ra: DUY NHẤT [thư mục thô]/facebook-bai-dang.csv và facebook-binh-luan.csv.
Ranh giới: như subagent Shopee.
```

## Cách B. Mỗi đối thủ một subagent (hồ sơ sâu)

Dùng sau khi người dùng đã chọn 03 đối thủ.

```
Mục tiêu: lập hồ sơ đối thủ [tên gian hàng] cho cửa hàng [tên cửa hàng], nhóm hàng [nhóm hàng].
Đường dẫn đã biết: Shopee [link], TikTok [link], Facebook [link] (bỏ nền tảng nào không có).
Cần: sản phẩm chủ lực và khoảng giá hiển thị; cách định giá (giá gạch, combo, quà tặng);
thông điệp chính trong tiêu đề, ảnh bìa, video; 03 nội dung có tương tác hiển thị cao nhất;
tối đa [40] bình luận, đánh giá đã ẩn tên, gắn nhãn Nỗi lo hoặc Lý do mua.
Đầu ra: DUY NHẤT 02-ket-qua/[NN-du-lieu-tho-nhom-hang]/doi-thu-[a|b|c].md theo mục "Hồ sơ một đối thủ"
trong skills/nghien-cuu-doi-thu/templates/bao-cao-doi-thu.md.
Ranh giới: chỉ trang công khai; dừng khi gặp xác minh; mọi con số kèm đường dẫn và ngày;
điểm mạnh, điểm yếu phải trích từ lời khách, không phải nhận định của subagent; không viết câu so sánh
hạ thấp đối thủ.
```

## Lưu ý điều phối

- Nếu công cụ trình duyệt chỉ có một phiên dùng chung, giao các subagent cần trình duyệt chạy lần lượt; phần đọc tệp thô và gắn nhãn có thể chạy song song.
- Agent chính là người duy nhất ghép các tệp trong thư mục dữ liệu thô thành bảng và báo cáo cuối.
- Subagent báo bị chặn: agent chính không tự giao lại ngay, mà hỏi người dùng chọn phương án (tự chép, dữ liệu mẫu, bỏ nền tảng đó).
