# Hướng Dẫn Đóng Gói Ứng Dụng (.exe)

Dưới đây là các bước chi tiết để tự tạo file `.exe` cho bộ công cụ, giúp bạn chia sẻ cho người khác dùng mà không cần cài Python.

## Bước 1: Cài đặt thư viện đóng gói
Mở Terminal (hoặc CMD/PowerShell) tại thư mục dự án và chạy lệnh sau để cài `pyinstaller`:

```bash
pip install pyinstaller
```

## Bước 2: Tạo file chạy cho `converter.py` (Tải nhạc YouTube)
Sau khi cài xong, chạy lệnh sau để đóng gói tool tải nhạc:

```bash
pyinstaller --onefile --name "YouTubeAudio" converter.py
```

*   `--onefile`: Gom tất cả vào 1 file duy nhất.
*   `--name "YouTubeAudio"`: Đặt tên file kết quả là `YouTubeAudio.exe`.

## Bước 3: Tạo file chạy cho `ImageConverter.py` (Đổi đuôi ảnh)
Chạy tiếp lệnh sau:

```bash
pyinstaller --onefile --name "ImageConverter" ImageConverter.py
```

## Bước 4: Lấy thành quả
1.  Sau khi chạy xong các lệnh trên, bạn sẽ thấy một thư mục mới tên là `dist` xuất hiện.
2.  Mở thư mục `dist`, bên trong sẽ có 2 file:
    *   `YouTubeAudio.exe`
    *   `ImageConverter.exe`
3.  Bạn có thể copy 2 file này ra ngoài Desktop hoặc gửi cho bạn bè để sử dụng ngay.

## ⚠️ Lưu ý quan trọng & Cấu trúc thư mục
Để `YouTubeAudio.exe` hoạt động được, bạn cần để file `ffmpeg.exe` **nằm cùng cấp** (cùng thư mục) với nó.

**Cấu trúc thư mục chuẩn sau khi build xong:**

```text
Thư_mục_Của_Bạn/
├── YouTubeAudio.exe       <-- Tool tải nhạc (chạy file này)
├── ImageConverter.exe     <-- Tool đổi ảnh (chạy file này)
├── ffmpeg.exe             <-- COPY file này vào đây (để cạnh YouTubeAudio.exe)
└── downloads/             <-- Nhạc tải về sẽ tự động chui vào đây
```

Nếu thiếu `ffmpeg.exe`, khi chạy bạn sẽ gặp lỗi hoặc chương trình tắt ngay lập tức.

