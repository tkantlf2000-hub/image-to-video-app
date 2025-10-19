import streamlit as st
from moviepy.editor import ImageClip, concatenate_videoclips, AudioFileClip, vfx
from PIL import Image
import tempfile
import os

st.title("📸 이미지 → 동영상 변환기")

st.markdown("""
- 이미지를 여러 장 업로드하면 자동으로 슬라이드쇼 영상 생성  
- 선택적으로 배경음악 추가 가능
""")

# 이미지 업로드
uploaded_images = st.file_uploader(
    "이미지 업로드 (jpg, png, jpeg)", 
    type=["jpg","jpeg","png"], 
    accept_multiple_files=True
)

# 배경음악 업로드
uploaded_audio = st.file_uploader("배경음악 업로드 (선택, mp3)", type=["mp3"])

# 이미지 표시 시간
image_duration = st.number_input("이미지 한 장당 지속 시간 (초)", min_value=1, max_value=10, value=2)

if uploaded_images:
    clips = []
    for img in uploaded_images:
        image = Image.open(img)
        with tempfile.NamedTemporaryFile(delete=False, suffix=".png") as tmp:
            image.save(tmp.name)
            clip = ImageClip(tmp.name).set_duration(image_duration)
            clip = clip.fx(vfx.fadein, 0.5).fx(vfx.fadeout, 0.5)
            clips.append(clip)

    video = concatenate_videoclips(clips, method="compose")

    if uploaded_audio:
        with tempfile.NamedTemporaryFile(delete=False, suffix=".mp3") as tmp_audio:
            tmp_audio.write(uploaded_audio.read())
            audio = AudioFileClip(tmp_audio.name).subclip(0, video.duration)
            video = video.set_audio(audio)

    # 임시 동영상 파일 생성
    temp_video = tempfile.NamedTemporaryFile(delete=False, suffix=".mp4")
    video.write_videofile(temp_video.name, fps=24)

    st.video(temp_video.name)
    st.download_button("동영상 다운로드", temp_video.name)
