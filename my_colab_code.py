import os
import yt_dlp

# mp3 저장 폴더 (Flask static 안)
OUTPUT_DIR = os.path.join("static", "mp3")
os.makedirs(OUTPUT_DIR, exist_ok=True)

def youtube_to_mp3(urls):
    ydl_opts = {
        "format": "bestaudio/best",
        "outtmpl": f"{OUTPUT_DIR}/%(title)s.%(ext)s",
        "restrictfilenames": True,
        "noplaylist": True,
        "postprocessors": [
            {"key": "FFmpegExtractAudio", "preferredcodec": "mp3", "preferredquality": "192"}
        ],
    }

    with yt_dlp.YoutubeDL(ydl_opts) as ydl:
        ydl.download(urls)

    # 변환된 mp3 파일 리스트 반환
    return [f for f in os.listdir(OUTPUT_DIR) if f.endswith(".mp3")]
