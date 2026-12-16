# Khuôn bảng dữ liệu

Các cột dưới đây là cột của bảng **đối thủ** do skill tạo ra, viết không dấu để dễ xử lý; khác với cột của `01-kho-du-lieu/01_san-pham.xlsx` (sheet "Sản phẩm", cột có dấu như `Mã SP`, `Giá bán (VNĐ)`).

## 1. Bảng sản phẩm cạnh tranh (`NN_bang-san-pham-canh-tranh.csv`)

| Cột | Ý nghĩa | Ví dụ định dạng |
|---|---|---|
| `stt` | Số thứ tự | 1 |
| `nen_tang` | Shopee hoặc TikTok Shop | Shopee |
| `ten_sp` | Tên sản phẩm như trang hiển thị | Chảo chống dính đáy từ 26cm ... |
| `gian_hang` | Tên gian hàng | [tên gian hàng] |
| `gia_ban` | Giá đang bán, số nguyên, đồng | [số nguyên] |
| `gia_hien_thi` | Nguyên văn giá trên trang | [nguyên văn, ví dụ dạng ₫xxx.xxx] |
| `gia_goc` | Giá gạch ngang nếu có, để trống nếu không | [số nguyên hoặc để trống] |
| `luot_ban_hien_thi` | Nguyên văn số đã bán | 1,2k |
| `diem_sao` | Điểm đánh giá | 4,8 |
| `so_danh_gia` | Số lượt đánh giá hiển thị | 356 |
| `noi_gui` | Nơi gửi hàng nếu hiển thị | Hà Nội |
| `diem_noi_bat` | Điểm nổi bật đọc từ tiêu đề, phân tách bằng dấu chấm phẩy | đáy từ; tặng xẻng |
| `duong_dan` | Đường dẫn trang sản phẩm | https://... |
| `ngay_thu_thap` | dd/mm/yyyy | 16/12/2026 |
| `ghi_chu` | "không hiển thị", "dữ liệu mẫu"... | |

## 2. Bảng bình luận (`NN_bang-binh-luan.csv`)

| Cột | Ý nghĩa |
|---|---|
| `stt` | Số thứ tự |
| `nen_tang` | Shopee, TikTok, Facebook |
| `nguon` | Đường dẫn sản phẩm, video hoặc bài đăng |
| `doi_thu` | Gian hàng liên quan (nếu xác định được) |
| `noi_dung` | Nội dung đã ẩn tên, đã bỏ số điện thoại, địa chỉ |
| `so_sao` | Nếu là đánh giá có sao |
| `ngay` | Ngày bình luận nếu hiển thị |
| `nhom` | Nỗi lo, Lý do mua, Câu hỏi, Khác |
| `nhan` | Một hoặc nhiều nhãn, phân tách bằng dấu chấm phẩy |
| `ngay_thu_thap` | dd/mm/yyyy |

## 3. Bảng video, bài đăng (`tiktok-video.csv`, `facebook-bai-dang.csv` trong thư mục dữ liệu thô)

| Cột | Ý nghĩa |
|---|---|
| `duong_dan` | Đường dẫn |
| `kenh` | Tên kênh hoặc Trang |
| `luot_xem` | Nguyên văn nếu hiển thị |
| `luot_thich` | Nguyên văn |
| `so_binh_luan` | Nguyên văn |
| `mo_dau_3_giay` | Ý chính 03 giây đầu, viết lại bằng lời của mình |
| `dang_noi_dung` | Đánh giá, hướng dẫn, so sánh, livestream cắt lại, khác |
| `ngay_dang` | Nếu hiển thị |
| `ngay_thu_thap` | dd/mm/yyyy |
