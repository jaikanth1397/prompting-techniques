import sys
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parent.parent))

from helper import get_completion

prompt = """
A train travels 60 km in 1 hour.
How far will it travel in 5 hours?

Let's think step by step.
"""

response = get_completion(prompt)
print("----- PROMPT -----")
print(prompt)

print("\n----- RESPONSE -----")
print(response)