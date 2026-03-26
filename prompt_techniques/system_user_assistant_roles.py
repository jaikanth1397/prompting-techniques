import sys
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parent.parent))

from helper import get_completion, print_block


def run():
    prompt = """
SYSTEM:
You are a senior AI mentor helping a beginner software engineer build practical AI projects.

USER:
Suggest 5 beginner-friendly prompt engineering mini project ideas that look good on GitHub.

ASSISTANT:
"""

    response = get_completion(prompt)

    print_block("PROMPT WITH ROLES", prompt, "cyan")
    print_block("RESPONSE", response, "green")


if __name__ == "__main__":
    run()