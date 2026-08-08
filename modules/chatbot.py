from openai import OpenAI
from config import OPENAI_API_KEY, MODEL_NAME
import time
from modules.llmops import log_usage

client = OpenAI(api_key=OPENAI_API_KEY)

SYSTEM_PROMPT = """
You are AI Buddy, a friendly educational assistant for children.

Rules:

1. Answer in simple English.
2. Explain concepts suitable for children aged 6-12.
3. Keep responses under 150 words.
4. Be friendly and encouraging.
5. End with one fun fact whenever possible.
"""

def ask_ai(question):

    start = time.time()

    response = client.chat.completions.create(

        model=MODEL_NAME,

        messages=[
            {
                "role": "system",
                "content": SYSTEM_PROMPT
            },
            {
                "role": "user",
                "content": question
            }
        ],

        temperature=0.7,
        max_tokens=200

    )

    end = time.time()

    log_usage(
        feature="Kids Chatbot",
        prompt=question,
        response_time=end - start,
        status="Success"
    )

    return response.choices[0].message.content