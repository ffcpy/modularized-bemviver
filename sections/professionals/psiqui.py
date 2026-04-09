from utils.utils import obrigatory_question, int_question
from professionals.neuro import *
def psiqui(anamnese):
    print("4. ATENDIMENTOS ATUAIS / HISTÓRICOS")
    psiqui_name = obrigatory_question("PSIQUIATRA\n(1) - Nome:\n")
    psiqui_tel = int_question("(2) - Contato\n")
    psiqui3 = obrigatory_question("Qual o diagnóstico atual e há quanto tempo foi estabelecido?\n")
    psiqui4 = obrigatory_question("Como e com que frequência o(a) paciente é acompanhado (retornos, ajustes)")
    
    anamnese["Atendimentos_atuais"]["Psiquiatra"] = {
        "Nome" : psiqui_name,
        "Contato" : psiqui_tel,
        "Diagnostico_e_tempo" : psiqui3,
        "Frequencia" : psiqui4
        }
    
    neuro(anamnese)