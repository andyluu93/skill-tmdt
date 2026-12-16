# skill-tmdt: bộ Skill Claude Code cho khối Thương mại điện tử

Bộ Skill và Agent dùng trong lớp **"Ứng dụng AI cho Thương mại điện tử và Bán hàng"** của CES Global, áp dụng từ Buổi 2 (Skill, Agent, Subagent, MCP) và dùng tiếp ở Buổi 3, 4. Bộ skill chuẩn hóa các nghiệp vụ lặp lại của cửa hàng trực tuyến: lập kế hoạch nội dung, viết bài đăng, mô tả sản phẩm, tư vấn khách hàng, nghiên cứu đối thủ, sản xuất video, soát nội dung trước khi đăng.

Mọi skill dùng chung một **kho dữ liệu cửa hàng** (`01-kho-du-lieu/`, dựng ở Buổi 1) và một bộ luật trong `CLAUDE.md` của dự án (mẫu ở `templates/CLAUDE.md`). Ví dụ xuyên suốt là cửa hàng mẫu **Gia dụng An Gia** (đồ gia dụng nhà bếp, bán trên Shopee, TikTok Shop, Trang Facebook và website; dữ liệu giả lập do CES Global xây dựng).

Ba nguyên tắc chung của mọi skill:
1. **Chỉ dùng dữ liệu trong kho.** Thiếu thì hỏi người dùng hoặc ghi `[Chờ bổ sung]`, không bịa giá, thông số, chính sách, lời khách.
2. **Không tự đăng, không tự gửi.** Kết quả là bản nháp trạng thái "Chờ duyệt" trong `02-ket-qua/`.
3. **Soát trước khi giao.** Nội dung sắp đăng đi qua agent `soat-noi-dung`.

## Danh mục

| Loại | Tên | Việc | Buổi | Chia subagent |
|---|---|---|---|---|
| Skill | `content-plan` | Kế hoạch nội dung 4 tuần Facebook, TikTok, Shopee Feed: trụ cột, tần suất, lịch theo ngày, mục tiêu, KPI; xuất Excel 5 sheet | 3, 4 | Mỗi kênh một subagent, gộp và cân lịch |
| Skill | `viet-bai-dang` | Bài Facebook, chú thích TikTok, bài Shopee Feed theo giọng thương hiệu; 6 dạng bài A đến F có khuôn | 2, 4 | Mỗi tuần một subagent khi viết theo lô |
| Skill | `mo-ta-san-pham` | Mô tả chuẩn Shopee, TikTok Shop, website: tiêu đề, gạch ý, thông số, từ khóa, SEO | 2 | Mỗi sản phẩm một subagent (10 sản phẩm song song) |
| Skill | `tu-van-khach` | Bộ câu hỏi thường gặp, mẫu trả lời bình luận, tin nhắn, xử lý phàn nàn; không có trong kho thì nói không có | 2, 4 | Theo nhóm hàng khi danh mục lớn |
| Skill | `nghien-cuu-doi-thu` | Thu thập dữ liệu công khai Shopee, TikTok, Facebook; phân tích 03 đối thủ; chân dung khách hàng | 3 | Theo đối thủ hoặc theo nền tảng |
| Skill | `kich-ban-video` | Kịch bản video dọc 9:16 dài 15 đến 45 giây, chia cảnh, 03 phương án câu mở đầu, prompt Google Flow | 4 | Xem SKILL.md của skill |
| Skill | `edit-video` | Hoàn thiện video 9:16 từ clip có sẵn bằng Claude Code và ffmpeg: cắt ghép theo kịch bản, giọng đọc, phụ đề, nhạc nền, logo, xuất MP4 | 4 | Xem SKILL.md của skill |
| Skill | `opusclip-video` | Dùng OpusClip cắt video dài (livestream, video đánh giá) thành clip ngắn 9:16 có phụ đề; chọn clip, soát phụ đề, viết chú thích, lịch đăng có duyệt | 4 | Xem SKILL.md của skill |
| Agent | `soat-noi-dung` | Soát mọi nội dung trước khi đăng: con số, giá, chính sách không có trong kho, từ cấm, sai giọng, thông tin cá nhân; trả bảng lỗi; chỉ đọc | 2 đến 6 | Có thể chạy nhiều agent song song |

