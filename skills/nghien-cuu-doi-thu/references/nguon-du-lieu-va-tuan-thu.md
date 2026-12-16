# Nguồn dữ liệu từng nền tảng và nguyên tắc tuân thủ

Tài liệu tham khảo của skill `nghien-cuu-doi-thu`. Giao diện các nền tảng thay đổi thường xuyên; tên nút, vị trí thông tin dưới đây là mô tả chung, khi chạy thật phải đọc trên trang.

## 1. Dữ liệu cần lấy và nơi hiển thị

| Dữ liệu | Shopee | TikTok | Facebook |
|---|---|---|---|
| Tên sản phẩm, gian hàng | Trang kết quả tìm kiếm, trang sản phẩm | Giỏ hàng gắn trong video (nếu có), trang cửa hàng TikTok Shop | Bài đăng, phần cửa hàng của Trang (nếu có) |
| Giá | Trang sản phẩm (giá đang bán, giá gốc gạch ngang nếu có) | Trang sản phẩm TikTok Shop | Chỉ khi bài đăng ghi giá |
| Lượt bán | Số "đã bán" sàn hiển thị (thường làm tròn) | Số "đã bán" trên trang sản phẩm TikTok Shop nếu hiển thị | Không có |
| Đánh giá | Điểm sao, số lượt đánh giá, nội dung đánh giá | Đánh giá sản phẩm TikTok Shop nếu hiển thị | Đánh giá Trang nếu bật |
| Bình luận | Nội dung đánh giá | Bình luận dưới video | Bình luận dưới bài đăng, câu hỏi trong nhóm công khai |
| Tương tác nội dung | Không áp dụng | Lượt xem, thích, bình luận, chia sẻ hiển thị | Cảm xúc, bình luận, chia sẻ hiển thị |

Ô nào trang không hiển thị thì để trống và ghi chú "không hiển thị", không suy ra từ ô khác.

## 2. Cách lấy theo mức độ

1. **Trình duyệt AI trên hồ sơ Chrome của người dùng.** Phù hợp lớp học và khối lượng nhỏ (dưới 50 trang mỗi lần). Người dùng tự đăng nhập. Nếu máy đã cài skill `browser-own-profile`, có sẵn lệnh đọc sản phẩm bán chạy Shopee theo từ khóa và khoảng giá, và lệnh đọc bình luận một video TikTok; đọc `SKILL.md` của skill đó để dùng đúng lệnh và đúng ranh giới.
2. **Apify.** Phù hợp khối lượng lớn. Người dùng tự tạo tài khoản và tự nhập mã truy cập vào cấu hình (Claude không nhận, không ghi mã này vào tệp dự án). Mỗi "Actor" có điều khoản, chi phí riêng, đọc trang Actor trước khi chạy và báo chi phí dự kiến cho người dùng. Khóa học ghi Apify "có gói miễn phí"; mức miễn phí cụ thể phải tra trang giá Apify tại thời điểm dùng.
3. **Người dùng tự chép hoặc tự xuất.** Chép bảng vào Google Sheets hoặc tệp `.csv` theo đúng cột ở `templates/bang-san-pham-canh-tranh.md`; Claude chỉ làm phần chuẩn hóa và phân tích.
4. **Dữ liệu mẫu dự phòng.** Dùng khi nền tảng chặn truy cập trong giờ học. Ghi rõ trên báo cáo.

## 3. Nguyên tắc tuân thủ

- Đọc và tôn trọng điều khoản sử dụng của từng nền tảng. Nếu điều khoản cấm thu thập tự động với mục đích nào đó, dùng phương án tự chép.
- Chỉ đọc trang công khai, bằng tài khoản của chính người dùng.
- Gặp captcha, trang xác minh, thông báo giới hạn truy cập: dừng, báo người dùng, không thử lại liên tục.
- Không giả lập hành vi người dùng để né phát hiện (giả chuột, đổi dấu vân tay trình duyệt, xoay vòng IP, nhiều tài khoản).
- Không tương tác thay người dùng (thích, bình luận, theo dõi, nhắn tin).
- Ẩn danh người bình luận ngay khi ghi dữ liệu. Không lưu ảnh đại diện, đường dẫn trang cá nhân của người bình luận.
- Dữ liệu chỉ dùng nội bộ để phân tích. Không công bố lại nguyên văn danh sách bình luận.
- Không cài Playwright, Puppeteer hay thư viện điều khiển trình duyệt khi người dùng chưa đồng ý.

## 4. Chuẩn hóa dữ liệu

- Giá: lưu số nguyên, đơn vị đồng, bỏ dấu chấm ngăn cách. Giữ thêm cột `gia_hien_thi` nguyên văn.
- Lượt bán: lưu nguyên văn ở `luot_ban_hien_thi` (ví dụ "1,2k"). Không quy đổi.
- Điểm sao: số thập phân như trang hiển thị.
- Ngày: định dạng `dd/mm/yyyy`.
- Tệp `.csv`: mã hóa UTF-8 có BOM, phân cách bằng dấu phẩy, bọc ô có dấu phẩy trong ngoặc kép.

## 5. Loại bỏ trước khi phân tích bình luận

- Bình luận chỉ có biểu tượng cảm xúc, chỉ gắn thẻ người khác, chỉ có ký tự lặp.
- Bình luận quảng cáo gian hàng khác, đường dẫn lạ.
- Bình luận trùng nguyên văn (giữ một).
- Đánh giá ghi rõ "đánh giá để nhận xu" mà không có nội dung về sản phẩm.

Ghi số bình luận bị loại và lý do trong báo cáo để người duyệt biết mẫu số.
