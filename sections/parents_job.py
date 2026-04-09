

from utils.utils import obrigatory_question
from .objetives import *

def parents_job(anamnese):
    print("--------------------------------------------")
    print("11. ATIVIDADES EXTRACURRICULARES / TRABALHO DOS PAIS")
    print("--------------------------------------------")
    question62 = obrigatory_question("Atividades que a criança realiza fora da escola (esporte, música, reforço):\n")
    question63 = obrigatory_question("Condições de trabalho dos pais (horários, disponibilidade para acompanhamento):\n")
    question64 = obrigatory_question("Possibilidade/tempo de qualidade com a criança:\n")

    anamnese["Atividades_e_Trabalho_dos_Pais"] = {
        "atividades_crianca" : question62,
        "cond_trab_pais" : question63,
        "temp_qual_crianca" : question64
    }

    objetives(anamnese)
