
from professionals.psiqui import *

def neuro_dsnv_histc(anamnese):
    print("3.2. HISTÓRICO DE DESENVOLVIMENTO NEUROPSICOMOTOR")
    print("INDIQUE A IDADE APROXIMADA AO:")
    while True:
        question13 = input("1 - Sentar")
        if question13:
            break
        else:
            print("Campo Obrigatório.")
    while True: 
            question13_1 = input("2 - Engatinhar\n")
            if question13_1:
                break
            else:
                print("Campo Obrigatório.")
    while True:
        question13_2 = input("3 - Andar\n")
        if question13_2:
            break
        else:
            print("Campo Obrigatório.")
    while True:
        question13_3 = input("4 - Primeiras Palavras\n")
        if question13_3:
            break
        else:
            print("Campo Obrigatório.")
    while True:
        question13_4 = input("5 - Controle de Fralda\n")
        if question13_4:
            break
        else:
            print("Campo Obrigatório.")
    while True:
        question14 = input("Apresenta dificuldades motoras ou de coordenação?\n")
        if question14:
            break
        else:
            print("Campo Obrigatório.")
    while True:
            question15 = input("Já há atrasos identificados?\n").strip().upper()
            if question15 in ["S", "SIM", "N", "NÃO", 'NAO']:
                break
            else:
                print("Campo Obrigatório.")
    while True:
            question16_1 = None
            question16 = input("História de convulsões, trauma craniano, internações?\n").strip().upper()
            if question16 in ["N", "NÃO"]:
                break
            elif question16 in ["S", "SIM"]:
                while True:
                    question16_1 = input("Quais?:\n")
                    if question16_1:
                        break
                    else:
                        print("Campo Obrigatório.")
                break
            else:
                print("Digite Sim ou Nào.")

    anamnese["Desenvolvimento"] = {
        "Idade_ao:" : {
            "Engatinhar" : question13_1,
            "Andar" : question13_2,
            "Primeras_palavras" : question13_3,
            "COntrole_de_fralda" : question13_4,
        },
        "Dificuldade_motora" : question14, 
        "Atrasos_identificados" : question15,
        "Conv_traumas_intern" : question16,
        "Quais" : question16_1
    }
    psiqui(anamnese)