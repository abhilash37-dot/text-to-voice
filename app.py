import streamlit as st
from gtts import gTTS
import io

st.title("Text to Voice Converter")

text = st.text_area("Enter your text")

if st.button("Convert to Voice"):
    if text:                                        
        tts = gTTS(text=text, lang='en')

        audio = io.BytesIO()
        tts.write_to_fp(audio)

        st.audio(audio.getvalue(), format="audio/mp3")
    else:
        st.warning("Please enter some text")