

#type
def question_sn(texto):
    while True:
        resp = input(texto).strip().upper()
        if resp in ["S", "SIM"]:
            return True
        elif resp in ["N", "NAO", "NÃO"]:
            return False
        print("Digite S ou N.")

def int_question(texto):
    while True:
        try:
            valor = int(input(texto))
            return valor
        except ValueError:
            print("Digite um número inteiro válido.")
def float_question(texto):
    while True:
        try:
            valor = float(input(texto))
            return valor
        except ValueError:
            print("Digite um número válido.")
def obrigatory_question(texto):   
     while True:
        resp = input(texto)
        if resp:
            return resp
        print("Campo obrigatório.")  
