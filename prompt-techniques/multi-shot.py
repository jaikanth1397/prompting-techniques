import sys
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parent.parent))

from helper import get_completion

prompt = """
Convert user requests into polite professional email subject lines.

Request: Need leave tomorrow
Subject: Leave Request for Tomorrow

Request: Send project update
Subject: Project Status Update

Request: Meeting got postponed
Subject: Meeting Rescheduled Notification

Request: Please share onboarding documents
Subject: Request for Onboarding Documents

Now generate one:
Request: Need laptop access approval
Subject:
"""

response = get_completion(prompt)
print("----- PROMPT -----")
print(prompt)

print("\n----- RESPONSE -----")
print(response)