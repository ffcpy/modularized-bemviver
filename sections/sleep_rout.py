
from utils.utils import obrigatory_question, float_question
from .food import *

def sleep_routine(anamnese):
    print("--------------------------------------------")
    print("8. ROTINA DO SONO")
    print("--------------------------------------------")
    question38 = obrigatory_question("Horário para dormir (Noite):\n")
    question39 = obrigatory_question("Horário de acordar:\n")
    question40 = float_question("Tempo médio de sono (Horas):\n")
    question41 = obrigatory_question("Dificuldades para iniciar/manter sono? (despertar noturno, pesadelos):\n")
    question42 = obrigatory_question("Há rotinas/rituais para dormir? (leitura, música, calmantes):\n")

    anamnese["Rotina_do_Sono"] = {
        "Horario_dormir" : question38,
        "Horario_acordar" : question39,
        "Media_sono" : question40,
        "Dificuldade_sono" : question41,
        "Rituais_dormir" : question42
    
    }

    food(anamnese)