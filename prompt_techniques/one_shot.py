import sys
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parent.parent))

from helper import get_completion, print_block


def run():
    prompt = """
Convert informal text into professional LinkedIn style.

Example:
Input: "I learned python basics and made some small AI stuff."
Output: "Recently explored Python fundamentals and built small AI-based practice projects to strengthen practical skills."

Now do this:

Input: "I learned prompt engineering and tested many prompts with Gemini."
"""

    response = get_completion(prompt)

    print_block("PROMPT", prompt, "cyan")
    print_block("RESPONSE", response, "green")


if __name__ == "__main__":
    run()