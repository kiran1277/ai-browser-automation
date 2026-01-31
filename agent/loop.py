import json
import re

from agent.llm import LlmClient
import requests

class AgentLoop:
    def __init__(self):
        self.llm = LlmClient()

    def run(self, task):
        prompt = task

        while True:
            response = self.llm.ask(prompt)
            command = self.extract_json(response)

            if command.get("tool") == "done":
                break

            result = requests.post(
                "http://localhost:8000/browser/command",
                json={
                    "action": command["action"],
                    "args": command.get("args", {})
                }
            ).json()

            prompt = f"Result: {json.dumps(result)}"

    def extract_json(self, text: str):
        if not text or not text.strip():
            raise ValueError("LLM returned empty response")

        match = re.search(r'\{.*\}', text, re.DOTALL)
        if not match:
            raise ValueError(f"No JSON found in LLM output:\n{text}")

        return json.loads(match.group())
