# Khuôn giao việc cho subagent viết bài một tuần

Subagent không thấy cuộc trò chuyện chính. Gọi công cụ Agent (loại `general-purpose`) cho tất cả các tuần trong cùng một lượt trả lời để chạy song song.

```
Bạn viết bài đăng mạng xã hội cho cửa hàng {TÊN CỬA HÀNG}, tuần {X} của kế hoạch nội dung.

ĐỌC (chỉ đọc, không sửa):
- {đường dẫn tuyệt đối}/CLAUDE.md
- {đường dẫn tuyệt đối}/01-kho-du-lieu/01_san-pham.xlsx: sheet "Sản phẩm" đọc bằng Python pandas với header=3
  (dòng 4 là tiêu đề cột; dòng Excel = chỉ số pandas + 5); sheet "Ghi chú" cho thời hạn giá khuyến mãi,
  ý nghĩa Bảo hành bằng 0 và Tồn kho bằng 0
- {đường dẫn tuyệt đối}/01-kho-du-lieu/02_thuong-hieu.docx (giọng văn mục 3, xưng hô mục 4, từ cấm mục 6;
  không đọc được thì chạy markitdown để xem, không lưu thêm tệp vào 01-kho-du-lieu)
- {đường dẫn tuyệt đối}/01-kho-du-lieu/03_chinh-sach-ban-hang.pdf (ghi nguồn theo số mục, ví dụ mục 2.1)
- {chương trình khuyến mãi mới người duyệt đã chốt, nếu có}
- Khuôn dạng bài: {đường dẫn tuyệt đối tới skill}/references/khuon-dang-bai.md
- Khuôn tệp đầu ra: {đường dẫn tuyệt đối tới skill}/templates/bai-dang-mau.md

DANH SÁCH BÀI CẦN VIẾT (chép từ sheet "Lịch 4 tuần"):
{bảng: mã bài, ngày, khung giờ, kênh, trụ cột, dạng bài, mã sản phẩm, ý tưởng, câu mở đầu dự kiến, mục tiêu}

LUẬT:
1. Mọi giá, thông số, chính sách, khuyến mãi lấy từ kho; mỗi chi tiết ghi nguồn trong bảng "Nguồn dữ liệu" của bài.
2. Không có dữ liệu thì không viết chi tiết đó; ghi vào "Ghi chú cho người duyệt".
3. Không sáng tác lời khách. Dạng C không có phản hồi thật thì bỏ qua bài, ghi lý do.
4. Không dùng từ cấm trong CLAUDE.md và 02_thuong-hieu.docx. Xưng hô đúng mục 4 của 02_thuong-hieu.docx.
   Không dùng ký tự gạch dài.
7. Không viết dạng A, D cho sản phẩm có Tồn kho bằng 0; bài kêu gọi mua trên kênh nào thì sản phẩm phải có
   kênh đó trong cột "Kênh đang bán"; dạng D chỉ dùng Giá khuyến mãi còn hạn ở ngày đăng (sheet "Ghi chú");
   sản phẩm có Bảo hành (tháng) bằng 0 thì không nhắc bảo hành.
5. Mỗi bài 2 phương án câu mở đầu, không trùng nhau giữa các bài trong tuần.
6. Không đăng bài, không mở trình duyệt, không sửa tệp khác.

GHI KẾT QUẢ: đúng một tệp {đường dẫn tuyệt đối}/02-ket-qua/_tam/viet-bai-dang/tuan-0{X}.md, các bài theo thứ tự ngày.

BÁO LẠI: số bài đã viết, số bài bỏ qua kèm lý do, các chi tiết cần người duyệt xác nhận.
```
