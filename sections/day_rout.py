from utils.utils import obrigatory_question, question_sn
from .parents_job import *


def day_rout(anamnese):
    print("--------------------------------------------")
    print("10. ROTINA DIARIA")
    print("--------------------------------------------")
    question56 = obrigatory_question("Descreve um dia típico da criança:\nManhã:\n")
    question56_1 = obrigatory_question("Tarde:\n")
    question56_2 = obrigatory_question("Noite:\n")
    question57 = obrigatory_question("Com quem a criança passa a maior parte do tempo?\n(ex.: na escola, com familiares, sozinho, em dispostivos:\n")
    question58 = obrigatory_question("Quais atividades ela mais gosta de fazer:\n")
    question59 = question_sn("Há regras e combinados em casa:")
    question60 = question_sn("A família participa dos atendimentos e acompanhamentos:\n")
    question61 = obrigatory_question("Descrição de comportamentos típicos da criança em ambientes:\n")


    anamnese["Rotina_Diaria"] = {
        "dia_tipico" : {
            "manha" : question56,
            "tarde" : question56_1,
            "noite" : question56_2
        },
        "maior_parte_tempo" : question57,
        "atividades" : question58,
        "regras_casa" : question59,
        "familia_atendimentos" : question60,
        "comportamentos_ambiente" : question61
    }

    parents_job(anamnese)