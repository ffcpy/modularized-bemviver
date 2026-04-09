from utils.utils import obrigatory_question, int_question
from professionals.nutri import *


def t_o(anamnese):
    print("--------------------------------------------")
    t_o_name = obrigatory_question("TERAPIA OCUPACIONAL\n(1) - Nome:\n")
    t_o_tel = int_question("(2) - Contato\n")
    t_o3 = obrigatory_question("Há queixas sensoriais (hipersensibilidade, hipossensibilidade) ou motoras?\n")
    t_o4 = obrigatory_question("Quais objetivos funcionais estão sendo trabalhados (coordenação, regulação, atividades de vida diária)?\n")
    t_o5 = obrigatory_question("Quais adaptações ambientais ou materiais foram sugeridos?\n")
   
    anamnese["Terapia_Ocupacional"] = {
        "Nome" : t_o_name,
        "Contato" : t_o_tel,
        "Queixas" : t_o3,
        "Objetivos" : t_o4,
        "Adaptacoes" : t_o5,
    }
    
   
    nutri(anamnese)