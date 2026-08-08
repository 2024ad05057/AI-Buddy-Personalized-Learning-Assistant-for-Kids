from openai import OpenAI
import base64
import time
from modules.llmops import log_usage

from config import OPENAI_API_KEY, MODEL_NAME

client = OpenAI(api_key=OPENAI_API_KEY)


def encode_image(image_path):

    with open(image_path, "rb") as image_file:

        return base64.b64encode(
            image_file.read()
        ).decode("utf-8")


def analyze_object(image_path):

    base64_image = encode_image(image_path)

    # Start timer
    start = time.time()

    response = client.chat.completions.create(

        model=MODEL_NAME,

        messages=[

            {
                "role": "system",
                "content":
                """
You are AI Buddy.

Look at the uploaded image.

Explain it for children.

Your response should include:

Object

Category

Simple Description

Fun Fact

Spelling

Ask one educational question.
"""
            },

            {
                "role": "user",

                "content":[

                    {
                        "type":"text",
                        "text":"Explain this object for kids."
                    },

                    {
                        "type":"image_url",
                        "image_url":{
                            "url":f"data:image/jpeg;base64,{base64_image}"
                        }
                    }

                ]

            }

        ],

        max_tokens=400

    )

    # End timer
    end = time.time()

    log_usage(
        feature="Object Learning",
        prompt=image_path,
        response_time=end - start,
        status="Success"
    )

    return response.choices[0].message.content