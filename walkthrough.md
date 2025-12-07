# Walkthrough - AI Video Generator

I have built a complete pipeline to transform text into animated videos.

## System Components

1.  **Text Processor (`src/processor.py`)**:
    -   Extracts text from PDFs using `pypdf`.
    -   Chunks text for processing.

2.  **Content Generator (`src/generator.py`)**:
    -   Uses GPT-4o (via OpenAI API) to write a script.
    -   Generates Python code for `manim` animations based on the script.

3.  **Audio Engine (`src/audio.py`)**:
    -   Uses `edge-tts` to generate high-quality neural voiceovers.
    -   Calculates exact duration to sync animations.

4.  **Animation Engine (`src/animator.py`)**:
    -   Executes the generated Python code using `manim`.
    -   Renders `.mp4` clips for each scene.

5.  **Orchestrator (`main.py`)**:
    -   Ties everything together.
    -   Combines audio and video.
    -   Stitches clips into a final movie.

## Offline Mode
The system now includes a robust **Offline Mode**. If no valid OpenAI API key is found, it automatically:
- Generates a fallback script.
- Generates fallback Manim code.
- Runs the full pipeline (Audio -> Animation -> Video Assembly).

This allows you to verify the system works without incurring API costs.

## How to Run
1.  **Install Dependencies**: `pip install -r requirements.txt`
2.  **Run**: `python main.py` (Defaults to `sample.txt` and Offline Mode if no key)

## Example Output
The system generates a `final_video.mp4` which contains:
-   Voiceover reading the script.
-   Synchronized Manim animations (text, shapes, graphs) visualizing the concepts.
