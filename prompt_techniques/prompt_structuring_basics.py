import sys
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parent.parent))

from helper import get_completion, print_block


def run():
    prompt = """
Role:
You are a career mentor for software engineers transitioning into AI.

Task:
Suggest 5 beginner-friendly AI portfolio project ideas.

Context:
The learner has experience in Mainframes, PEGA, and basic Python.

Constraints:
- Projects must be beginner-friendly
- Should be GitHub-worthy
- Should be useful for LinkedIn posts
- Keep explanations simple

Output Format:
Return as a numbered list with:
1. Project Title
2. Why It Is Useful
3. Skills It Demonstrates
"""

    response = get_completion(prompt)

    print_block("STRUCTURED PROMPT", prompt, "cyan")
    print_block("RESPONSE", response, "green")


if __name__ == "__main__":
    run()