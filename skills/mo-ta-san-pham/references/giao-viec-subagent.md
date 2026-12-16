# Khuôn giao việc cho subagent viết mô tả một sản phẩm

Gọi công cụ Agent (loại `general-purpose`) cho tất cả sản phẩm trong cùng một lượt trả lời để chạy song song. Subagent không thấy cuộc trò chuyện chính, nên điền đủ mọi phần trong `{...}`.

```
Bạn viết mô tả sản phẩm {MÃ SP} (dòng Excel {n}) của cửa hàng {TÊN CỬA HÀNG} cho các kênh: {kênh cần viết, đã đối chiếu cột "Kênh đang bán"}.

ĐỌC (chỉ đọc, không sửa):
- {đường dẫn tuyệt đối}/CLAUDE.md
- {đường dẫn tuyệt đối}/01-kho-du-lieu/01_san-pham.xlsx: sheet "Sản phẩm" đọc bằng Python pandas với header=3,
  chỉ dòng có cột "Mã SP" = {MÃ SP}; sheet "Ghi chú" cho ý nghĩa Bảo hành bằng 0, Tồn kho bằng 0
- {đường dẫn tuyệt đối}/01-kho-du-lieu/02_thuong-hieu.docx (giọng văn mục 3, xưng hô mục 4, từ cấm mục 6;
  không đọc được thì chạy markitdown để xem, không lưu thêm tệp vào 01-kho-du-lieu)
- {đường dẫn tuyệt đối}/01-kho-du-lieu/03_chinh-sach-ban-hang.pdf (ghi nguồn theo số mục)
- {tài liệu nhà sản xuất, nghiên cứu từ khóa nếu có}
- Khuôn kênh: {đường dẫn tuyệt đối tới skill}/references/chuan-kenh.md
- Khuôn đầu ra: {đường dẫn tuyệt đối tới skill}/templates/mo-ta-mau.md

QUY ƯỚC ĐÃ DUYỆT: {các điều người dùng sửa ở bản viết thử}

LUẬT:
1. Chỉ dùng dữ kiện trong kho. Mỗi chi tiết ghi nguồn (tệp, sheet, dòng, cột hoặc số mục) trong bảng Nguồn dữ liệu.
2. Ô trống trong kho thì bỏ phần đó, ghi vào Ghi chú cho người duyệt; không suy đoán.
3. Không ghi "chính hãng", "chứng nhận", công dụng sức khỏe khi kho không có căn cứ.
4. Không từ cấm, không tên thương hiệu khác, không ký tự gạch dài.
5. Không đăng, không mở trình duyệt, không sửa tệp nào khác.

GHI KẾT QUẢ: đúng một tệp {đường dẫn tuyệt đối}/02-ket-qua/_tam/mo-ta-san-pham/{MÃ SP}.md

BÁO LẠI: các ô dữ liệu trống, các điểm cần người duyệt xác nhận.
```
