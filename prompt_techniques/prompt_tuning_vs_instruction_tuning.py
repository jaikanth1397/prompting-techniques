import sys
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parent.parent))

from helper import get_completion, print_block


def run():
    prompt = """
Explain the difference between:
- prompt engineering
- prompt tuning
- instruction tuning

Keep the explanation beginner-friendly and practical for someone using AI APIs.
"""

    response = get_completion(prompt)

    print_block("PROMPT", prompt, "cyan")
    print_block("MODEL EXPLANATION", response, "green")

    my_note = """
MY NOTE:
Prompt engineering is what API users usually do by designing better prompts.
Prompt tuning and instruction tuning are model-training side concepts.
Prompt engineering is usage-level; tuning is training-level.
"""
    print_block("MY NOTE", my_note, "magenta")


if __name__ == "__main__":
    run()