Bốn skill `nghien-cuu-doi-thu`, `kich-ban-video`, `edit-video`, `opusclip-video` do một nhóm soạn riêng trong cùng kho mã; mô tả trong bảng là tóm tắt, chi tiết xem `SKILL.md` của từng skill.

## Luồng dùng gợi ý

```
nghien-cuu-doi-thu  ->  content-plan  ->  viet-bai-dang  ->  kich-ban-video  ->  edit-video / opusclip-video  ->  soat-noi-dung  ->  người duyệt  ->  đăng
(Buổi 3)                (Buổi 3, 4)        mo-ta-san-pham     (Buổi 4)            (Buổi 4)                          (mọi bước)
                                           (Buổi 2)
                                           tu-van-khach chạy song song suốt quá trình bán hàng
```

1. **Nghiên cứu**: `nghien-cuu-doi-thu` lập báo cáo đối thủ, chân dung khách hàng (nơi lưu theo SKILL.md của skill đó).
2. **Kế hoạch**: `content-plan` đọc kho và nghiên cứu, ra lịch 4 tuần dạng Excel. Người duyệt chốt lịch.
3. **Viết**: `viet-bai-dang` viết bài theo lô từ lịch; `mo-ta-san-pham` viết mô tả cho trang sản phẩm.
4. **Video**: `kich-ban-video` viết kịch bản cho các bài video trong lịch; `edit-video`, `opusclip-video` hoàn thiện video.
5. **Soát**: agent `soat-noi-dung` soát từng lô; người phụ trách duyệt; chỉ bài "Đã duyệt" mới được đăng, quy trình đăng dừng ở bước xác nhận.

`tu-van-khach` dùng độc lập bất cứ lúc nào có câu hỏi, bình luận, phàn nàn của khách.

## Cài đặt

### Bước 1. Chuẩn bị dự án cửa hàng

Thư mục dự án dựng ở Buổi 1 (ví dụ `D:\AI-TMDT`) có cấu trúc:

```
AI-TMDT\
├── CLAUDE.md
├── 01-kho-du-lieu\                  dữ liệu gốc, giữ nguyên tên tệp
│   ├── 01_san-pham.xlsx             sheet "Sản phẩm" (tiêu đề cột ở dòng 4, AG01 đến AG10), sheet "Ghi chú"
│   ├── 02_thuong-hieu.docx          giọng văn, xưng hô, màu, từ cấm
│   └── 03_chinh-sach-ban-hang.pdf   giao hàng, đổi trả, bảo hành, thanh toán (mục 1.1 đến 4.5)
├── 02-ket-qua\                      mọi tài liệu AI soạn, chờ duyệt
└── _backup\
```

Bộ skill đọc đúng tên tệp và tên cột trên. Cửa hàng khác dùng tên cột khác thì sửa mục 2 của `CLAUDE.md` và đối chiếu lại skill.

### Bước 2. Chép CLAUDE.md mẫu, skill và agent

**CLAUDE.md mẫu** nằm ở `templates/CLAUDE.md` (không đặt ở gốc kho mã để không bị nạp khi mở chính kho mã này). Chép vào gốc dự án:

- Dự án chưa có `CLAUDE.md`: chép `templates\CLAUDE.md` thành `AI-TMDT\CLAUDE.md`, điền phần trong `[...]`.
- Dự án đã có `CLAUDE.md` từ Buổi 1: không ghi đè. Chuyển bản cũ vào `AI-TMDT\_backup\CLAUDE_yymmdd-HHmm.md` rồi chép bản mới, hoặc chỉ bổ sung các mục còn thiếu (mục 2 kho dữ liệu, mục 3 luật an toàn, mục 6 danh mục skill).

**Skill và agent**, chọn một trong hai phạm vi:

