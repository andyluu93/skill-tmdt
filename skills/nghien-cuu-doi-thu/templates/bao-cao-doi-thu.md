Trạng thái: Chờ duyệt

# Báo cáo đối thủ và chân dung khách hàng: [nhóm hàng], [tên cửa hàng]

Ngày thu thập: [dd/mm/yyyy]. Người thực hiện: [tên]. Công cụ: [trình duyệt AI, Apify, tự chép, dữ liệu mẫu].

## 1. Phạm vi

| Mục | Nội dung |
|---|---|
| Sản phẩm của cửa hàng | [Mã SP, Tên sản phẩm; Giá bán (VNĐ), Giá khuyến mãi (VNĐ) theo `01_san-pham.xlsx`, sheet "Sản phẩm", dòng [..]] |
| Từ khóa | [...] |
| Khoảng giá | [từ] đến [đến] đồng |
| Nền tảng | [...] |
| Số sản phẩm cạnh tranh | [n] (tệp `NN_bang-san-pham-canh-tranh.csv`) |
| Số bình luận đã phân loại | [n] trên [tổng thu được]; loại [k] bình luận (lý do: ...) |
| Trang bị chặn, bỏ qua | [danh sách, lý do] |

## 2. Tổng quan thị trường (từ bảng sản phẩm cạnh tranh)

- Khoảng giá hiển thị: thấp nhất [..], cao nhất [..] đồng (nguồn: dòng số [..], [..]).
- Điểm nổi bật xuất hiện nhiều nhất trong tiêu đề: [điểm] ([x]/[n] sản phẩm).
- Hình thức định giá phổ biến: [giá gạch, combo, quà tặng] ([x]/[n] sản phẩm).

Không tính doanh thu, không quy đổi lượt bán.

## 3. Hồ sơ một đối thủ (lặp lại cho đối thủ A, B, C)

### Đối thủ [A]: [tên gian hàng]

| Mục | Nội dung | Nguồn |
|---|---|---|
| Nền tảng có mặt | [...] | [link] |
| Sản phẩm chủ lực | [...] | [link] |
| Khoảng giá hiển thị | [...] | [link, ngày] |
| Cách định giá | [...] | [link] |
| Thông điệp chính | [...] | [link] |
| Nội dung tương tác cao nhất | [dạng, ý chính 03 giây đầu, số tương tác hiển thị] | [link] |
| Khách khen (trích, đã ẩn tên) | "[...]" | [link] |
| Khách chê (trích, đã ẩn tên) | "[...]" | [link] |

## 4. Bảng so sánh 03 đối thủ

| Tiêu chí | Đối thủ A | Đối thủ B | Đối thủ C | Cửa hàng mình (theo kho) |
|---|---|---|---|---|
| Khoảng giá | | | | |
| Điểm sao, số đánh giá | | | | Tài liệu không đề cập (nếu chưa bán) |
| Thông điệp chính | | | | |
| Nội dung mạnh nhất | | | | |
| Nỗi lo khách nêu nhiều nhất | | | | |

## 5. Nỗi lo của khách hàng

| Hạng | Nhãn | Số bình luận | Tỉ lệ (công thức) | Trích dẫn | Nguồn |
|---|---|---|---|---|---|
| 1 | | | [x]/[n] = [..,.]% | | |

## 6. Lý do mua

| Hạng | Nhãn | Số bình luận | Tỉ lệ (công thức) | Trích dẫn | Nguồn |
|---|---|---|---|---|---|
| 1 | | | | | |

## 7. Câu hỏi khách hay hỏi trước khi mua

Dùng làm đầu vào cho skill `tu-van-khach`.

| Câu hỏi | Số lần gặp | Cửa hàng mình trả lời được từ kho? |
|---|---|---|
| | | Có (tệp, cột) / Chưa, `[Chờ bổ sung]` |

## 8. Chân dung khách hàng

### Chân dung [1]: [tên gọi ngắn, ví dụ "Người nội trợ bận rộn"]

| Đặc điểm | Mô tả | Căn cứ |
|---|---|---|
| Hoàn cảnh sử dụng | | Nhãn [..], video [..] |
| Việc cần giải quyết | | |
| Nỗi lo chính | | Mục 5, hạng [..] |
| Điều khiến họ quyết định mua | | Mục 6, hạng [..] |
| Kênh họ hay xem | | Bảng video |
| Câu họ hay nói (trích) | "[...]" | [link] |
| Tuổi, thu nhập, nơi sống | Bình luận công khai thường không cho biết; ghi "Tài liệu không đề cập" hoặc dẫn giả định của cửa hàng | `02_thuong-hieu.docx`, mục 2 (giả định, chưa kiểm chứng) |
| So với chân dung giả định của cửa hàng | [củng cố / khác ở điểm ...] | `02_thuong-hieu.docx`, mục 2 |

## 9. Gợi ý khai thác cho cửa hàng

Chỉ ghi gợi ý có căn cứ trong kho dữ liệu của cửa hàng. Mỗi dòng ghi tệp và cột chứng minh.

| Nỗi lo hoặc khoảng trống | Cửa hàng đáp ứng bằng | Căn cứ trong kho | Dùng cho |
|---|---|---|---|
| | | `01_san-pham.xlsx`, cột [..] | Kịch bản video, mô tả sản phẩm, câu hỏi thường gặp |

## 10. Nguồn dữ liệu kiểm chứng

| Nội dung | Tệp hoặc đường dẫn | Ngày |
|---|---|---|
| Bảng sản phẩm | `02-ket-qua/NN_bang-san-pham-canh-tranh.csv` | |
| Bảng bình luận | `02-ket-qua/NN_bang-binh-luan.csv` | |
| Sản phẩm của cửa hàng | `01-kho-du-lieu/01_san-pham.xlsx`, sheet "Sản phẩm", dòng [..] | |
| Chân dung giả định của cửa hàng | `01-kho-du-lieu/02_thuong-hieu.docx`, mục 2 | |
