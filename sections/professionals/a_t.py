from utils.utils import obrigatory_question, int_question
from professionals.musico import *


def a_t(anamnese):
    print("--------------------------------------------")
    a_t_name = obrigatory_question("ACOMPANHANTE TERAPÊUTICO\n(1) - Nome:\n")
    a_t_tel = int_question("(2) - Contato\n")
   
    anamnese["Acompanhante_Terapeutica"] = {
        "Nome" : a_t_name,
        "Contato" : a_t_tel
        
    }
   
    musico(anamnese)