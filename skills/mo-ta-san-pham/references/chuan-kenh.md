# Khuôn mô tả sản phẩm theo kênh

Giới hạn ký tự, số ảnh, quy định danh mục của từng sàn thay đổi theo thời gian. Tệp này không ghi các giới hạn kỹ thuật; trước khi đăng, người phụ trách kiểm quy định hiện hành trong Kênh Người Bán Shopee và Trung tâm người bán TikTok Shop. Mọi độ dài dưới đây là quy ước nội bộ để dễ đọc.

Chỉ viết cho kênh có trong cột "Kênh đang bán" của sản phẩm. Dữ kiện lấy từ cột "Tên sản phẩm", "Nhóm hàng", "Thông số chính", "Chất liệu", "Bảo hành (tháng)" của sheet "Sản phẩm"; không thêm đặc điểm ngoài các cột này và tài liệu nhà sản xuất. Xưng hô, từ cấm theo `02_thuong-hieu.docx` mục 4, 6.

## 1. Shopee

### Tiêu đề
Cấu trúc: `[Loại sản phẩm] [Thương hiệu] [Đặc điểm chính] [Thông số then chốt] [Công dụng hoặc đối tượng dùng]`

- Loại sản phẩm đặt đầu, dùng đúng cách khách gọi (lấy từ nghiên cứu từ khóa nếu có).
- Mỗi từ khóa một lần. Không in hoa toàn bộ. Không ký tự trang trí.
- Không từ tuyệt đối ("tốt nhất", "rẻ nhất"), không giá, không khuyến mãi trong tiêu đề.

### Mô tả
```
[Mở đầu 2 câu: sản phẩm là gì, giải quyết việc gì trong bếp]

ĐẶC ĐIỂM NỔI BẬT
- [Lợi ích 1: đặc điểm trong kho + lợi ích cho người dùng]
- [Lợi ích 2]
- [4 đến 6 gạch ý]

THÔNG SỐ
- Kích thước: [..]
- Chất liệu: [..]
- Trọng lượng / dung tích: [..]
- [các thông số khác có trong kho]

HƯỚNG DẪN SỬ DỤNG VÀ BẢO QUẢN
- [Theo tài liệu nhà sản xuất trong kho; không có thì chỉ ghi lưu ý phổ biến, an toàn]

BẢO HÀNH VÀ ĐỔI TRẢ
- [Bảo hành: cột "Bảo hành (tháng)" và 03_chinh-sach-ban-hang.pdf mục 3; giá trị 0 thì ghi không bảo hành theo mục 3.1]
- [Đổi trả: mục 2.1, 2.2, 2.3, đủ điều kiện; nêu ngoại lệ mục 2.4 nếu thuộc nhóm Dao, thớt]
- [Không ghi phí, thời gian giao: đơn trên sàn theo quy định của sàn (chính sách mục 1)]

#[từ khóa 1] #[từ khóa 2] ...
```

### Từ khóa
5 đến 10 cụm: tên loại sản phẩm, cách gọi khác, chất liệu, kích thước, công dụng. Không tên thương hiệu khác.

## 2. TikTok Shop

Khách thường xem từ video sang, đọc trên điện thoại, cần nắm nhanh.

### Tiêu đề
Ngắn hơn bản Shopee: `[Loại sản phẩm] [Thương hiệu] [Đặc điểm chính] [Thông số then chốt]`.

### Mô tả
```
[1 câu mở đầu: kết quả người dùng nhận được]

- [Lợi ích 1]
- [Lợi ích 2]
- [3 đến 5 gạch ý, mỗi ý một dòng ngắn]

Thông số: [2 đến 4 thông số quan trọng nhất trên một hoặc hai dòng]
Bảo hành: [theo kho]
```

## 3. Website

### Phần SEO
| Thành phần | Quy ước |
|---|---|
| Thẻ tiêu đề (title) | `[Tên sản phẩm] [đặc điểm chính] | [Tên cửa hàng]`; đặt tên sản phẩm ở đầu, giữ gọn để không bị cắt khi hiển thị trên trang kết quả tìm kiếm |
| Mô tả (meta description) | 1 đến 2 câu: sản phẩm là gì, lợi ích chính, lời mời xem chi tiết |
| Đường dẫn | Chữ thường không dấu, nối bằng dấu gạch ngang ngắn: `chao-chong-dinh-an-gia-...` |
| Văn bản thay thế ảnh (alt) | Mô tả đúng nội dung ảnh, có tên sản phẩm |

### Nội dung trang
```
# [Tên sản phẩm]
[Đoạn giới thiệu 3 đến 4 câu]

## Vì sao nên chọn
- [3 đến 5 lợi ích]

## Thông số kỹ thuật
| Thông số | Giá trị |

## Hướng dẫn sử dụng và bảo quản

## Câu hỏi thường gặp
[3 câu hỏi, trả lời theo kho; lấy từ bộ câu hỏi của skill tu-van-khach nếu có]

## Giao hàng, đổi trả, bảo hành
[Giao hàng mục 1.1 đến 1.6 (bảng phí áp dụng cho đơn website); đổi trả mục 2; bảo hành mục 3; thanh toán mục 4. Ghi đúng con số, đủ điều kiện.]
```

Website là kênh duy nhất được ghi giá trong nội dung, và chỉ khi người dùng yêu cầu; giá lấy từ cột "Giá bán (VNĐ)"; nếu cột "Giá khuyến mãi (VNĐ)" có giá trị thì ghi kèm thời hạn theo sheet "Ghi chú", hết hạn thì bỏ.
