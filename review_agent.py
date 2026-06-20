import os
from groq import Groq
from prompts import REVIEW_PROMPT

client = Groq(api_key=os.getenv("GROQ_API_KEY"))
MODEL = "qwen-2.5-coder-32b"

def review_code(diff):
    prompt = REVIEW_PROMPT.format(diff=diff)
    
    response = client.chat.completions.create(
        model=MODEL,
        messages=[
            {"role": "user", "content": prompt}
        ]
    )
    
    return response.choices[0].message.content