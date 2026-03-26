import os
from dotenv import load_dotenv
from google import genai
from rich.console import Console
from rich.panel import Panel

load_dotenv()

console = Console()

client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"));

def get_completion(prompt, model="gemini-2.5-flash"):
    response = client.models.generate_content(
        model=model,contents=prompt
    )
    return response.text

def print_block(title, content, style="cyan"):
    """
    Pretty print a titled content block.
    """
    console.print(Panel.fit(content, title=title, border_style=style))