| Phạm vi | Skill chép vào | Agent chép vào | Khi nào chọn |
|---|---|---|---|
| Dự án (khuyến nghị cho lớp học) | `AI-TMDT\.claude\skills\<ten-skill>\` | `AI-TMDT\.claude\agents\soat-noi-dung.md` | Skill chỉ dùng cho cửa hàng này, đi kèm thư mục dự án |
| Cá nhân | `~/.claude/skills/<ten-skill>/` (Windows: `C:\Users\<tên>\.claude\skills\`) | `~/.claude/agents/soat-noi-dung.md` | Dùng cho mọi dự án trên máy |

Chép **nguyên thư mục** của từng skill (gồm `SKILL.md`, `references/`, `templates/`, `scripts/`), không chỉ tệp `SKILL.md`.

Ví dụ trên Windows (PowerShell), chạy từ thư mục kho mã này:

```powershell
$duAn = "D:\AI-TMDT"
New-Item -ItemType Directory -Force "$duAn\.claude\skills", "$duAn\.claude\agents" | Out-Null
Copy-Item -Recurse skills\* "$duAn\.claude\skills\"
Copy-Item agents\soat-noi-dung.md "$duAn\.claude\agents\"
if (Test-Path "$duAn\CLAUDE.md") {
    Move-Item "$duAn\CLAUDE.md" "$duAn\_backup\CLAUDE_$(Get-Date -Format yyMMdd-HHmm).md"
}
Copy-Item templates\CLAUDE.md "$duAn\CLAUDE.md"
```

### Bước 3. Kiểm tra

1. Mở Claude Desktop, chế độ Code, chọn thư mục dự án cửa hàng (mở phiên mới sau khi chép để Claude Code nạp skill).
2. Gõ `/` để xem danh sách: các skill hiện theo tên thư mục.
3. Gõ `/agents` để thấy `soat-noi-dung`.
4. Thử: "Viết mô tả Shopee cho AG01". Claude phải tự gọi `mo-ta-san-pham`, đọc `01-kho-du-lieu/01_san-pham.xlsx` với dòng tiêu đề ở dòng 4, ghi bản nháp vào `02-ket-qua`.

### Yêu cầu phụ trợ

- Python có `pandas`, `openpyxl` để đọc `01_san-pham.xlsx` và chạy `content-plan/scripts/xuat-excel.py`.
- `markitdown` để xem nội dung tệp Word khi Claude Code không đọc trực tiếp được (tùy chọn).

## Cấu trúc kho mã

```
skill-tmdt/
├── README.md
├── templates/
│   └── CLAUDE.md                      mẫu CLAUDE.md cho dự án cửa hàng (chép vào AI-TMDT\CLAUDE.md)
├── agents/
│   └── soat-noi-dung.md
└── skills/
    ├── content-plan/                  SKILL.md, references/, templates/, scripts/xuat-excel.py
    ├── viet-bai-dang/                 SKILL.md, references/, templates/
    ├── mo-ta-san-pham/                SKILL.md, references/, templates/
    ├── tu-van-khach/                  SKILL.md, references/, templates/
    ├── nghien-cuu-doi-thu/
    ├── kich-ban-video/
    ├── edit-video/
    └── opusclip-video/
```

## Căn cứ kỹ thuật

Cấu trúc skill và agent theo tài liệu chính thức của Claude Code, **tra ngày 16/12/2026**:
- Agent Skills: https://code.claude.com/docs/en/skills (frontmatter `name`, `description`; vị trí `.claude/skills/` và `~/.claude/skills/`; khuyến nghị `SKILL.md` dưới 500 dòng, tài liệu chi tiết tách sang tệp đi kèm; phần mô tả kích hoạt bị cắt ở 1.536 ký tự nên từ khóa kích hoạt đặt đầu).
- Subagent: https://code.claude.com/docs/en/sub-agents (tệp Markdown có frontmatter `name`, `description`, `tools`; vị trí `.claude/agents/` và `~/.claude/agents/`; subagent chạy song song, mỗi subagent có ngữ cảnh riêng và không thấy cuộc trò chuyện chính, nên bản giao việc phải tự đủ thông tin).

Các skill gọi subagent bằng công cụ Agent của Claude Code (loại `general-purpose`), gửi nhiều lời gọi trong cùng một lượt trả lời để chạy song song. Khuôn giao việc nằm trong `references/giao-viec-subagent.md` của từng skill.

## An toàn

- Không đưa mật khẩu, mã khóa (API key), mã OTP vào bất kỳ tệp nào của kho mã hay dự án.
- Skill không đăng bài, không gửi tin, không sửa trang sản phẩm trên sàn. Việc đăng do người phụ trách thực hiện sau khi duyệt.
- Dữ liệu An Gia trong các ví dụ là dữ liệu giả lập phục vụ học tập.
