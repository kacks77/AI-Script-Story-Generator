import os
from dotenv import load_dotenv
import google.generativeai as genai

load_dotenv()

PROMPT_TEMPLATE = """
You are a professional short-film screenwriter.
Write a cinematic short film script with scene headings (INT./EXT.), concise action lines, and dialogues.
The title is: "{title}"
Length: {length}
Tone: cinematic, emotional, visual.
Keep it suitable for a {minutes}-minute short film. Avoid cliches and ensure it feels fresh and filmable.
"""

class GeminiGenerator:
    def __init__(self):
        key = os.getenv("GEMINI_API_KEY")
        if not key:
            raise RuntimeError("GEMINI_API_KEY not found. Add it to .env file.")
        genai.configure(api_key=key)
        self.model = genai.GenerativeModel("gemini-2.5-flash")  # or "gemini-1.5-pro" for better quality

    def generate(self, title="Untitled", length="short"):
        length_map = {
            "short": ("~600 words", 5),
            "medium": ("~1200 words", 10),
            "long": ("~1800 words", 20)
        }
        wordlen, minutes = length_map.get(length, ("~600 words", 5))
        prompt = PROMPT_TEMPLATE.format(title=title, length=wordlen, minutes=minutes)

        response = self.model.generate_content(prompt)
        text = response.text.strip()
        return f"Title: {title}\n\n{text}"