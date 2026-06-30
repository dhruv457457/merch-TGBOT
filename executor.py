import os
import json

class Executor:
    def __init__(self,json:json):
        self.json=json
    
    def execute_method(self,data):
      for step in data['steps']:
        tool_name = step['tool']
        print(f"Executing tool: {tool_name}")
     
      
