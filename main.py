from openai import OpenAI
from dotenv import load_dotenv;
import os
import time

from planner import Planner
from executor import Executor
load_dotenv()
client= OpenAI(
    base_url="https://openrouter.ai/api/v1",
    api_key=os.getenv("OPENROUTER_API_KEY")
)
p1=Planner(client)
plan=p1.create_plan("i want to swap usdc on daily base i have 10 dollar budget on base")
print(plan)

print("====Executing===")

time.sleep(2)
e1=Executor(plan)
e1.execute_method(plan)


# response=client.chat.completions.create(
#      model="nvidia/nemotron-3-ultra-550b-a55b:free",
#     messages=[

#         {
#             "role":"system",
#             "content":"You are a Solidity auditor"
#         },
#         {
#             "role": "user",
#             "content": "Answer only in JSON ,Explain securiton things to proper json format"
#         }
#     ]
# )

# print(response.choices[0].message.content)
