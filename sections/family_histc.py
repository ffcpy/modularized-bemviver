from utils.utils import question_sn, obrigatory_question
from .day_rout import *


def family_hist(anamnese):
    print("--------------------------------------------")
    print("9. HISTORICO FAMILIAR")
    print("--------------------------------------------")
    question52 = question_sn("Há antecedentes familiares de atraso no desenvolvimento,\n transtornos psiquiátricos, TDAH, autismo, deficiência intelectual, ou outros?\n")
    question53 = obrigatory_question("Estrutura familiar (quem mora com a criança):\n")
    question54 = obrigatory_question("Relacao entre os pais/responsaveis:\n")
    question55 = obrigatory_question("Relação com avós e presença de rede de apoio (quem ajuda, frequência):\n")

    anamnese["Historico_Familiar"] = {
        "antecedentes_fam" : question52,
        "quem_mora" : question53,
        "rel_pais" : question54,
        "rel_rdapoio" : question55
    }

    day_rout(anamnese)