import sys
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parent.parent))

from helper import get_completion, print_block


def run():
    prompt = """
Rewrite this into a professional resume bullet point:

"I worked on PEGA workflows and helped the team with application issues."
"""

    response = get_completion(prompt)

    print_block("PROMPT", prompt, "cyan")
    print_block("RESPONSE", response, "green")


if __name__ == "__main__":
    run()