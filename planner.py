from openai import OpenAI
import os
import json




class Planner:
    def __init__(self,client:OpenAI):
        self.client=client

    def create_plan(self,goal:str):
        response=self.client.chat.completions.create(
            model = "openai/gpt-oss-120b:free",
            messages=[
                {
                    "role":"system",
                    "content":"You are an AI planner.Return ONLY valid JSON.Do not use markdown.Do not wrap the response in ```json.Do not explain anything.Schema:{ 'goal':'',  'steps':[{ tool: from ,descriptionm: str }]}  tools that are availbel is tools={ 'check_balance': check_balance,'swap_tokens': swap_tokens}"
                },
                {
                    "role":"user",
                    "content":goal
                }
            ]
        )
        data= json.loads(response.choices[0].message.content)
        return data