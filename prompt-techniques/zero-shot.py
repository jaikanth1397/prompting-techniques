import sys
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parent.parent))

from helper import get_completion

prompt = """
Summarize the following in one simple sentence:

Prompt engineering helps us write clear instructions for AI models.
"""

response = get_completion(prompt)
print("----- PROMPT -----")
print(prompt)

print("\n----- RESPONSE -----")
print(response)