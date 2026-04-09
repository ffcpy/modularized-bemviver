from .birth import *

def diagnostic(anamnese):
    print("3. QUADRO DIAGNÓSTICO E HISTÓRICO DO CLIENTE")
    while True:
        complaint = input("Queixa Principal (motivo da procura de atendimento e principais demandas de acordo com os pais):\n")
        if complaint:
            break
        else: 
            print("Campo Obrigatório.")
    while True:
        print("Histórico do quadro (diagnóstico) atual:")
        try:
            context = int(input("Qual idade descobriu?\n"))
            break
        except:
            print("Campo Obrigatório.")
    while True: 
        context1 = input("Qual profissional diagnosticou?\n")
        if context1:
            break
        else:
            print("Campo Obrigatório.")
    while True:
        context1_1 = input("Quais tratamentos já realizou?:\n")
        if  context1_1:
            break
        else:
            print("Campo Obrigatório.")
    while True:
            try:
                medication = int(input("Faz Uso de Medicação?:\n(1) - Sim\n(2) - Não\n"))
                if medication in [1, 2]:
                    break
                else:
                    print("Digite 1 ou 2")
            except:
                print("Digite um Número válido.")
    medication_name = None
    medication_dose = None
    medication_time = None 
    if  medication == 1:
        while True:
                medication_name = input("Nome:\n")
                if  medication_name:
                    break
                else:
                    print("Campo Obrigatório.")

        while True:           
            medication_time = input("Horário:\n")
            if medication_time:
                break
            else:
                print("Campo Obrigatório.")
        while True:
            medication_dose = input("Dosagem:\n")
            if medication_dose:
                break
            else:
                print("Campo Obrigatório.")
                
    while True:
        try:
            allergy = int(input("Alergias ou Dietas Especificas?:\n(1) - Sim\n(2) - Não\n"))
            if allergy in [1, 2]:
                break
        except:
            print("Campo Obrigatório.")
    allergy1 = None
    if allergy == 1:
        while True:
            allergy1 = input("Quais?:\n")
            if allergy1:
                break
            else:
                print("Campo Obrigatório.")
    while True:
        try:
            vacionation = int(input("Vacinação em dia?:\n(1) - Sim\n(2) - Não\n"))
            if vacionation in [1, 2]:
                break
            else:
                print("Campo Obrigatório.")
        except:
            print("Digite um Número válido.")
    while True:
        try:
            health = int(input("Possui condições médicas crônicas? (ASMA, DIABETES, REFLUXO, ETC.)\n(1) - Sim\n(2) - Não\n"))
            if health in [1, 2]:
                break
            else:
                print("Digite um Número válido.")
        except:
            print("Campo Obrigatório.")
    health1 = None
    if health == 1:
        while True:
            health1 = input("Quais?\n")
            if health1:
                break
            else:
                print("Campo Obrigatório.")

    anamnese["Diagnostico"] = {
        "Queixa" : complaint,
        "Idade_Diagnostico" : context,
        "Profissional_Diagnostico" : context1,
        "Tratamentos" : context1_1,
        "Uso_de_Medicacao" : medication,
        "Info_medicacao" : {
            "Nome_medicacao" : medication_name,
            "Horario_medicacao" : medication_time,
            "Dose_medicacao" : medication_dose
        },
        "Alergia" : allergy,
        "Quais_alergias" : allergy1,
        "Vacinacao_em_dia" : vacionation,
        "Condicoes_medicas" : health,
        "Quais_condicoes" : health1
            
    }
    birth(anamnese)   