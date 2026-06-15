import streamlit as st
import yt_dlp
from pathlib import Path
import tempfile

# Page configuration
st.set_page_config(
    page_title="YouTube Video Downloader",
    page_icon="▶️",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# Initialize session state
if 'files' not in st.session_state:
    st.session_state.files = {}

# Custom CSS - Minimal and clean
st.markdown("""
    <style>
    .stApp { background-color: #0f1419; }
    .main { background-color: #0f1419; padding: 30px 20px; }
    
    [data-testid="stDecoration"] { display: none; }
    
    .stTextInput > label, .stSelectbox > label, .stButton label {
        display: none !important;
    }
    
    .stTextInput > div > div > input {
        background-color: #1a1f26 !important;
        color: #ffffff !important;
        border: 1px solid #2a3038 !important;
        border-radius: 6px !important;
        padding: 12px 12px !important;
        font-size: 0.95em !important;
    }
    
    .stTextInput > div > div > input::placeholder {
        color: #6a7380 !important;
    }
    
    .stSelectbox > div > div > select {
        background-color: #1a1f26 !important;
        color: #ffffff !important;
        border: 1px solid #2a3038 !important;
        border-radius: 6px !important;
        padding: 10px !important;
        font-size: 0.95em !important;
    }
    
    .stButton > button {
        background-color: #4a8fff !important;
        color: white !important;
        border: none !important;
        border-radius: 6px !important;
        padding: 10px 20px !important;
        font-weight: 600 !important;
        width: 100% !important;
        height: 45px !important;
        font-size: 0.95em !important;
    }
    
    .stButton > button:hover {
        background-color: #5a9fff !important;
    }
    
    [data-testid="stAlert"] {
        background-color: transparent !important;
        border: 1px solid #2a3038 !important;
        border-radius: 6px !important;
        padding: 10px 12px !important;
        margin: 10px 0 !important;
    }
    
    [data-testid="stAlert"] p {
        color: #ffffff !important;
        font-size: 0.9em !important;
        margin: 0 !important;
    }
    
    .stVerticalBlockBorderWrapper { border: none !important; }
    </style>
""", unsafe_allow_html=True)

# Title
st.markdown("## 📁 YouTube Video Downloader")

# Input Row
col1, col2 = st.columns([2.5, 1])

with col1:
    url = st.text_input("", placeholder="Paste YouTube URL here...", key="url_input", label_visibility="collapsed")

with col2:
    quality = st.selectbox("", ["Best", "720p", "480p", "MP3"], key="quality", label_visibility="collapsed")

# Download Button
if st.button("⬇️ Download", use_container_width=True):
    if not url.strip():
        st.error("❌ Please paste a YouTube URL")
    else:
        try:
            msg = st.empty()
            msg.info("🔍 Downloading...")
            
            # Quality mapping
            quality_map = {
                "Best": "bestvideo+bestaudio/best",
                "720p": "bestvideo[height<=720]+bestaudio/best",
                "480p": "bestvideo[height<=480]+bestaudio/best",
                "MP3": "bestaudio/best"
            }
            
            temp_dir = Path(tempfile.gettempdir()) / "yt_dl"
            temp_dir.mkdir(exist_ok=True)
            
            ydl_opts = {
                'format': quality_map[quality],
                'outtmpl': str(temp_dir / '%(title)s.%(ext)s'),
                'quiet': True,
                'no_warnings': True,
            }
            
            if quality == "MP3":
                ydl_opts['postprocessors'] = [{
                    'key': 'FFmpegExtractAudio',
                    'preferredcodec': 'mp3',
                    'preferredquality': '192',
                }]
            
            with yt_dlp.YoutubeDL(ydl_opts) as ydl:
                info = ydl.extract_info(url, download=True)
                title = info.get('title', 'video')
                ext = info.get('ext', 'mp4')
                
                filepath = temp_dir / f"{title}.{ext}"
                
                if filepath.exists():
                    with open(filepath, 'rb') as f:
                        data = f.read()
                    
                    st.session_state.files[title] = {
                        'data': data,
                        'size': len(data) / (1024 * 1024),
                        'name': f"{title}.{ext}"
                    }
                    
                    msg.success(f"✅ Downloaded: {title[:40]}")
                    st.rerun()
        
        except Exception as e:
            st.error(f"❌ Error: {str(e)[:80]}")

# Display Files
st.markdown("---")

if st.session_state.files:
    for idx, (title, file_info) in enumerate(st.session_state.files.items()):
        col1, col2, col3 = st.columns([2, 0.8, 0.5])
        
        with col1:
            st.markdown(f"📹 **{file_info['name'][:50]}**")
        
        with col2:
            st.markdown(f"💾 {file_info['size']:.1f}MB")
        
        with col3:
            st.download_button(
                "⬇️",
                data=file_info['data'],
                file_name=file_info['name'],
                key=f"dl_{idx}",
                use_container_width=True
            )
else:
    st.markdown("📭 *No downloads yet*")

st.markdown("---")
st.markdown("<div style='text-align: center; color: #a0a9b8; font-size: 0.85em;'>100% Free • No Login • No Ads</div>", unsafe_allow_html=True)
