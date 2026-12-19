import os
from dotenv import load_dotenv
from google import genai
from google.genai import types
from datetime import date

load_dotenv(override=True)

chave = os.getenv("GEMINI_API_KEY", "")
client = genai.Client(api_key=chave)
rodadas = 0
instrucao = f"Hoje é {date.today():%d/%m/%Y}. Responda em texto simples, sem Markdown. Se a pergunta depender de fatos recentes, avise que suas informações podem estar desatualizadas."
modelo = "gemini-3.5-flash-lite"

chat = client.chats.create(
    model=modelo,
    config=types.GenerateContentConfig(system_instruction=instrucao),
)

while True:
    mensagem=input('Você: ')
    if mensagem.strip().lower() == "sair":
        print(len(chat.get_history()))
        break
    resposta = chat.send_message(mensagem)
    print("IA: ", resposta.text)
    rodadas += 1
    print('Total de Rodadas: ', rodadas)
