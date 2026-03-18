import requests

url = "https://api.edenai.run/v3/llm/chat/completions"
headers = {
    "Authorization": "Bearer key",
    "Content-Type": "application/json"
}
payload = {
    "model": "openai/gpt-5-chat-latest",
    "messages": [
        {
            "role": "user",
            "content": "Hello, how are you?, and how many token do i have remaning"
        }
    ]
}

response = requests.post(url, headers=headers, json=payload)
data = response.json()
print(data["choices"][0]["message"]["content"])

