from utils.utils import obrigatory_question, question_sn
from .behavior import *

def ling_and_comunic(anamnese):
    print("--------------------------------------------")
    print("5. COMUNICAÇÃO E LINGUAGEM")
    question17 = question_sn("Há atraso no desenvolvimento da linguagem? (sim / não)\n")
    question18 = obrigatory_question("Como a criança se comunica ou tenta se comunicar? (gestos, apontar, trocas de figura, dispositivos)?\n")
    question19 = question_sn("Uso de linguagem repetitiva (ecolalia)?\n")
    question20 = question_sn("Há tentativa de iniciar/manter conversas com adultos/crianças?\n")
    question21 = question_sn("O vocabulário é adequado à idade?\n")
    question22 = question_sn("A fala é compreensível para outras pessoas?\n")
    
    anamnese["Comunicacao_e_Linguagem"] = {
        "Atraso_linguagem" : question17,
        "Como_comunica" : question18,
        "Ecolalia" : question19,
        "Conv_interp" : question20,
        "Voc_adequeado_idade" : question21,
        "Fala_compreensivel" : question22
    }
    
    behavior(anamnese)
