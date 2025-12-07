import asyncio
import os
from dotenv import load_dotenv

# Load environment variables before importing other modules that might use them
load_dotenv()
import argparse
from src.processor import extract_text_from_pdf, clean_text, chunk_text
from src.generator import generate_script, generate_manim_code
from src.audio import generate_voiceover, get_audio_duration
from src.animator import render_scene
from src.utils import combine_video_audio, concatenate_clips

async def process_document(input_path, output_file="final_video.mp4"):
    print(f"Processing {input_path}...")
    
    # 1. Extract Text
    if input_path.endswith(".pdf"):
        text = extract_text_from_pdf(input_path)
    else:
        with open(input_path, "r") as f:
            text = f.read()
            
    if not text:
        print("No text found.")
        return

    text = clean_text(text)
    # For demo, just take the first chunk to save time/cost
    chunks = chunk_text(text)[:1] 
    
    final_clips = []
    
    for i, chunk in enumerate(chunks):
        print(f"Processing chunk {i+1}/{len(chunks)}...")
        
        # 2. Generate Script
        script_data = generate_script(chunk)
        scenes = script_data.get("scenes", [])
        
        for j, scene in enumerate(scenes):
            print(f"  Generating Scene {j+1}...")
            narration = scene["narration"]
            visual_idea = scene["visual_idea"]
            scene_id = f"chunk_{i}_scene_{j}"
            
            # 3. Generate Audio
            audio_path = os.path.join("temp", f"{scene_id}.mp3")
            await generate_voiceover(narration, audio_path)
            duration = get_audio_duration(audio_path)
            
            # 4. Generate Manim Code
            # Add a buffer to duration for smooth transitions
            code = generate_manim_code(visual_idea, narration, duration + 1, f"{i}_{j}")
            if not code:
                continue
                
            # 5. Render Video
            video_path = render_scene(code, f"Scene_{i}_{j}")
            if not video_path:
                continue
                
            # 6. Combine
            combined_path = os.path.join("temp", f"{scene_id}_combined.mp4")
            combine_video_audio(video_path, audio_path, combined_path)
            final_clips.append(combined_path)
            
    # 7. Concatenate all clips
    if final_clips:
        print("Assembling final video...")
        concatenate_clips(final_clips, output_file)
        print(f"Done! Video saved to {output_file}")
        
        # Auto-launch video
        if os.name == 'nt':
            os.startfile(output_file)
    else:
        print("Failed to generate any clips.")

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("input", nargs="?", default="sample.txt", help="Path to input file (PDF or Text)")
    args = parser.parse_args()
    
    if not os.path.exists(args.input):
        print(f"Error: Input file '{args.input}' not found.")
        print("Please provide a valid input file path or ensure 'sample.txt' exists.")
        exit(1)
    
    asyncio.run(process_document(args.input))
