# HƯỚNG DẪN SỬ DỤNG WEBAPP HÓA HỌC 10 – CHUYÊN ĐỀ 3 (TÍCH HỢP 5 GAME)

**Tác giả giải pháp:** Giáo viên: Lê Bá Nhẫn – Trường THPT Hòn Đất (Tỉnh An Giang)

## A. Hai chế độ sử dụng và hai hình thức lưu dữ liệu

| Nội dung | Mở `index.html` trực tiếp, không có mạng | Truy cập qua `server.py` tại trường |
|---|---|---|
| Học lý thuyết, xem sơ đồ, tra cứu 168 ví dụ chất | Có | Có |
| 5 game, luyện 166 câu, Đúng/Sai 25 bộ (100 ý) | Có | Có |
| Họ tên, lớp, lưu bài làm, xem lại đáp án và lời giải | Lưu cục bộ trên trình duyệt hiện tại | Lưu cục bộ, đồng thời gửi lên SQLite tại máy chủ |
| Thống kê nhiều học sinh, nhiều thiết bị | **Không** | **Có**, khi các thiết bị truy cập cùng địa chỉ máy chủ |
| Báo cáo giáo viên và CSV | Báo cáo cục bộ giới hạn | Có mật khẩu quản trị, dữ liệu SQLite |

**Quan trọng:** Máy chủ chưa được triển khai lên Internet hay hệ thống nhà trường chỉ vì bạn có file ZIP. Cần người phụ trách CNTT cài đặt/khởi chạy `server.py` trên máy chủ của đơn vị. Nếu mở tệp HTML độc lập, không thể tính được số người truy cập trên các máy khác nhau hoặc lấy kết quả từ máy khác.

## B. Cách dùng với học sinh

1. Truy cập vào địa chỉ WebApp của trường hoặc mở `index.html` trong Chrome/Edge.
2. Nhấn **👤 Nhập tên · lớp** góc trên phải, nhập đúng **Họ tên, Lớp**; đọc thông tin lưu dữ liệu rồi đồng ý trước khi làm bài. Giáo viên nên giới thiệu về quyền riêng tư và chính sách trường cho học sinh.
3. Mở **Học liệu**, chọn từng chặng: octet → liên kết ion → cộng hóa trị → hydrogen và van der Waals → ôn tập. Trong mỗi bài có phần **Kiến thức cần nắm**, phương pháp giải và ví dụ.
4. Mở **Thư viện chất** để tìm công thức, tên chất, bản chất liên kết; dùng trò chơi nhận diện công thức.
5. Mở **5 trò chơi tương tác** để chọn game, chặng, chế độ cá nhân/hai đội. Trả lời A–D, nhận gợi ý khi cần, xem lời giải và hoàn thành chặng. **Lịch sử và chi tiết câu hỏi xuất hiện cuối lượt chơi.**
6. Mở **Trung tâm luyện tập**, chọn chủ đề, bốn mức độ, số câu và thời gian. Đề thi thử chỉ hiện đáp án sau khi nộp. Sau nộp, mỗi câu có câu hỏi gốc, bốn lựa chọn, phương án đã chọn, đáp án đúng ghi rõ nội dung và lời giải.
7. Mở **Bài tập Đúng/Sai**, chọn chủ đề, số bộ và thời gian. Mỗi bộ gồm **4 nhận định**; chọn Đúng hoặc Sai cho mỗi nhận định. Nộp bài để xem kết quả từng ý và giải thích từng ý.
8. Mở **Tiến độ học tập** để xem những bài đã nộp từ hồ sơ trên thiết bị; nhấn **Xem lời giải** để ôn lại toàn bộ câu hỏi. Nếu máy chủ chưa kết nối, bài được lưu tại thiết bị và có thể gửi lại khi vào đúng máy chủ.

### Hướng dẫn riêng cho 5 trò chơi

