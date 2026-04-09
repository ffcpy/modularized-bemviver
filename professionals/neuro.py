from utils.utils import obrigatory_question, int_question, question_sn
from professionals.psico import *


def neuro(anamnese):
    print("--------------------------------------------")
    neurop_name = obrigatory_question("NEUROPEDIATRA\n(1) - Nome:\n")
    neurop_tel = int_question("(2) - Contato\n")
    neurop3 = question_sn("Há laudos/relatórios/avaliações neurológicas recentes?\n")
    neurop4 = obrigatory_question("Existe recomendação de exames, medicações ou intervenções específicas?")
    neurop5 = obrigatory_question("Quais sinais neurológicos/observações motoras foram apontadas?")
    
    anamnese["Atendimentos_atuais"]["Neuropediatra"] = {
        "Nome" : neurop_name,
        "Contato" : neurop_tel,
        "Laudos_rel_aval" : neurop3,
        "Recomend_especif" : neurop4,
        "Sinais_apontados" : neurop5
    }
    
    psico(anamnese)