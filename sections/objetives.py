from utils.utils import obrigatory_question
from .obs import *

def objetives(anamnese):
    print("--------------------------------------------")
    print("11. OBJETIVOS E EXPECTATIVAS ATUAIS")
    print("--------------------------------------------")
    question65 = obrigatory_question("Quais são as principais expectativas da família para o tratamento?\nCurto Prazo:\n")
    question65_1 = obrigatory_question("Médio Prazo:\n")
    question65_2 = obrigatory_question("Longo Prazo:\n")
    question66 = obrigatory_question("Objetivos que consideram mais importantes:")

    anamnese["Objetivos_e_Expectativas"] = {
        "expec_curto_prazo" : question65,
        "expec_medio_prazo" : question65_1,
        "expec_longo_prazo" : question65_2,
        "objetivos" : question66
    }
                                     
    obs(anamnese)
