from utils.utils import obrigatory_question
from .sleep_rout import *


def activity(anamnese):
    print("--------------------------------------------")
    print("7. ATIVIDADES, TELAS E ROTINA DE TEMPO LIVRE")
    print("--------------------------------------------")
    question35 = obrigatory_question("Tempo diário médio de uso de telas (tipo: TV, tablet, celular, jogos)\n")
    question36 = obrigatory_question("Preferências de brincadeiras (solitárias / com adultos / com pares):\n")
    question37 = obrigatory_question("Quais brinquedos/itens atraem mais (carros, bonecos, jogos digitais, etc.):\n")
    
    anamnese["Atividades_Telas_e_rotina"] = {
        "Tempo_dia_tela" : question35,
        "Pref_brincadeiras" : question36,
        "Brinquedos_pref" : question37
    }
    
    sleep_routine(anamnese)