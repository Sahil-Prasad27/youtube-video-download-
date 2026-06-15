# YouTube Video Downloader

A free, simple, and powerful YouTube video downloader web app built with Streamlit.

## Features ✨

- ✅ **Free** - Completely free, no hidden costs
- ✅ **No Login** - No account creation needed
- ✅ **No Ads** - Clean interface, zero advertisements
- ✅ **Multiple Quality Options** - Download in Best, 720p, 480p, 360p, or Audio-only (MP3)
- ✅ **Easy to Use** - Simple one-page interface
- ✅ **One Startup** - Just run one command and you're ready to go

## Installation & Setup

### Requirements
- Python 3.8 or higher
- FFmpeg (for audio conversion)

### Step 1: Install Python Dependencies

```bash
pip install -r requirements.txt
```

### Step 2: Install FFmpeg

**Windows:**
```bash
# Using chocolatey (if installed)
choco install ffmpeg

# Or download from: https://ffmpeg.org/download.html
```

**Mac:**
```bash
brew install ffmpeg
```

**Linux:**
```bash
sudo apt-get install ffmpeg
```

## How to Run

Simply execute this command in your terminal (from the project folder):

```bash
streamlit run app.py
```

The app will open automatically in your browser at `http://localhost:8501`

## Usage

1. Paste a YouTube video URL in the text box
2. Select your desired quality (Best, 720p, 480p, 360p, or Audio)
3. Choose file format (MP4, WebM, or MP3)
4. Click "Download Video"
5. Your video will be saved to the `downloads` folder
6. Download files directly from the app or access them from the folder

## Troubleshooting

**Error: "ffmpeg not found"**
- Make sure FFmpeg is installed and added to your system PATH

**Error: "yt-dlp module not found"**
- Run: `pip install -r requirements.txt`

**Slow Download**
- Choose lower quality if speed is an issue
- Check your internet connection

## File Structure

```
trading/
├── app.py              # Main Streamlit application
├── requirements.txt    # Python dependencies
├── README.md          # This file
└── downloads/         # Your downloaded videos (auto-created)
```

## License

Free to use and modify!

---

**Enjoy downloading videos!** 🎬
