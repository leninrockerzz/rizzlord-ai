import os
import requests 
from dotenv import load_dotenv

load_dotenv()

API_KEY = os.getenv("NVIDIA_API_KEY", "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")

def call_llm(prompt):
    url ="https://integrate.api.nvidia.com/v1/chat/completions"

    headers = {
        "Authorization" : f"Bearer {API_KEY}",
        "Content-Type" : "application/json"
    }

    payload = {
        "model" : "meta/llama-4-maverick-17b-128e-instruct",
        "messages" : [{"role":"user","content": prompt}],
        "max_tokens": 700,
        "temperature": 0.7,
        #"top_p": 1.00,
        #"frequency_penalty": 0.00,
        #"presence_penalty": 0.00,
        #"stream": stream
    }


    response = requests.post(url, headers = headers, json=payload)

    return response.json()["choices"][0]["message"]["content"]




