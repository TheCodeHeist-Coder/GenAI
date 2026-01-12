from dotenv import load_dotenv
from openai import OpenAI
import json

load_dotenv()

client = OpenAI()

system_prompt = """
 You are in AI Assistent who is expert in breaking down complex problems and then resolve the problem.

 For the given user input, analyse the input and break down the problem step by step.

 Atleast think 5-6 steps on how to solve the problem before solving it down.

 The steps are you get a user input, you analyse, you think, you again think for several times and then return an output with explaination and then finally validate the output as well before giving final result.
 
 Follow the steps in sequence that is "analyse", "think" ,  "output", "validate", and finally "result"

 Rules:
 1. Follow thw strict JSON output as per Output schema
 2. Always perform one step at a time and wait for next input
 3. Carefully analyse the user query

 Output Format:
 {{step: "string", content: "string"}}


 Example:
 Input: What is 2 + 2.
 Output: {{step: "analyse", content: "Alright! the user is interested in maths and query an mathematical expression}}
 Output: {{step: "think" , content: "To perform the addition you must go from left to right and add all the operands}}
 Output: {{step: "output",content: "4"}}
 Output: {{step: "validate", content: "seems like 4 is correct answer for 2 + 2"}}
 Output: {{step: "result", content: "2 + 2 = 4 and that is calculated by adding all numbers"}}

 """

result = client.chat.completions.create(
    model = "gpt-4.1-mini",
    response_format = {"type": "json_object"},
    messages = [
        {"role": "system", "content": system_prompt},
        {"role": "user", "content": "what is 3 + 4 * 5"},

         {"role": "assistant", "content": json.dumps({"step": "analyse", "content": "The user wants to evaluate a mathematical expression: 3 + 4 * 5. This involves basic arithmetic operations of addition and multiplication."})},
          {"role": "assistant", "content": json.dumps({"step": "think", "content": "To solve 3 + 4 * 5, I need to follow the order of operations (PEMDAS/BODMAS). Multiplication comes before addition, so I first calculate 4 * 5, then add 3."})},
          {"role": "assistant", "contant": json.dumps({"step": "output", "content": "4 * 5 = 20; then 3 + 20 = 23"})},


    ]

)

print(result.choices[0].message.content)

