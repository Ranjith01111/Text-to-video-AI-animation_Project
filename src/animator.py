import os
import subprocess

def render_scene(code, scene_name, output_dir="output"):
    """Saves code to a file and renders it using Manim."""
    file_path = os.path.join("temp", f"{scene_name}.py")
    
    # Ensure temp dir exists
    os.makedirs("temp", exist_ok=True)
    
    with open(file_path, "w") as f:
        f.write(code)
    
    # Construct Manim command
    # -ql = Quality Low (faster for testing), -qm = Medium, -qh = High
    # --media_dir sets where output goes
    cmd = [
        "manim",
        "-ql",  # Low quality for speed during dev
        "--media_dir", os.path.abspath(output_dir),
        file_path,
        scene_name
    ]
    
    print(f"Rendering {scene_name} with command: {' '.join(cmd)}")
    try:
        subprocess.run(cmd, check=True, capture_output=True)
        # Find the output file (Manim structure is predictable but can vary)
        # Usually: output_dir/videos/{filename}/1080p60/{scene_name}.mp4
        # We'll search for it to be safe
        video_path = find_video_file(output_dir, scene_name)
        if video_path:
            print(f"Found video at: {video_path}")
        else:
            print(f"Could not find video for {scene_name} in {output_dir}")
        return video_path
    except subprocess.CalledProcessError as e:
        print(f"Manim rendering failed: {e.stderr.decode()}")
        return None

def find_video_file(root_dir, scene_name):
    """Recursively searches for the rendered video file."""
    print(f"Searching for {scene_name}.mp4 in {root_dir}...")
    for root, dirs, files in os.walk(root_dir):
        for file in files:
            if file == f"{scene_name}.mp4":
                full_path = os.path.join(root, file)
                print(f"Found: {full_path}")
                return full_path
    return None
