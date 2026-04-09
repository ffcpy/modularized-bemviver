
from .neuro_d_histc import *

def birth(anamnese):
    print("3.1. HISTÓRICO GESTACIONAL E DE NASCIMENTO")
    while True:
        question8 = input("Gestação (Planejada, complicações, medicações, consumo de substâncias):\n")
        if question8: 
            break 
        else:
            print("Campo Obrigatório.")
    while True:
        question9 = input("Parto (termo, prematuro, cesárea, fórceps):\n")
        if question9:
            break
        else:
            print("Campo Obrigatório.")
    while True:
        try:
            question10 = float(input("Peso ao nascer (Kg):\n"))       
            if question10 > 0 and question10 < 15:
                break
            else:
                print("Digite um número válido")
        except:
             print("Campo Obrigatório.")
    while True:
        try:
            question11 = int(input("Houve internação hospitalar ao nascer\n(1) - Sim\n(2) - Não\n"))
            if question11 in [1, 2]:
                break 
            else:
                print("Digite um número válido")
        except:
            print("Campo Obrigatório.")
    while True:
            question12 = input("Tempo de aleitamento:\n")
            if question12: 
                break 
            else:
                print("Campo Obrigatório.")

    anamnese["Gestacao"] = {
        "Sobre_gestacao" : question8,
        "Tipo_parto" : question9,
        "Peso_nascimento" : question10,
        "Internacao_ao_nascer" : question11,
        "Tempo_aleitamento" : question12
    }
    neuro_dsnv_histc(anamnese )