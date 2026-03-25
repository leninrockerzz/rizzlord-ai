from .llm import call_llm

def detect_mood(message):
    prompt = f"""
analyze the mood of this message:

"{message}"

Return only one:
Interested / Neutral / Bored / Dry
"""
    return call_llm(prompt)