- **Game 1 – Sứ mệnh Vũ trụ Liên kết:** Chọn hành tinh; trả lời đúng để thu thập sao và vượt qua những nhiệm vụ từ octet tới tổng ôn tập.
- **Game 2 – Nhà máy Ion Kỳ Diệu:** Chọn trạm trong dây chuyền; xác định ion, lập công thức, phân tích mạng tinh thể và kiểm tra liên kết.
- **Game 3 – Đường đua Orbital:** Chọn chặng đua và chế độ 1 hoặc 2 đội; hoàn thành câu hỏi để xe tiến tới vạch đích.
- **Game 4 – Thám tử Phân tử:** Chọn hồ sơ vụ án, phân tích chứng cứ, giải mã liên kết Lewis, orbital và phân cực.
- **Game 5 – Lâu đài Octet:** Chọn một trong năm cổng, hoàn thành câu hỏi và thu thập chìa khóa tri thức.

## C. Cách dùng với giáo viên

1. Ở góc trên phải, chọn **Chế độ: Giáo viên**.
2. Mở **Góc giáo viên** để sửa, thêm hoặc loại khỏi lượt chơi các câu hỏi A–D. Ngân hàng dùng chung được liên kết theo mã câu; câu sửa sẽ cập nhật game cùng dùng mã đó.
3. Kéo tới **Quản lý câu hỏi Đúng/Sai**: nhập câu dẫn, 4 nhận định, 4 đáp án Đúng/Sai và 4 lời giải; chọn `Duyệt sử dụng` sau khi thẩm định kiến thức.
4. Trước khi thay đổi ngân hàng, nhấn **Xuất JSON** để sao lưu. Có thể nhập lại JSON khi chuyển máy.
5. Khi dùng bản chạy máy chủ, kéo tới **Thống kê truy cập và bài đã nộp**: nhập mật khẩu quản trị được người quản trị máy chủ cấp, nhấn **Tải thống kê hệ thống**. Có thể xem số lượt truy cập, số trình duyệt duy nhất ước tính, số hồ sơ tham gia làm bài, bài đã nộp, và số học sinh tham gia thi thử; chọn **Tải CSV kết quả** để xuất báo cáo.

**Giới hạn bảo mật của chế độ Giáo viên ngoại tuyến:** chức năng chuyển giữa Giáo viên/Học sinh chỉ là giao diện, **không có cơ chế đăng nhập bảo mật cho phần biên tập câu hỏi**. Riêng báo cáo học sinh từ SQLite chỉ có thể truy cập với mật khẩu quản trị. Nếu cần bảo vệ tuyệt đối ngân hàng đề, chống sửa điểm, hoặc dùng làm kỳ thi chính thức, cần bổ sung đăng nhập xác thực và chấm điểm có giám sát phía máy chủ.

## D. Khởi động máy chủ lưu trữ dùng chung

Yêu cầu **Python 3.9+**, không cần cài thêm thư viện từ pip.

### Windows PowerShell

```powershell
cd "thu_muc_da_giai_nen"
$env:TEACHER_PASSWORD="DAT_MAT_KHAU_MANH_RIENG_CUA_TRUONG"
$env:HOA10_HOST="0.0.0.0"
$env:HOA10_PORT="8765"
python server.py
```

### Linux/macOS

```bash
cd /duong/dan/thu_muc_da_giai_nen
export TEACHER_PASSWORD='MAT_KHAU_MANH_RIENG_CUA_TRUONG'
export HOA10_HOST='0.0.0.0'
export HOA10_PORT='8765'
python3 server.py
```

Trên máy chủ, truy cập `http://127.0.0.1:8765/`. Máy học sinh trong cùng mạng có thể truy cập `http://DIA_CHI_IP_MAY_CHU:8765/` nếu cấu hình tường lửa cho phép. **Trước khi thu thập tên và kết quả học sinh thật, nhà trường cần triển khai HTTPS, kiểm soát truy cập/tường lửa và có sự chấp thuận/phương án bảo vệ dữ liệu phù hợp**. Máy chủ Python trong gói không tự cấp chứng chỉ TLS hoặc tự mở mạng Internet. Nếu đưa ra Internet, dùng reverse proxy HTTPS và cơ chế xác thực phù hợp theo quy định đơn vị.

