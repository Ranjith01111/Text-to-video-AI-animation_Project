import os
import json
from openai import OpenAI

# Initialize client (assumes OPENAI_API_KEY is set in env)
client = OpenAI(api_key=os.environ.get("OPENAI_API_KEY"))

SCRIPT_PROMPT = """
You are an expert educational content creator. 
Convert the following text into a clear, engaging, and concise educational script suitable for a video explanation.
Break the script into logical segments (scenes).
For each segment, provide:
1. 'narration': The spoken text.
2. 'visual_idea': A brief description of what should be shown (simple geometric shapes, text, or graphs).

Input Text:
{text}

Output JSON format:
{{
  "scenes": [
    {{
      "narration": "...",
      "visual_idea": "..."
    }}
  ]
}}
"""

MANIM_PROMPT = """
You are an expert Manim (Community Edition) developer.
Generate Python code using the Manim library to visualize the following concept.

Concept: {visual_idea}
Narration Context: {narration}
Duration: {duration} seconds

Requirements:
- The class name MUST be `Scene_{index}`.
- Inherit from `Scene`.
- Use simple, clear animations (Write, FadeIn, Transform, Create).
- Ensure text fits on screen (use scale or line breaks).
- DO NOT use external assets (images/sounds) unless generated.
- ONLY output the Python code, no markdown backticks.
- Import manim at the top: `from manim import *`

Code:
"""

def generate_script(text):
    """Generates a script and visual plan from text."""
    try:
        response = client.chat.completions.create(
            model="gpt-4o",
            messages=[
                {"role": "system", "content": "You are a helpful educational assistant."},
                {"role": "user", "content": SCRIPT_PROMPT.format(text=text)}
            ],
            response_format={"type": "json_object"}
        )
        return json.loads(response.choices[0].message.content)
    except Exception as e:
        print(f"Error generating script: {e}")
        print("Using OFFLINE fallback script.")
        
        # Smart Fallback for Binary Search
        if "binary search" in text.lower():
            return {
                "scenes": [
                    {
                        "narration": "Binary Search is an efficient algorithm for finding an item from a sorted list of items.",
                        "visual_idea": "Show sorted list [1, 3, 5, 7, 9]"
                    },
                    {
                        "narration": "It works by repeatedly dividing in half the portion of the list that could contain the item.",
                        "visual_idea": "Highlight middle element 5"
                    }
                ]
            }
            
        return {
            "scenes": [
                {
                    "narration": "Welcome to the offline demo. Since no API key was provided, this is a pre-generated response.",
                    "visual_idea": "Text: Offline Mode"
                },
                {
                    "narration": "We can still demonstrate the video generation pipeline using fallback data.",
                    "visual_idea": "Circle growing"
                }
            ]
        }

def generate_manim_code(visual_idea, narration, duration, index):
    """Generates Manim code for a specific scene."""
    try:
        if not os.environ.get("OPENAI_API_KEY") or "placeholder" in os.environ.get("OPENAI_API_KEY"):
             raise Exception("No valid API key found (Offline Mode trigger)")

        response = client.chat.completions.create(
            model="gpt-4o",
            messages=[
                {"role": "system", "content": "You are a coding assistant that writes Manim code."},
                {"role": "user", "content": MANIM_PROMPT.format(visual_idea=visual_idea, narration=narration, duration=duration, index=index)}
            ]
        )
        code = response.choices[0].message.content
        # Clean markdown if present
        code = code.replace("```python", "").replace("```", "").strip()
        return code
    except Exception as e:
        print(f"Error generating Manim code: {e}")
        print("Using OFFLINE fallback Manim code.")
        
        # robust fallback code
        class_name = f"Scene_{index}"
        
        # Smart Fallback for Binary Search Visuals
        if "sorted list" in visual_idea.lower():
            fallback_code = f"""
from manim import *

class {class_name}(Scene):
    def construct(self):
        # Visual Idea: {visual_idea}
        
        title = Text("Binary Search", font_size=40).to_edge(UP)
        squares = VGroup(*[Square(side_length=1) for _ in range(5)]).arrange(RIGHT, buff=0.1)
        numbers = VGroup(*[Text(str(n), font_size=36) for n in [1, 3, 5, 7, 9]])
        
        for i, square in enumerate(squares):
            numbers[i].move_to(square.get_center())
            
        array_group = VGroup(squares, numbers).move_to(ORIGIN)
        
        self.play(Write(title))
        self.play(Create(squares), Write(numbers))
        self.wait({max(1, duration - 2)})
"""
        elif "middle element" in visual_idea.lower():
            fallback_code = f"""
from manim import *

class {class_name}(Scene):
    def construct(self):
        # Visual Idea: {visual_idea}
        
        title = Text("Check Middle Element", font_size=40).to_edge(UP)
        squares = VGroup(*[Square(side_length=1) for _ in range(5)]).arrange(RIGHT, buff=0.1)
        numbers = VGroup(*[Text(str(n), font_size=36) for n in [1, 3, 5, 7, 9]])
        
        for i, square in enumerate(squares):
            numbers[i].move_to(square.get_center())
            
        array_group = VGroup(squares, numbers).move_to(ORIGIN)
        
        # Highlight middle (index 2, value 5)
        middle_square = squares[2]
        
        self.add(title, array_group)
        self.play(middle_square.animate.set_fill(YELLOW, opacity=0.5))
        self.play(Indicate(numbers[2], scale_factor=1.5))
        self.wait({max(1, duration - 2)})
"""
        else:
            # Generic Fallback
            fallback_code = f"""
from manim import *

class {class_name}(Scene):
    def construct(self):
        # Visual Idea: {visual_idea}
        
        title = Text("Offline Mode", font_size=48)
        subtitle = Text("{visual_idea}", font_size=24).next_to(title, DOWN)
        
        self.play(Write(title))
        self.play(FadeIn(subtitle))
        self.wait({max(1, duration - 2)})
"""
        return fallback_code.strip()
