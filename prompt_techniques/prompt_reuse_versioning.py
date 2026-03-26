import sys
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parent.parent))

from helper import get_completion, print_block


def run():
    prompt_v1 = """
Write a LinkedIn post about learning prompt engineering.
"""

    prompt_v2 = """
Role:
You are a professional LinkedIn content writer.

Task:
Write a LinkedIn post about learning prompt engineering.

Context:
The learner built a Python project using Gemini API and explored:
- zero-shot prompting
- few-shot prompting
- JSON prompting
- chain-of-thought prompting

Constraints:
- Keep it professional but personal
- Add a strong hook
- End with a question
- Keep it under 180 words
"""

    response_v1 = get_completion(prompt_v1)
    response_v2 = get_completion(prompt_v2)

    print_block("PROMPT V1", prompt_v1, "yellow")
    print_block("RESPONSE V1", response_v1, "green")
    print_block("PROMPT V2", prompt_v2, "yellow")
    print_block("RESPONSE V2", response_v2, "green")


if __name__ == "__main__":
    run()