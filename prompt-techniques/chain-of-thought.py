import sys
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parent.parent))

from helper import get_completion

prompt = """
Solve the following step by step.

A shop sells a pen for 20 rupees.
Rahul buys 3 pens.
How much total money does he pay?
"""

response = get_completion(prompt)
print("----- PROMPT -----")
print(prompt)

print("\n----- RESPONSE -----")
print(response)