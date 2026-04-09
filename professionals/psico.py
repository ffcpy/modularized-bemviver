from utils.utils import obrigatory_question, int_question
from professionals.fono import *

def psico(anamnese):
    print("--------------------------------------------")
    psico_name = obrigatory_question("PSICÓLOGO\n(1) - Nome:\n")
    psico_tel = int_question("(2) - Contato\n")
    psico3 = obrigatory_question("Quais objetivos do acompanhamento atual?\n")
    psico4 = obrigatory_question("Quais estratégias/intervenções estão sendo usadas em sessão e em casa?\n")
    psico5 = obrigatory_question("Qual a frequência das sessões e adesão do paciente/família?\n")
    
    anamnese["Psicologo"] = {
        "Nome" : psico_name,
        "Contato" : psico_tel,
        "Objetivos" : psico3,
        "Estrategias" : psico4,
        "Frequencia" : psico5,
    }
    
    fono(anamnese)