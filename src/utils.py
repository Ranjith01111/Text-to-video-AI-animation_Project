from moviepy import VideoFileClip, AudioFileClip, concatenate_videoclips

def combine_video_audio(video_path, audio_path, output_path):
    """Combines a video file with an audio file."""
    try:
        video = VideoFileClip(video_path)
        audio = AudioFileClip(audio_path)
        
        # Loop video if audio is longer, or cut if video is longer?
        # Ideally, Manim generated video should match duration.
        # If video is shorter, we freeze the last frame.
        if video.duration < audio.duration:
            # Freeze last frame
            video = video.with_duration(audio.duration)
        
        final_clip = video.with_audio(audio)
        final_clip.write_videofile(output_path, codec="libx264", audio_codec="aac")
        
        video.close()
        audio.close()
        return output_path
    except Exception as e:
        print(f"Error combining video and audio: {e}")
        return None

def concatenate_clips(clips, output_path):
    """Concatenates multiple video clips into one."""
    try:
        # clips is a list of paths
        video_clips = [VideoFileClip(c) for c in clips]
        final_video = concatenate_videoclips(video_clips)
        final_video.write_videofile(output_path, codec="libx264", audio_codec="aac")
        
        for c in video_clips:
            c.close()
        return output_path
    except Exception as e:
        print(f"Error concatenating clips: {e}")
        return None