Dữ liệu lưu ở `data/ket_qua.sqlite3` cùng các file nhật ký SQLite (`-wal`, `-shm` khi đang chạy). Nên sao lưu định kỳ CSDL sau khi dừng dịch vụ hoặc dùng cơ chế backup SQLite an toàn. **Không đưa thư mục `data/` hay mật khẩu giáo viên lên GitHub công khai.**

### Ý nghĩa chỉ số thống kê

- **Lượt truy cập:** số lần ứng dụng được tải khi chạy qua máy chủ kể từ lúc triển khai (không tính truy cập trước đó).
- **Trình duyệt truy cập ước tính:** số mã nhận diện trình duyệt cục bộ khác nhau; cùng người có thể dùng nhiều thiết bị, xóa dữ liệu hoặc đổi trình duyệt nên đây không phải số người thực duy nhất.
- **Học sinh đã tham gia:** số mã hồ sơ học sinh riêng biệt có ghi nhận bắt đầu hoạt động.
- **Học sinh tham gia thi thử:** số mã hồ sơ có bắt đầu bài với loại `exam`.
- **Lượt bài đã nộp:** số bài đã kết thúc và đồng bộ thành công; một học sinh có thể nộp nhiều bài.

**Không cam kết xác thực danh tính hoặc chống gian lận:** tên và lớp do học sinh tự nhập, điểm game và thi thử do trình duyệt tính trước khi gửi máy chủ. Phù hợp tự luyện và theo dõi tiến bộ, không nên xem là điểm thi chính thức được bảo mật.

## E. Bảo vệ dữ liệu học sinh

- Học sinh được yêu cầu đồng ý trước khi lưu tên, lớp, kết quả. Không thu thập số điện thoại, địa chỉ hay điểm của môn khác.
- Giáo viên nên thông báo rõ mục đích, thời hạn lưu trữ và người được phép tiếp cận dữ liệu theo quy trình của trường.
- Mã nhận diện học sinh được tạo cho từng hồ sơ trên trình duyệt; **không phải tài khoản xác thực**. Đổi thiết bị có thể tạo mã khác cho cùng học sinh.
- Cần có quy trình xóa dữ liệu tại máy chủ khi học sinh hoặc phụ huynh yêu cầu. Xóa cục bộ trong ứng dụng không tự xóa kết quả đã gửi máy chủ.
- Nên dùng máy chủ/mạng trường có HTTPS, mật khẩu quản trị đủ dài, không công khai trong HTML hoặc tài liệu phát cho học sinh.

## F. Cấu trúc file bàn giao

- `index.html`: phiên bản WebApp tự chứa; không tải thư viện trên Internet.
- `server.py`: máy chủ Python và SQLite cho thống kê đa thiết bị.
- `cau_hoi_dung_sai_25_bo_100_y.json`: 25 bộ câu mới, 4 ý/bộ, có giải thích.
- `ngan_hang_chung_5_game.json`: ngân hàng dùng chung 5 trò chơi từ phiên bản trước.
- `ngan_hang_luyen_tap_166_cau.json`: câu trắc nghiệm sẵn có.
- `SO_DO_TU_DUY_CHUONG_3.png`: sơ đồ tư duy tham khảo.
- `README_HUONG_DAN.md`: hướng dẫn này.
- `BAO_CAO_KIEM_THU.json`: kiểm thử đã chạy và giới hạn kiểm thử.

**Lưu ý nguồn câu mới:** 25 bộ Đúng/Sai là nội dung biên soạn bổ sung từ kiến thức Chuyên đề 3, **không phải câu trích nguyên văn** từ các tệp Word. Giáo viên cần thẩm định lần cuối trước khi dùng trong đề chính thức.
