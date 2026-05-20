import os
from dotenv import load_dotenv
from groq import Groq

load_dotenv()

client = Groq(
    api_key=os.getenv("GROQ_API_KEY")
)


def ask_ai(question):

    chat_completion = client.chat.completions.create(

        messages=[
            {
                "role": "system",
                "content": """
                You are Maya, a smart and friendly AI assistant.
                Reply briefly and naturally.
                Keep answers short.
                """
            },

            {
                "role": "user",
                "content": question
            }
        ],

        model="llama-3.1-8b-instant"
    )

    return chat_completion.choices[0].message.content