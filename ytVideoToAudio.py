import yt_dlp
import os

def download_video_to_audio(video_url, output_folder="downloads"):

    if not os.path.exists(output_folder):
        os.makedirs(output_folder)
    

    ffmpeg_location = None
        
    ydl_opts = {
        'format': 'bestaudio/best',
        'outtmpl': f'{output_folder}/%(title)s.%(ext)s',
        'postprocessors': [{
            'key': 'FFmpegExtractAudio',
            'preferredcodec': 'mp3',
            'preferredquality': '192',
        }],

        'keepvideo': False, 
        'noplaylist': True,
    }
    

    if ffmpeg_location:
        ydl_opts['ffmpeg_location'] = ffmpeg_location

    try:
        print(f"🔄 Đang xử lý: {video_url}")
        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            ydl.download([video_url])
        print("✅ Đã tải và trích xuất audio thành công!")
    except Exception as e:
        print(f"❌ Có lỗi xảy ra: {e}")


if __name__ == "__main__":
    while True: 
        url = input("Nhập link YouTube video: ")
        download_video_to_audio(url)
        print("Nhấn Enter để tiếp tục, hoặc nhập 'q' để thoát.")
        if input() == 'q':
            break   