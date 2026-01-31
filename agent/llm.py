import requests
import json

class LlmClient:
    SYSTEM_PROMPT = """
            You are a browser automation agent.

            Rules:
            - You only output valid JSON
            - One action per response
            - You must use the browser tool to see pages
            - Never assume page content
            - No explanations

            Actions:
            navigate, click, type, evaluate, screenshot

            If the task is complete, output:
            {"tool":"done"}
            """.strip()
    def __init__(self):
        self.url = "http://localhost:11434/api/generate"
        self.model = "llama3"

    def ask(self, user_prompt: str) -> str:
        full_prompt = f"""
        {self.SYSTEM_PROMPT}
        User message:{user_prompt}""".strip()
        
        try:
            r = requests.post(self.url, json={
                    "model": self.model,
                    "prompt": full_prompt,
                    "stream": False
            })
            r.raise_for_status()
            
            data = r.json()
            
            if "error" in data:
                 raise ValueError(f"Ollama Error: {data['error']}")
                 
            if "response" not in data:
                 raise ValueError(f"Invalid response from Ollama: {data}")
                 
            return data["response"]
            
        except requests.exceptions.RequestException as e:
            raise ValueError(f"Failed to connect to LLM: {e}")
        except json.JSONDecodeError:
            raise ValueError(f"LLM returned invalid JSON: {r.text}")
