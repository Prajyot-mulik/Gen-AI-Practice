from langchain_groq import ChatGroq 

from dotenv import load_dotenv
import os

load_dotenv()

api_key = os.getenv("GROK_API_KEY")

model = ChatGroq(model="llama-3.1-8b-instant", groq_api_key=api_key, temperature=0, max_tokens=10)

response = model.invoke("Explain me what is name in one line?")

print(response.content) 
#j