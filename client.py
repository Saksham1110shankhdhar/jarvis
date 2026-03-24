import os

from openai import OpenAI

def main():
    api_key = os.getenv("OPENAI_API_KEY")
    if not api_key:
        raise RuntimeError("OPENAI_API_KEY is not set.")

    client = OpenAI(api_key=api_key)
    completion = client.chat.completions.create(
        model="gpt-3.5-turbo",
        messages=[
            {
                "role": "system",
                "content": "You are a Virtual assistant named JARVIS, Skilled in general tasks like Alexa and Google cloud ",
            },
            {
                "role": "user",
                "content": "What is Coding",
            },
        ],
    )
    print(completion.choices[0].message)


if __name__ == "__main__":
    main()
