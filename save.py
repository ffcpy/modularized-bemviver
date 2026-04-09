import json 
from pdf_create import *

def save_tksgod(anamnese): 
    nome = anamnese ["Identificacao"]["Nome"]
    nome_arquivo = nome.replace(" ", "_").lower()

    with open(f"{nome_arquivo}.json", "w", encoding = "utf-8") as arquivo:
        json.dump(anamnese, arquivo, indent = 4, ensure_ascii = False, default = str)

        print(f"Salvo como: {nome_arquivo}.json")

    pdf_creat(anamnese)
