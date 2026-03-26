import sys
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parent.parent))

from helper import get_completion, print_block


def run():
    prompt = """
Classify each issue into one category:
- Login Issue
- API Issue
- UI Bug
- Data Issue
- Performance Issue

Examples:
Issue: "User cannot sign in after entering correct password."
Category: Login Issue

Issue: "Frontend receives 500 error while calling customer endpoint."
Category: API Issue

Issue: "Submit button is overlapping text on mobile screen."
Category: UI Bug

Issue: "Displayed account balance does not match backend value."
Category: Data Issue

Issue: "Dashboard takes 20 seconds to load after login."
Category: Performance Issue

Now classify this:
Issue: "Case details page keeps spinning when loading records from server."
"""

    response = get_completion(prompt)

    print_block("PROMPT", prompt, "cyan")
    print_block("RESPONSE", response, "green")


if __name__ == "__main__":
    run()