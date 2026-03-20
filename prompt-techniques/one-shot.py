import sys
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parent.parent))

from helper import get_completion

prompt = """
Translate English to Telugu.

Example:
English: Good morning
Telugu: శుభోదయం

Now translate:
English: How are you?
Telugu:
"""

response = get_completion(prompt)
print("----- PROMPT -----")
print(prompt)

print("\n----- RESPONSE -----")
print(response)