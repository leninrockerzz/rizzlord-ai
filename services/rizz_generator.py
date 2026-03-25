from .llm import call_llm

def generate_rizz(user_personality, crush_personality, message, mood):
    prompt = f"""
You are an expert in flirting and texting psychology.

User personality: {user_personality}
Crush personality: {crush_personality}
Crush mood: {mood}

Message received:
"{message}"

Generate:
1. Best reply
2. 2 alternative replies
3. Keep it natural, confident, not cringe
"""

    return call_llm(prompt)