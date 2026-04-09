from utils.utils import question_sn
from .finish import *

def sug_enc(anamnese):
    print("--------------------------------------------")
    print("SUGESTAO DE ENCAMINHAMENTO INICIAL")
    print("--------------------------------------------")
    psicologia = question_sn("Encaminhar para Psicologia: (S/N)\n")

    psicoterapia = None
    aba = None
    if psicologia in ["S", "SIM"]:
        psicoterapia = question_sn("Psicoterapia? (S/N)\n")
        aba = question_sn("ABA (Análise do Comportamento)? (S/N)\n")
    fono = question_sn("Encaminhar para Fonoaudilogia?: (S/N)\n")
    t_o = question_sn("Encaminhar para Terapia Ocupacional: (S/N)\n")
    psipeda = question_sn("Encaminhar para Psicopedagogia: (S/N)\n")
    nutri = question_sn("Encaminhar para Nutricionista: (S/N)\n")
    music = question_sn("Encaminhar para Musicoterapia: (S/N)\n")
    psimot = question_sn("Encaminhar para Psicomotricidade: (S/N)\n")


    anamnese["Encaminhamento"] = {
        "psicologia" : {
            "encaminhar" : psicologia,
            "psicoterapia" : psicoterapia,
            "aba": aba
        },
        "fonoaudilogia" : fono,
        "terapia_ocupacional" : t_o,
        "psicopedagogia" : psipeda,
        "nutricionista" : nutri,
        "musicoterapia" : music,
        "psicomotricidade" : psimot
    }

    finish(anamnese)