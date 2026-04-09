from utils.utils import obrigatory_question, int_question
from professionals.a_t import *

def psimot(anamnese):
    print("--------------------------------------------")
    psimo_name = obrigatory_question("PSICOMOTRICISTA\n(1) - Nome:\n")
    psimo_tel = int_question("(2) - Contato\n")
   
    anamnese["Psicomotricista"] = {
        "Nome" : psimo_name,
        "Contato" : psimo_tel
        
    }
   
    a_t(anamnese)