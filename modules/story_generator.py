from openai import OpenAI
from config import OPENAI_API_KEY, MODEL_NAME
import time
from modules.llmops import log_usage

client = OpenAI(api_key=OPENAI_API_KEY)

SYSTEM_PROMPT = """
You are AI Buddy, a creative storyteller for children aged 6-12.

Rules:
1. Write simple English.
2. Keep stories between 150-200 words.
3. Make the story fun and educational.
4. Always include a positive moral.
5. Never include violence or scary content.
"""

def generate_story(topic):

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
                "content": f"Write a children's story about {topic}."
            }
        ],
        temperature=0.9,
        max_tokens=350
    )

    end = time.time()

    log_usage(
        feature="Story Generator",
        prompt=topic,
        response_time=end - start,
        status="Success"
    )

    return response.choices[0].message.content