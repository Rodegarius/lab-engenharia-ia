import os
from dotenv import load_dotenv
from google import genai
from google.genai import types
from datetime import date

load_dotenv(override=True)
chave = os.getenv("GEMINI_API_KEY", "")
client = genai.Client(api_key=chave)

historico = []
rodadas = 0
instrucao = f"Hoje é {date.today():%d/%m/%Y}. Responda em texto simples, sem Markdown. Se a pergunta depender de fatos recentes, avise que suas informações podem estar desatualizadas."

while True:
    mensagem=input('Você: ')
    if mensagem.strip().lower() == "sair":
        break
    else:
        historico.append({"role" : "user", "parts": [{"text": mensagem}]})
        resposta = client.models.generate_content(
            model="gemini-3.5-flash-lite",
            contents=historico,
            config=types.GenerateContentConfig(
                system_instruction=instrucao,
                ),
        )
        
        historico.append({"role" : "model", "parts": [{"text": resposta.text}]})
        print("IA: ", resposta.text)
        rodadas += 1
        print('Total de Rodadas: ', rodadas)
        print(type(rodadas))
