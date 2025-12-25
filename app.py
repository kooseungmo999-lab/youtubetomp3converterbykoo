from flask import Flask, request, render_template, send_file
import os
import yt_dlp

app = Flask(__name__)
OUTPUT_DIR = "mp3"
os.makedirs(OUTPUT_DIR, exist_ok=True)

def youtube_to_mp3(urls):
    ydl_opts = {
        "format": "bestaudio/best",
        "outtmpl": f"{OUTPUT_DIR}/%(title)s.%(ext)s",
        "restrictfilenames": True,
        "noplaylist": True,
        "postprocessors": [
            {
                "key": "FFmpegExtractAudio",
                "preferredcodec": "mp3",
                "preferredquality": "192",
            }
        ],
    }

    with yt_dlp.YoutubeDL(ydl_opts) as ydl:
        ydl.download(urls)

@app.route("/", methods=["GET", "POST"])
def index():
    if request.method == "POST":
        url = request.form.get("url")
        if url:
            youtube_to_mp3([url])
            # mp3 파일 경로 가져오기
            mp3_files = [
                os.path.join(OUTPUT_DIR, f) for f in os.listdir(OUTPUT_DIR) if f.endswith(".mp3")
            ]
            if mp3_files:
                return send_file(mp3_files[-1], as_attachment=True)
    return render_template("index.html")

if __name__ == "__main__":
    app.run(debug=True)
