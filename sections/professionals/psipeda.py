from utils.utils import obrigatory_question, int_question
from professionals.psimot import *


def psipeda(anamnese):
    print("--------------------------------------------")
    psipeda_name = obrigatory_question("PSICOPEDAGOGO\n(1) - Nome:\n")
    psipeda_tel = int_question("(2) - Contato\n")
   
    anamnese["Psicopedagogo"] = {
        "Nome" : psipeda_name,
        "Contato" : psipeda_tel
        
    }
    
   
    psimot(anamnese)