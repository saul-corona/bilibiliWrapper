# Bilibili Downloader

Specialized script for downloading Bilibili videos using the [yt-dlp](https://github.com/yt-dlp/yt-dlp) engine.

## 🎯 Features

- ✅ Download videos in the best available quality
- ✅ Automatic audio and video merging (DASH format)
- ✅ Support for multiple URLs (direct or from file)
- ✅ Browser cookie extraction to access 1080p+ quality
- ✅ Configured anti-hotlink HTTP headers
- ✅ Robust error handling (continues downloading if one fails)
- ✅ Summary of successful/failed downloads

## 📋 Requirements

- Python 3.7+
- yt-dlp
- FFmpeg (for audio/video merging)

## 🚀 Installation

1. Install dependencies:

```bash
pip install yt-dlp
```

2. Make sure you have FFmpeg installed:

**macOS:**
```bash
brew install ffmpeg
```

**Linux (Debian/Ubuntu):**
```bash
sudo apt install ffmpeg
```


## 📖 Use Cases

### 1. Download a single video

```bash
python bilibili_loader.py "https://www.bilibili.tv/en/video/4791555039821824"
```

### 2. Download with specific output directory

```bash
python bilibili_loader.py "https://www.bilibili.tv/en/video/4791555039821824" -o ./my_videos
```

### 3. Multiple videos from command line

```bash
python bilibili_loader.py \
  "https://www.bilibili.tv/en/video/4793706625110016" \
  "https://www.bilibili.tv/en/video/4792994724712960 \
  "https://www.bilibili.tv/en/video/4791555039821824"
```

### 4. Download from a URL file

Create a `urls.txt` file with the following format:

```bash
https://www.bilibili.tv/en/video/4793706625110016
https://www.bilibili.tv/en/video/4792994724712960
https://www.bilibili.tv/en/video/4791555039821824
```

Then run:

```bash
python bilibili_loader.py -f urls.txt
```

### 5. Combining direct URLs and file

```bash
python bilibili_loader.py \
  "https://www.bilibili.tv/en/video/4791555039821824" \
  "https://www.bilibili.tv/en/video/4792994724712960" \
  -f urls.txt \
  -o ./downloads
```

### 6. Download with browser authentication (1080p+)

To access higher video qualities (1080p and above), you need to be logged into Bilibili in your browser and use the `--browser` option:

**With Chrome:**
```bash
python bilibili_loader.py "https://www.bilibili.tv/en/video/4792994724712960" --browser chrome
```

**With Firefox:**
```bash
python bilibili_loader.py "https://www.bilibili.tv/en/video/4792994724712960" --browser firefox
```

**Supported browsers:**
- `chrome`
- `firefox`
- `edge`
- `safari`
- `brave`

### 7. Complete case: Multiple videos with authentication

```bash
python bilibili_loader.py \
  -f my_series.txt \
  --browser chrome \
  -o "./Anime Series/Season 1"
```

## 💡 Important Notes

1. **1080p+ Quality**: Bilibili requires authentication for videos in 1080p or higher. Use the `--browser` option if you're logged in your browser.

2. **File names**: Videos are saved with the format `Title [ID].mp4`

3. **Continuity**: If a download fails, the script continues with the next URLs instead of stopping.

4. **Final summary**: Upon completion, the script displays a summary with the number of successful and failed downloads.

## ❓ Troubleshooting

### Error: "The 'yt-dlp' library is not installed"
```bash
pip install yt-dlp
```

### Error: "ffmpeg not found"
Install FFmpeg according to your operating system (see Installation section).

### Error extracting browser cookies
- Make sure the browser is closed when running the script
- Verify that you're logged into Bilibili in that browser
- Try with another browser

### Downloaded video but missing audio/video
Make sure FFmpeg is properly installed and in your PATH.

## 📄 License

This script is a wrapper for yt-dlp. See the [yt-dlp](https://github.com/yt-dlp/yt-dlp) license for more information.

