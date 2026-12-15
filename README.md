# HánXuôi (汉顺) — Web học tiếng Trung HSK 4 & Luyện 4 Kỹ năng

Ứng dụng web học tiếng Trung hiện đại cho người Việt bám sát **Giáo trình chuẩn HSK 4 · Tập 1** (10 bài chủ đề · 120 bài luyện 4 kỹ năng Nghe–Nói–Đọc–Viết · Kho 3.317 từ HSK 1–4 · Từ điển 119.210 mục bôi đen dịch nhanh · Sổ ghi chú & Ôn tập SRS · Bộ luật chấm điểm Nói & Viết công bằng 4 tiêu chí · Ảnh thực tế, Meme & Sticker mèo 3D).

- **Bản Web trực tuyến (GitHub Pages):** https://khaidz123321.github.io/ChineseWeb/
- **Bản chạy Local nhẹ (Python + Bottle + SQLite):** `python app.py` → http://127.0.0.1:8000

## Cách chạy nhanh

```powershell
python app.py
```

Sau đó mở trình duyệt tại: **http://127.0.0.1:8000**

- File cơ sở dữ liệu SQLite (`hanxuoi.db`) tự động khởi tạo và nạp dữ liệu mẫu ngay lần chạy đầu tiên.
- Có sẵn tài khoản dùng thử (`demo@hanxuoi.vn` / `hanxuoi123`) để trải nghiệm ngay, hoặc tạo tài khoản mới trong mục **Tài khoản**.

## Chạy kiểm thử tự động

```powershell
python -m unittest discover -s tests -v
```

## Tính năng đã xây dựng
1. **Trang chủ tối giản & 1 nút chính "Học tiếp"** kèm vòng mục tiêu ngày (5/15/30 phút) và chuỗi ngày học.
2. **Lộ trình học (Cấp 0 – Cấp 2, 6 bài học 6 bước hoàn chỉnh)** + nút **Học vượt** + **Kiểm tra xếp lớp 5 phút**.
3. **Bài học 6 bước tập trung (Focus Mode):**
   - Bước 1: Khởi động (nghe hội thoại theo ngữ cảnh + tốc độ `0.75x / 1x / 1.25x`).
   - Bước 2: Từ mới (chữ Hán lớn ≥ 48px, pinyin tô màu thanh điệu + số thanh, **âm Hán Việt** + nhãn "Đoán được", hình minh họa vector đồng bộ, móc nhớ bộ thủ/câu vần, kiểm tra nhanh).
   - Bước 3: Khung câu tô màu vai trò (`S / T / P / ADV / V / C / O` kèm kiểu gạch chân khác nhau cho người mù màu), **3 tầng hiểu xuôi** bật/tắt bằng `Alt+1/2/3`, tô sáng đồng bộ khi nghe theo cụm, tra từ nhanh khi chạm cụm (`≤ 300ms`), và bảng **thay từ vào ô**.
   - Bước 4: Thẻ trợ từ trong ngữ cảnh (so sánh cặp câu Không có / Có trợ từ, cảnh báo lỗi Việt, câu vần).
   - Bước 5: Luyện phản xạ (Nghe – chọn hình có đếm ngược thích ứng, Hiểu xuôi từng cụm, Xếp cụm vào khung màu rung báo gợi ý quy tắc).
   - Bước 6: Luyện nói qua micro (đọc theo & nói đuổi, thanh mức âm, vẽ **đường cao độ thanh điệu** trên Canvas, chấm điểm & lời khuyên tiếng Việt, mặc định không lưu bản ghi).
4. **Kho 15 Trợ từ chuẩn MVP:** `的, 得, 地, 了, 过, 着, 吗, 呢, 吧, 啊, 把, 被, 就, 才, 都`.
5. **Ôn tập SRS (SM-2) & Sổ lỗi của tôi.**
6. **Trang Tiến độ gọn gàng đúng 4 chỉ số + biểu đồ tốc độ phản xạ.**
7. **Tài khoản, Riêng tư (xuất/xóa dữ liệu), Soạn từ/Nhập CSV & Bảng Nguồn dữ liệu.**
