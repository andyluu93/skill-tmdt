# Prompt Google Flow: giữ sản phẩm nhất quán giữa các cảnh

Google Flow là công cụ tạo video của Google, dùng trong các gói Google AI trả phí (theo chương trình khóa học). Mỗi lần tạo cảnh tốn lượt của gói, nên chỉ tạo sau khi người dùng duyệt kịch bản.

## 1. Thông tin tra ngày 16/12/2026

Nguồn: trợ giúp Google Flow (support.google.com/flow), bài "Learn about Google Flow models & supported features" và "Create videos in Google Flow"; bài blog Google về Veo 3.1 "Ingredients to Video".

| Nội dung | Thông tin tra được | Mức chắc chắn |
|---|---|---|
| Chế độ tạo video từ ảnh tham chiếu | "Ingredients to Video": đưa ảnh tham chiếu (sản phẩm, nhân vật, bối cảnh) để giữ các yếu tố nhất quán | Tra được trên blog Google |
| Chế độ tạo từ khung đầu và khung cuối | "Frames to Video": đặt ảnh khung đầu, có thể thêm khung cuối | Tra được trên trợ giúp Flow |
| Tỉ lệ dọc 9:16 | Google thông báo ngày 13/01/2026 Ingredients to Video hỗ trợ tạo trực tiếp tỉ lệ 9:16 | Tra được trên blog Google |
| Thời lượng mỗi cảnh, mô hình nào hỗ trợ chế độ nào | Trang trợ giúp có bảng theo từng mô hình (Veo 3.1 Lite, Fast, Quality...); thời lượng mỗi cảnh khoảng vài giây đến khoảng 10 giây tùy mô hình | [Cần xác nhận lại]: chỉ đọc được qua trích đoạn, cần mở trang trực tiếp khi dạy |
| Số lượt tạo theo gói | Không tra | [Cần xác nhận lại] |

Tên nút, tên chế độ trên giao diện có thể đổi. Trước buổi học, mở Flow và đối chiếu lại.

## 2. Nguyên tắc giữ sản phẩm nhất quán

1. **Cùng một ảnh tham chiếu cho mọi cảnh**: ảnh sản phẩm thật của cửa hàng, nền sạch, đủ sáng, thấy rõ hình dáng. Dùng chế độ tạo từ ảnh tham chiếu hoặc khung đầu, không chỉ dùng chữ.
2. **Khối mô tả sản phẩm cố định**: một đoạn mô tả viết một lần, dán nguyên văn vào mọi prompt. Chỉ mô tả điều thấy trong ảnh và ghi trong kho (màu, chất liệu, hình dáng, kích thước, chi tiết nhận diện).
3. **Khối bối cảnh cố định**: cùng căn bếp, cùng ánh sáng, cùng tông màu cho cả video, ví dụ "bright modern Vietnamese home kitchen, light wood countertop, soft morning daylight from the left".
4. **Mỗi prompt chỉ thay phần hành động và góc máy.**
5. **Không yêu cầu chữ, logo, giá trong hình**: mô hình tạo video thường vẽ chữ sai. Chữ và logo chèn bằng `edit-video`.
6. **Không mô tả công dụng không có trong kho** (ví dụ khói bốc lên từ chảo "không khói" khi kho không ghi).

## 3. Khuôn một prompt

Viết prompt bằng tiếng Anh (thường cho kết quả ổn định hơn với mô hình tạo video; người dùng có thể thử tiếng Việt). Cấu trúc:

```
[Khung hình và góc máy], [chuyển động máy quay].
Subject: [KHỐI MÔ TẢ SẢN PHẨM CỐ ĐỊNH].
Action: [hành động trong cảnh, một hành động].
Setting: [KHỐI BỐI CẢNH CỐ ĐỊNH].
Lighting and style: [ánh sáng, phong cách], realistic product video, natural colors.
Vertical 9:16. No text, no logos, no watermark.
```

Ví dụ (An Gia, AG01; kích thước, chất liệu lấy từ `01_san-pham.xlsx`, sheet "Sản phẩm", dòng 5, cột F, G; màu và tay cầm lấy từ ảnh vì kho không ghi):

```
Close-up, slow push-in at countertop height.
Subject: a 26 cm round non-stick frying pan, 5.5 cm deep, cast aluminum body, [màu lớp chống dính theo ảnh],
[tay cầm theo ảnh], flat stainless steel induction base, exactly as in the reference image.
Action: a hand places the pan onto a black induction cooktop, the cooktop display lights up.
Setting: bright modern Vietnamese home kitchen, light wood countertop, soft morning daylight from the left.
Lighting and style: soft natural light, shallow depth of field, realistic product video, natural colors.
Vertical 9:16. No text, no logos, no watermark.
```

## 4. Chuyển động máy quay hay dùng

| Mục đích | Cụm từ |
|---|---|
| Tiến dần vào sản phẩm | slow push-in |
| Lướt ngang | slow pan left to right |
| Vòng quanh sản phẩm | slow orbit around the product |
| Nhìn từ trên xuống | top-down shot |
| Đứng yên, chỉ hành động chuyển động | static camera |

## 5. Soát cảnh sau khi tạo

- So sản phẩm trong cảnh với ảnh thật: màu, tay cầm, hình dáng, số chi tiết. Khác thì tạo lại hoặc bỏ cảnh.
- Kiểm tra bàn tay, thực phẩm có biến dạng bất thường không.
- Không có chữ, logo lạ trong hình.
- Ghi lại prompt và cảnh được giữ vào kịch bản để tạo lại khi cần.
- Video do AI tạo: tuân thủ quy định gắn nhãn nội dung AI của nền tảng đăng (nếu có); kiểm tra quy định hiện hành trước khi đăng.
