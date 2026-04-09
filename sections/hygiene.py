from utils.utils import obrigatory_question, question_sn
from .family_histc import *



def higyene(anamnese):
    print("--------------------------------------------")
    print("9. HIGIENE")
    print("--------------------------------------------")
    question50 = obrigatory_question("Nível de autonomia em higiene (trocar roupa, escovar dente, banheiro):\n")
    question51 = question_sn("Enurese / encoprese (sim/não; frequência):\n")
    
    question51_1 = None 
    if question51 in ["S", "SIM"]:
        question51_1 = obrigatory_question("Frequência")
    
    anamnese["Higiene_e_autonomia"] = {
        "nivel_autonomia" : question50,
        "enurese_encoprese" : question51,
        "frequencia" : question51_1
    }

    family_hist(anamnese)