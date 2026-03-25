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

def generate_interest_rizz(user_personality, interest, mood):
    prompt = f"""
You are an expert in flirting and texting psychology.

User personality: {user_personality}
Crush's known interest/hobby: {interest}
Crush's current mood: {mood}

Generate a smooth, natural conversation starter or pickup line based on their interest and mood.
1. Best line
2. 2 alternative lines
3. Keep it natural, confident, not cringe
"""

    return call_llm(prompt)