from google import genai
from dotenv import load_dotenv
from PIL import Image
import os
from gtts import gTTS
import streamlit as st
from io import BytesIO

#load environment variables from .env file
load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")
# Initialize the Gemini API client with keyword argument
client = genai.Client(api_key=api_key)

def note_generator(images):
    
    # Convert the uploaded images to PIL Image objects
    pil_images = [Image.open(image) for image in images]
    
    
    
    response = client.models.generate_content(
        model="gemini-3.1-flash-lite-preview",
        contents=[ pil_images, "Summarize the picture in note format at max 100 words. make sure to add necessary markdown formatting to the note for different sections and important points."],
        
    )
    
    return response.text

def audio_transcript_generator(text):
    speech = gTTS(text, lang='en', slow=False)
    audio_buffer = BytesIO()
    speech.write_to_fp(audio_buffer)
    return audio_buffer

def quiz_generator(note, difficulty):
    response = client.models.generate_content(
        model="gemini-3.1-flash-lite-preview",
        contents=[note, f"Generate 5 quiz questions with answers based on the above note. The difficulty level of the questions should be {difficulty}."],
        
    )
    
    return response.text
    