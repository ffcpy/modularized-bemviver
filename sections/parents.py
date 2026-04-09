from .school import school_info


def parents_id(anamnese):
    print("1.1 IDENTIFICAÇÃO DOS RESPONSÁVEIS")
    while True:
        try:
            name_p = input("Nome da mãe:  ")
            break
        except:
            print("Resposta não registrada, digite uma opção válida.")
    while True:
        try:
            job_p = input("Profissão:  ")
            break
        except:
            print("Resposta não registrada, digite uma opção válida.")
    while True:
        try:
            tel_p = input("Telefone: ")
            break
        except:
            print("Resposta não registrada, digite uma opção válida.")

    anamnese["Responsaveis"] = {
        "Nome_da_mae" : name_p,
        "Profissao" : job_p,
        "Telefone" : tel_p
    }
    school_info(anamnese)