from utils.utils import obrigatory_question, int_question
from professionals.psipeda import *

def nutri(anamnese):
    print("--------------------------------------------")
    nutri_name = obrigatory_question("NUTRICIONISTA\n(1) - Nome:\n")
    nutri_tel = int_question("(2) - Contato\n")
    
    anamnese["Nutricionista"] = {
        "Nome" : nutri_name,
        "Contato" : nutri_tel

    }
    
    
    psipeda(anamnese)