import sys
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parent.parent))

from helper import get_completion, print_block


def run():
    input_text = """
I worked on PEGA workflows, explored Mainframe systems, and recently built Python prompt engineering practice projects using Gemini API.
"""

    classification_prompt = f"""
Classify this profile into one category:
- Enterprise Application Professional
- AI Learner
- Full Stack Developer
- Data Analyst

Profile:
{input_text}
"""

    extraction_prompt = f"""
Extract the top skills from this profile:

Profile:
{input_text}
"""

    transformation_prompt = f"""
Rewrite this profile into a professional resume summary:

Profile:
{input_text}
"""

    generation_prompt = f"""
Based on this profile, generate 3 strong GitHub project ideas:

Profile:
{input_text}
"""

    print_block("INPUT TEXT", input_text, "cyan")
    print_block("CLASSIFICATION", get_completion(classification_prompt), "green")
    print_block("EXTRACTION", get_completion(extraction_prompt), "green")
    print_block("TRANSFORMATION", get_completion(transformation_prompt), "green")
    print_block("GENERATION", get_completion(generation_prompt), "green")


if __name__ == "__main__":
    run()