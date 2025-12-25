# AudioConverterHandmade

Bộ công cụ đơn giản để tải nhạc từ YouTube và chuyển đổi định dạng ảnh, được viết bằng Python.

## Tính năng

1.  **YouTube Audio Downloader (`converter.py`)**:
    *   Tải video từ YouTube và tự động tách lấy âm thanh (audio).
    *   Lưu dưới định dạng MP3 chất lượng cao (192kbps).
    *   Tự động tải `ffmpeg` nếu cần (thông qua cấu hình).

2.  **Image Converter (`ImageConverter.py`)**:
    *   Chuyển đổi hình ảnh sang các định dạng JPG, PNG, WEBP.
    *   Tự động xử lý nền trong suốt (transparency) khi chuyển sang JPG (thay bằng nền trắng).
    *   Tối ưu hóa ảnh đầu ra.

## Yêu cầu hệ thống

*   Python 3.x đã được cài đặt.
*   **FFmpeg**: Cần thiết để xử lý audio. Bạn cần cài đặt FFmpeg và thêm vào biến môi trường (PATH) của hệ thống.
    *   *Hướng dẫn nhanh*: Tải [FFmpeg](https://ffmpeg.org/download.html), giải nén, và thêm đường dẫn thư mục `bin` của nó vào System PATH.

## Đóng gói thành file chạy (.exe)

Nếu bạn muốn tạo file `.exe` để chạy trên máy không cài Python, hãy xem hướng dẫn chi tiết tại: **[HUONG_DAN_BUILD.md](HUONG_DAN_BUILD.md)**


## Cài đặt thư viện

Mở terminal (CMD hoặc PowerShell) tại thư mục chứa code và chạy lệnh sau để cài đặt các thư viện cần thiết:

```bash
pip install yt-dlp Pillow
```

## Hướng dẫn sử dụng

### 1. Tải nhạc từ YouTube (`converter.py`)

Công cụ này giúp bạn tải file MP3 từ link video YouTube.

1.  Chạy script:
    ```bash
    python converter.py
    ```
2.  Nhập đường link video YouTube khi được hỏi.
    *   Ví dụ: `https://www.youtube.com/watch?v=kO8C-p2p68`
3.  Chờ quá trình tải và chuyển đổi hoàn tất. File nhạc sẽ được lưu trong thư mục `downloads`.
4.  Nhấn Enter để tiếp tục tải bài khác hoặc nhập `q` rồi Enter để thoát.

### 2. Chuyển đổi định dạng ảnh (`ImageConverter.py`)

Công cụ này giúp chuyển đổi ảnh sang JPG, PNG hoặc WEBP.

1.  Chạy script:
    ```bash
    python ImageConverter.py
    ```
2.  Nhập đường dẫn đến file ảnh cần chuyển đổi.
    *   Bạn có thể kéo thả file ảnh vào cửa sổ terminal để lấy đường dẫn nhanh.
    *   Ví dụ: `"C:\Users\Manh\Pictures\image.png"`
3.  Chọn định dạng đầu ra mong muốn bằng cách nhập số tương ứng:
    *   `0`: JPG
    *   `1`: PNG
    *   `2`: WEBP
4.  File ảnh mới sẽ được tạo trong cùng thư mục với ảnh gốc.

## Cấu trúc thư mục

*   `converter.py`: Script tải nhạc.
*   `ImageConverter.py`: Script chuyển đổi ảnh.
*   `downloads/`: Thư mục chứa nhạc tải về (tự động tạo).
