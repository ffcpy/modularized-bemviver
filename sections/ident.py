from datetime import datetime 
from .parents import parents_id

def child_ident(anamnese):
    while True:
        try:
            name = input("Nome completo:  ").strip()
            if name:
                break 
            else:
                print("Digite um nome válido.")
        except:
            print("Resposta não registrada, digite uma opção válida.")
    while True:
        date_birth = input("Data de nascimento:  ")
        try:
            date_birth = datetime.strptime(date_birth, "%d/%m/%Y")
            break
        except:
            print("Resposta não registrada, digite uma opção válida.")
    while True:
        try:
            age = int(input(f"Qual a idade do(a) {name}?:   "))
            if age > 0:
                break
            else:
                print("Resposta não registrada, digite uma opção válida.")
        except ValueError:
            print("Resposta não registrada, digite uma opção válida.")


    while True:
        gender = input("(M) MASCULINO - (F) FEMININO:  ").upper()
        if gender in ["M", "F"]:
            break
        else:
            print("Resposta não registrada, digite uma opção válida.")
    while True:
        try:
            postal = input("Endereço da criança:  ")
            if postal: 
                break
            else:
                print("Resposta não registrada, digite uma opção válida.")
        except:
            print("Resposta não registrada, digite uma opção válida.")
    while True:
        nacionality = input("Naturalidade:  ")
        if nacionality:
            break
        else:
            print("Resposta não registrada, digite uma opção válida.")

    

    anamnese["Identificacao"] = {
        "Nome" : name,
        "Data_de_Nascimento" : date_birth,
        "Idade" : age,
        "Genero": gender,
        "Endereco" : postal,
        "Naturalidade" : nacionality
    }
    parents_id(anamnese)