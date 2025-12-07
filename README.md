# AI Educational Video Generator

This project automates the creation of educational videos from text documents using AI.

## Prerequisites

1. **Python 3.8+**
2. **FFmpeg**: Required for audio/video processing.
   - Windows: `choco install ffmpeg`
   - Mac: `brew install ffmpeg`
   - Linux: `sudo apt install ffmpeg`
3. **LaTeX** (Optional but recommended for Manim text rendering):
   - TeX Live or MiKTeX.
4. **OpenAI API Key**: Set in environment variables.
   - `export OPENAI_API_KEY=sk-...`

## Installation

```bash
pip install -r requirements.txt
```

## Usage

```bash
python main.py path/to/document.pdf
```

## Deployment Strategies

### 1. Hugging Face Spaces (Gradio)
- **Pros**: Free tier, easy to set up, supports Docker.
- **Cons**: Limited GPU on free tier (Manim rendering might be slow).
- **Setup**:
    1. Create a new Space (SDK: Docker).
    2. Create a `Dockerfile` that installs Python, FFmpeg, and LaTeX.
    3. Copy source code.
    4. Expose a Gradio interface in `app.py`.

### 2. Render / Railway
- **Pros**: Good for background workers/queues.
- **Cons**: Free tiers have strict timeouts (Video rendering takes time).
- **Strategy**: Use a worker queue (Redis/Celery). The user uploads a file, gets a job ID, and the server processes it in the background.

### 3. YouTube Automation
- Use the YouTube Data API to automatically upload the generated `final_video.mp4` to a channel.
- **Note**: Requires OAuth2 setup and quota management.

## Challenges & Solutions

1. **LLM Code Errors**:
   - *Challenge*: LLM sometimes generates invalid Manim code.
   - *Solution*: Implement a retry loop. If `manim` fails, feed the error back to the LLM to fix the code.

2. **Rendering Time**:
   - *Challenge*: Generating video is slow.
   - *Solution*: Use a task queue (Celery) and notify users via email/webhook when done.

3. **Voice Synchronization**:
   - *Challenge*: Animation might be faster/slower than audio.
   - *Solution*: Calculate audio duration first, then pass it as a parameter to the Manim scene to adjust `run_time`.
