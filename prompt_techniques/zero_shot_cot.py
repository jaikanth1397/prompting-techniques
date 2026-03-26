import sys
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parent.parent))

from helper import get_completion, print_block


def run():
    prompt = """
Compare these two learning paths for a working software engineer:

1. Learn Java deeply
2. Learn Prompt Engineering deeply

Think step by step and compare them based on:
- career growth
- time investment
- portfolio value
- practical job relevance

Then give a final recommendation.
"""

    response = get_completion(prompt)

    print_block("PROMPT", prompt, "cyan")
    print_block("RESPONSE", response, "green")


if __name__ == "__main__":
    run()