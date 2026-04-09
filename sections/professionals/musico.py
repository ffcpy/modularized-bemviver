from utils.utils import obrigatory_question, int_question
from sections.ling_comunic import *

def musico(anamnese):
    print("--------------------------------------------")
    musico_name = obrigatory_question("MUSICOTERAPIA\n(1) - Nome:\n")
    musico_tel = int_question("(2) - Contato\n")
    
    anamnese["Musicoterapia"] = {
        "Nome" : musico_name,
        "Contato" : musico_tel
        
    }
    
    ling_and_comunic(anamnese)