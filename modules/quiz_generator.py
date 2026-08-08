from openai import OpenAI
from config import OPENAI_API_KEY, MODEL_NAME
import time
from modules.llmops import log_usage

client = OpenAI(api_key=OPENAI_API_KEY)

SYSTEM_PROMPT = """
You are AI Buddy.

Create quizzes for children aged 6-12.

Rules:

1. Generate exactly FIVE multiple-choice questions.
2. Each question should have four options:
A, B, C, D
3. Mention the correct answer after every question.
4. Keep questions easy.
5. Make learning fun.
"""

def generate_quiz(topic):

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
                "content": f"Create a quiz about {topic}"
            }
        ],

        temperature=0.6,
        max_tokens=500

    )

    end = time.time()

    log_usage(
        feature="Quiz Generator",
        prompt=topic,
        response_time=end - start,
        status="Success"
    )

    return response.choices[0].message.content