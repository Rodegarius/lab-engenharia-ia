import os
from dotenv import load_dotenv
from google import genai

load_dotenv(override=True)
chave = os.getenv("GEMINI_API_KEY", "")

client = genai.Client(api_key=chave)
#client = genai.Client() # lê GEMINI_API_KEY do ambiente

resposta = client.models.generate_content(
    model="gemini-3.5-flash-lite",
    contents="Explique em duas frases o que é um token em LLMs.",
)
client.close()
print (resposta.text)
