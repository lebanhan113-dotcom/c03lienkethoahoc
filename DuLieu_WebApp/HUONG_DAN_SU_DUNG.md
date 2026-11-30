# WEBAPP HÓA HỌC 10 – CHUYÊN ĐỀ 3: LIÊN KẾT HÓA HỌC

## Bố cục bàn giao

```text
WebApp_Hoa10_3De_LuyenTap/
├── index.html                  ← TỆP CHẠY, NẰM NGOÀI
└── DuLieu_WebApp/             ← TẤT CẢ CÁC FILE CÒN LẠI (CHỈ MỘT THƯ MỤC)
    ├── ngan_hang_3_de.js      ← Dữ liệu của 3 đề, có hình / công thức nhúng
    ├── ngan_hang_3_de_chuong_3.json
    ├── DE_1_NGUON.docx
    ├── DE_2_NGUON.docx
    ├── DE_3_NGUON.docx
    ├── server.py
    ├── ... (học liệu và báo cáo)
```

**Không được di chuyển `index.html` vào trong `DuLieu_WebApp`, cũng không được tách `DuLieu_WebApp` sang vị trí khác.**

## Hướng dẫn học sinh làm ba đề mới

1. Giải nén toàn bộ ZIP; mở `index.html` trong Google Chrome/Edge.
2. Ở góc trên chọn **Học sinh**; nhấn **Nhập tên · lớp**, điền họ tên, lớp và đọc thông tin lưu trữ trước khi đồng ý.
3. Vào mục **3 đề thi từ Word** (hoặc **Luyện tập & đề thi → Ba đề luyện tập từ Word**).
4. Chọn Đề số 1, 2 hoặc 3. Mỗi đề gồm 18 câu trắc nghiệm A–D, 4 câu Đúng/Sai có 4 ý, 6 câu trả lời ngắn; thời gian 50 phút.
5. Chọn các đáp án, nhập kết quả, dùng nút **Câu trước / Câu tiếp** hoặc ô số câu; bài đang làm được tự lưu khi trình duyệt cho phép.
6. Nhấn **Nộp bài**. Nếu còn câu bỏ trống, chương trình yêu cầu xác nhận. Bài tự nộp khi hết giờ.
7. Xem điểm quy đổi trên 10, thống kê theo phần và **toàn bộ 28 câu kèm đáp án đúng và lời giải** của nguồn Word.
8. Mở **Tiến độ học tập → Lịch sử đã nộp → Xem lời giải** để xem lại.

Thang điểm luyện tập: 18 câu A–D x 0,25 = 4,5 điểm; 16 nhận định Đúng/Sai x 0,25 = 4,0 điểm; 6 câu trả lời ngắn x 0,25 = 1,5 điểm. Tổng = 10 điểm. Đây là thang điểm đề xuất cho WebApp luyện tập, không khẳng định là thang điểm kiểm tra chính thức.

## Nguồn đề và tình trạng kiểm định

- Đề 1: `CHUONG 3 HOA 10 - DE 1(2).docx`
- Đề 2: `CHUONG 3 HOA 10 - DE 2(2).docx` (trang bìa bên trong nguồn có ghi 'ĐỀ SỐ 1'; hệ thống tách theo tên tệp/tệp thứ hai)
- Đề 3: `CHUONG 3 HOA 10 - DE 3(2).docx`

**Cảnh báo:** Trong đề 1, câu acetylene liên kết σ/π bị nối vào cuối phần giải thích câu đứng trước và không có số câu. Hệ thống tách thành một câu riêng, có chú thích xuất xứ. Công thức/hình từ Word đã được chuyển đổi để hiển thị trong WebApp. Đáp án và lời giải giữ theo tài liệu nguồn; nếu nguồn có lỗi học thuật hay thuật ngữ, giáo viên phải thẩm định trước khi dùng vào đánh giá chính thức. Không tự khẳng định ngân hàng đã được sở/trường phê duyệt.

## Bảo toàn 5 game và học liệu hiện có

Hệ thống cũ vẫn có năm trò chơi: Sứ mệnh Vũ trụ, Nhà máy Ion, Đường đua Orbital, Thám tử Phân tử, Lâu đài Octet; cùng phần kiến thức cần nắm, sơ đồ tư duy, 166 câu luyện tập và 25 bộ Đúng/Sai/100 nhận định. Các mục này không thay thế ba đề Word mới.

## Lưu kết quả – ngoại tuyến và máy chủ

- **Ngoại tuyến**: tệp HTML lưu tên, lớp, tiến độ và bài làm vào bộ nhớ trình duyệt của thiết bị đang sử dụng khi trình duyệt cho phép. Nếu xóa dữ liệu trình duyệt hoặc dùng máy khác, kết quả không tự chuyển sang máy khác; giáo viên/học sinh nên sử dụng chức năng xuất/sao lưu.
- **Trực tuyến/nội bộ trường**: chạy máy chủ Python đi kèm để dùng chung SQLite. `server.py` nằm trong `DuLieu_WebApp`, còn `index.html` nằm bên ngoài như yêu cầu. Máy chủ phục vụ chính tệp HTML và `DuLieu_WebApp/ngan_hang_3_de.js`.

Ví dụ trên máy có cài Python (mở Terminal/PowerShell tại thư mục chứa `index.html`):

```bash
# Linux / macOS
export TEACHER_PASSWORD='doi-thanh-mat-khau-rat-manh'
python3 DuLieu_WebApp/server.py
```

```powershell
# Windows PowerShell
$env:TEACHER_PASSWORD = 'doi-thanh-mat-khau-rat-manh'
python DuLieu_WebApp/server.py
```

Mở `http://127.0.0.1:8765/` trên chính máy chủ. Khi trường muốn các thiết bị cùng truy cập, cần thiết lập `HOA10_HOST`, cổng, tường lửa, HTTPS và chính sách quản lý dữ liệu học sinh. Không công khai dịch vụ HTTP chưa bảo vệ lên Internet.

Máy chủ ghi số lượt truy cập, số người dùng trình duyệt ước tính, số học sinh dự thi, số lần nộp bài và kết quả theo lớp. Giáo viên nhập mật khẩu đã cấu hình để xem thống kê. Mật khẩu không nằm trong mã HTML. Chế độ giáo viên trong bản offline chỉ là chế độ UI, **không phải phân quyền bảo mật**.

## Thông tin tác giả

Giáo viên: **Lê Bá Nhẫn – Trường THPT Hòn Đất (Tỉnh An Giang)**.
