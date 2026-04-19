import utils.clients
import utils.http_session
import utils.transport
import utils.session
import streamlit as st
from api_calling import note_generator
from api_calling import audio_transcript_generator
from api_calling import quiz_generator
from PIL import Image

st.title("Note Summary and Quiz Generator")
st.markdown("Upload upto 3 images to generate note summary and quiz questions.")
st.divider()

with st.sidebar:
    st.header("Controls")
    images = st.file_uploader(
        "Upload the photos of your notes",
        type=["jpg", "jpeg", "png"],
        accept_multiple_files=True,
    )
    
    if images:
        if len(images) > 3:
            st.warning("Please upload a maximum of 3 images.")
        else:
            col = st.columns(len(images))
            for i, image in enumerate(images):
                with col[i]:
                    st.image(image)
                    
    #dificulty
    selected_option = st.selectbox(
        "Enter the difficulty level of the quiz questions",
        ("Easy", "Medium", "Hard"),
        index=None,
    )
    
    if selected_option:
        st.markdown(f"You have selected **{selected_option}** difficulty level for the quiz questions.")
    else:
        st.warning("Please select a difficulty level for the quiz questions.")
    
    pressed = st.button("Generate Summary and Quiz", type="primary")
    
if pressed:
    if not images:
        st.warning("Please upload at least one image to generate summary and quiz.")
    elif len(images) > 3:
        st.warning("Please upload a maximum of 3 images.")
    elif not selected_option:
        st.warning("Please select a difficulty level for the quiz questions.")
    else:
        st.success("Generating summary and quiz questions...")
        #Note
        
        with st.container(border=True):
            st.subheader("Your note")
            with st.spinner("Generating note summary..."):
                note = note_generator(images)
                st.markdown(note)
        
        #Audio Transcript
        
        with st.container(border=True):
            st.subheader("Audio Transcript")
            
            with st.spinner("Generating audio transcript..."):
                
                note = note.replace("*", "")
                note = note.replace("-", "")
                note = note.replace("•", "")
                note = note.replace("`", "")
                note = note.replace("#", "")
                
                
                audio = audio_transcript_generator(note)
                st.audio(audio.getvalue(), format="audio/mp3")
        
        #Quiz Questions
        with st.container(border=True):
            st.subheader("Quiz Questions")
            
            with st.spinner("Generating quiz questions..."):
                quiz = quiz_generator(note, selected_option)
                st.markdown(quiz)