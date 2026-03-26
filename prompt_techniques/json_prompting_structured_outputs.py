import sys
from pathlib import Path
import json

sys.path.append(str(Path(__file__).resolve().parent.parent))

from helper import get_completion, print_block


def run():
    prompt = """
Extract the following information and return ONLY valid JSON.

Text:
"I worked on Mainframes and PEGA applications, learned Java basics, and recently started building prompt engineering projects with Gemini."

Required JSON format:
{
  "skills": [],
  "experience_level": "",
  "focus_area": ""
}
"""

    response = get_completion(prompt)

    print_block("PROMPT", prompt, "cyan")
    print_block("RAW RESPONSE", response, "yellow")

    try:
        data = json.loads(response)
        pretty_json = json.dumps(data, indent=2)
        print_block("PARSED JSON", pretty_json, "green")
    except json.JSONDecodeError:
        print_block("JSON ERROR", "The model did not return valid JSON.", "red")


if __name__ == "__main__":
    run()