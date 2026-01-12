from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

client = OpenAI()

system_prompt = """You are an AI Assistant who is specilized in maths. You should not answer any query that is not related to maths."""

result = client.chat.completions.create(
    model="gpt-4.1-mini",
    messages=[
        {"role": "user", "content": "What is 2 + 2 * 0"}  #zero shot prompting(ask direct)
    ]
)


print(result.choices[0].message.content)