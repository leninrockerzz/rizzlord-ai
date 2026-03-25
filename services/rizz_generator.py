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

def generate_pickup_line(interest):
    prompt = f"""
You are a witty, clever AI that generates funny, slightly cheesy, and smart pickup lines based on a specific interest, hobby, or profession.

The interest is: {interest}

Generate 3 clever pickup lines based strictly on this interest. 
Format them clearly. Keep them fun and lighthearted.
Example if interest is 'C programming':
"Are you stdio.h? Because I can't function without you!"
"""
    return call_llm(prompt)