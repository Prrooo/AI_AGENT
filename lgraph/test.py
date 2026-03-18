# import requests
#
# url = "https://api.edenai.run/v3/llm/chat/completions"
# headers = {
#     "Authorization": "Bearer eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJ1c2VyX2lkIjoiOGRkZWExNzgtNDJmYi00ODM3LTg3YmEtYzIyZWViZDdjZWQwIiwidHlwZSI6ImFwaV90b2tlbiJ9.XHECPxU9_HCddkDqNpkW5P9qy9qfy4pd8d64xuERhZY",
#     "Content-Type": "application/json"
# }
# payload = {
#     "model": "openai/gpt-3.5-turbo",
#     "messages": [
#         {
#             "role": "user",
#             "content": "Hello, how are you?"
#         }
#     ]
# }
#
# response = requests.post(url, headers=headers, json=payload)
# data = response.json()
# print(data)

# ----------------------------------------------------------------------------------

# from langchain_groq import ChatGroq
# from dotenv import load_dotenv
# import os
#
# load_dotenv()
#
# print("API KEY LOADED:", bool(os.getenv("GROQ_API_KEY")))
#
# llm = ChatGroq(
#     model="llama-3.1-8b-instant",
#     temperature=0.7,
#     timeout=30
# )
#
# response = llm.invoke("Who are you and what can you do?")
# print(response.content)

import time

for i in range(101):
    print(f"\rProgress: {i}%", end="", flush=True)
    time.sleep(0.05)

print()

for _ in range(5):
    print("\rHello     ", end="", flush=True)
    time.sleep(0.5)
    print("\r          ", end="", flush=True)
    time.sleep(0.5)



