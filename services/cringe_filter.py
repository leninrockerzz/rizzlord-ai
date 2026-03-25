from .llm import call_llm

def anti_cringe(text):
    prompt = f"""
    Cheack if this message is cringe or desperate 

    Message
    {text}

    If cringe → rewrite it better.
    If good → return as is.
    """
    return call_llm(prompt)