import requests
import json

def llm_worker(text_queue, llm_queue, system_prompt):
    while True:
       
        text = text_queue.get()

        
        combined_prompt = f"System: {system_prompt}\nUser: {text}"

        response = requests.post(
            "http://localhost:11434/api/generate",
            json={
                "model": "gemma:2b",
                "prompt": combined_prompt,
                "stream": True
            },
            stream=True
        )

        full = ""
        for line in response.iter_lines():
            if line:
                data = json.loads(line)
                token = data.get("response", "")
                full += token

                
                if "." in token:
                    llm_queue.put(full)
                    full = ""
