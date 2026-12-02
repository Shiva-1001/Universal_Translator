# src/speech.py
from gtts import gTTS
import os
import pygame

def speak_text(text, language):
    # Initialize Pygame and the mixer
    pygame.mixer.init()
    
    # File path for the audio
    audio_file = 'assets/translated_speech.mp3'

    # Create the speech
    tts = gTTS(text=text, lang=language)
    
    # Save the speech to a file
    tts.save(audio_file)

    # Load the audio file
    try:
        pygame.mixer.music.load(audio_file)
    except pygame.error as e:
        print(f"Error loading audio file: {e}")
        return

    # Play the audio
    pygame.mixer.music.play()

    # Wait for the audio to finish playing
    while pygame.mixer.music.get_busy():
        pygame.time.Clock().tick(10)

    # Cleanup: stop and unload the mixer
    pygame.mixer.music.stop()
    pygame.mixer.quit()

