import sys
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parent.parent))

from helper import get_completion, print_block


def run():
    prompt = """
Classify the following message into one category:
- Job Opportunity
- Learning
- Networking
- General

Examples:
Message: "We are hiring Java developers for backend roles."
Category: Job Opportunity

Message: "I completed a course on prompt engineering this week."
Category: Learning

Message: "Would love to connect and learn from your experience."
Category: Networking

Now classify this:
Message: "I built a Gemini prompt engineering practice project and pushed it to GitHub."
"""

    response = get_completion(prompt)

    print_block("PROMPT", prompt, "cyan")
    print_block("RESPONSE", response, "green")


if __name__ == "__main__":
    run()