import sys
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parent.parent))

from helper import get_completion

prompt = """
Classify the sentiment of each sentence as Positive, Negative, or Neutral.

Sentence: I love this phone.
Sentiment: Positive

Sentence: This service is terrible.
Sentiment: Negative

Sentence: The meeting is at 3 PM.
Sentiment: Neutral

Now classify:
Sentence: The movie was fantastic and inspiring.
Sentiment:
"""

response = get_completion(prompt)
print("----- PROMPT -----")
print(prompt)

print("\n----- RESPONSE -----")
print(response)