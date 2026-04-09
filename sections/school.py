
from .school_hist import *

def school(anamnese):
    print("1.2 DADOS ESCOLARES")
    while True:
        try:
            school_name = input("Escola:  ").strip().upper()
            if school_name:
                break 
        except:
            print("Digite um nome válido.")
    while True:
        type_school = int(input("(1) - Particular\n (2) - Pública\n(3) - Bilingue?:\n"))
        try:
            type_school = int(input("(1) - Particular\n (2) - Pública\n(3) - Bilingue?:\n"))
    
        except:
            print("Digite uma opção válida.")
        if type_school in [1, 2, 3]:
                break 

    while True:
        period = int(input("Horário de aula:\n(1) - Manhã\n(2) - Tarde\n(3) - Integral  "))
        try:
            if period in [1, 2, 3]:
                break 
        except:
            print("Digite uma opção válida.")
    while True:
            try:
                teacher = input("Professor(a):  ").strip().upper()
                if teacher:
                    break 
                else:
                    print("Digite um nome válido.")
            except:
                print("Digite uma opção válida.")

    anamnese["Dados_Escolares"] = {
        "Nome_da_Escola" : school_name,
        "Tipo_de_escola" : type_school,
        "Periodo" : period,
        "Professor" : teacher
    }
    historical_school(anamnese)