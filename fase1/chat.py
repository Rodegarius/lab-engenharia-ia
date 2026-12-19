import os
from dotenv import load_dotenv
from google import genai

load_dotenv(override=True)
chave = os.getenv("GEMINI_API_KEY", "")
client = genai.Client(api_key=chave)

historico = []

while True:
    mensagem=input('Você: ')
    if mensagem.strip().lower() == "sair":
        break
    else:
        historico.append({"role" : "user", "parts": [{"text": mensagem}]})
        resposta = client.models.generate_content(
        model="gemini-3.5-flash-lite",
        contents=historico,
        )
        historico.append({"role" : "model", "parts": [{"text": resposta.text}]})
        print("IA: ", resposta.text)
       
