from utils.utils import obrigatory_question
from .sugestion_enc import *

def obs(anamnese):
    print("--------------------------------------------")
    print("12. OBSERVACOES DO PROFISSIONAL")
    print("--------------------------------------------")
    question67 = obrigatory_question("Atitude ao chegar/Impressões iniciais:\n")
    question68 = obrigatory_question("Interesse/atenção na atividade proposta:\n")
    question69 = obrigatory_question("Linguagem/expressividade durante a anamnese:\n")
    question70 = obrigatory_question("Comportamentos observados relevantes:\n")

    anamnese["Observacoes"] = {
        "imp_inicias" : question67,
        "int_proposta" : question68,
        "expr_dur_anamnese" : question69,
        "comportamentos" : question70
    }

    sug_enc(anamnese)