from utils.utils import obrigatory_question, int_question, question_sn
from professionals.t_o import *


def fono(anamnese):
    print("--------------------------------------------")
    fono_name = obrigatory_question("FONOAUDIÓLOGO\n(1) - Nome:\n")
    fono_tel = int_question("(2) - Contato\n")
    fono3 = obrigatory_question("Qual o nível atual da linguagem (compreensão, expressão, pragmática, fonologia)?\n")
    fono4 = question_sn("Há uso de recursos alternativos de comunicação (PECS, comunicador, gestos)")
   
    anamnese["Fonoaudiologo"] = {
        "Nome" : fono_name,
        "Contato" : fono_tel,
        "Nivel_linguagem" : fono3,
        "Recursos_alt" : fono4
        
    }
    
   
    t_o(anamnese)