import asyncio
import edge_tts
import os

async def generate_voiceover(text, output_file, voice="en-US-ChristopherNeural"):
    """Generates a voiceover for the given text using EdgeTTS."""
    try:
        communicate = edge_tts.Communicate(text, voice)
        # Ensure temp directory exists
        os.makedirs(os.path.dirname(output_file), exist_ok=True)
        await communicate.save(output_file)
        return output_file
    except Exception as e:
        print(f"Error generating audio: {e}")
        return None

def get_audio_duration(audio_file):
    """Returns the duration of the audio file in seconds."""
    # We can use moviepy or pydub here. Using moviepy as it's in requirements.
    from moviepy import AudioFileClip
    try:
        clip = AudioFileClip(audio_file)
        duration = clip.duration
        clip.close()
        return duration
    except Exception as e:
        print(f"Error getting audio duration: {e}")
        return 0

if __name__ == "__main__":
    # Test
    asyncio.run(generate_voiceover("Hello, this is a test of the AI video generator.", "test_audio.mp3"))
