from .diagnostic import *

def historical_school(anamnese):
    print("2. HISTÓRICO ESCOLAR")
    while True:
        question1 = input("Possui Acompanhante Terapêutica?:  ").strip().upper()
        if question1 in ["S", "SIM", "N", "NÃO"]:
            break
        else:
            print("Digite uma opção válida.")
        question1_1 = None
        question1_2 = None
        if question1 in["S", "SIM"]:
            while True:
                try:
                    question1_1 = int(input("(1) - Tutora ou (2) - Auxiliar para a criança?"))
                    if question1_1 in [1, 2]:
                        break
                    else:
                        print("Digite 1 ou 2 ")
                except:
                    print("Digite uma opção válida.")
                while True:
                    question1_2 = input("Quanto tempo permanece com a criança?:  ")
                    if question1_2:
                        break
                    else:
                        print("Digite uma opção válida.")
    while True:
        question2 = input("Dificuldades acadêmicas relatadas (leitura, escrita, matemática):  ")
        if question2:
            break
        else:
                print("Digite uma opção válida.")
    while True:
        question3 = input("Comportamento na sala de aula (comportamento com professor, colegas, participação):  ")
        if question3:
            break 
        else:
            break
    while True: 
        try:
            question4 = int(input("Relação com professores e coordenação:\n(1) - BOA\n(2) - MÉDIA\n(3) - RUIM\n"))
            if question4 in [1, 2, 3, 4]:
                break
        except:
            print("Digite uma opção válida.")
    while True:
        question5 = input("Adaptações/ACPs/Planos Pedagógicos existentes:\n")
        if question5:
            break
        else:
            print("Campo Obrigatório.")
    while True:
        try:
            question6 = int(input("Uso de recursos escolares (monitoria, sala de apoio, AVA, etc)\n(1) - Sim\n(2) - Não\n"))
            if question6 in [1, 2]:
                break
        except:
            print("Campo Obrigatório.")
    while True:
        question7 = input("Transporte escola-casa (quem acompanha/tempo de deslocamento):\n")
        if question7:
            question7_1 = input("Tempo de deslocamento:\n")
            if question7_1:
                break
            else:
                print("Campo Obrigatório.")

    anamnese["Historico_Escolar"] = {
        "Acompanhante_Terapeutico" : {
            "Tipo" : question1_1,
            "Tempo" : question1_2
        },
        "Dificuldades_Academicas" : question2,
        "Comportamento" : question3,
        "Relacao_Professores" : question4,
        "Adaptacoes_Acp_Planos" : question5,
        "Recursos_Escolares" : question6,
        "Transporte" : question7
    }
    diagnostic(anamnese)