from utils.utils import question_sn, obrigatory_question
from .activity import *

def behavior(anamnese):
    print("--------------------------------------------")
    print("6. INTERAÇÃO SOCIAL E COMPORTAMENTO")
    question23 = question_sn("A criança/adolescente procura interagir com pessoas próximas a ela? (s/n)\n")
    question24 = question_sn("A criança interage com outras crianças de alguma forma ou em algum outro momento?\n")
    question25 = question_sn("Interage e/ou desenvolve amizade/relacionamento com adultos?\n")
    question26 = question_sn("Demonstra interesse por brincadeiras e jogos?\n")
    question27 = question_sn("Brinca de faz de conta ou imitação?\n")
    question28 = obrigatory_question("Descrição do comportamento de brincar?\n(Quais os principais itens que brinca, e como brinca com esses mesmos itens?)\n")
    question29 = obrigatory_question("Como reage a mudanças de rotina? (resiste, aceita, necessita preparo)?\n")
    question30 = question_sn("Apresenta movimentos repetitivos / estereotipias?\n")
    question31 = obrigatory_question("Hiperfoco / interesses restritos e intensos (descrever):\n")
    question32 = obrigatory_question("Respostas a frustrações/limites (choro, birra, agressividade, retirada):\n")
    question33 = question_sn("Apresenta comportamentos heterolesivos ou autolesivos?\n")
    question34 = obrigatory_question("Mostra medos, ansiedade ou sensibilidade sensorial (som, textura, luz):\n")
    
    anamnese["Interacao_social_e_comportamento"] = {
        "Interacao" : question23,
        "Interacao_adultos" : question25,
        "Inte_brincadeiras" : question26,
        "Faz_d_conta/imitacao" : question27,
        "Comportamento_brincar" : question28,
        "Mudanca_rotina" : question29,
        "Movimento_rep" : question30,
        "Hiperfoco" : question31,
        "Resposta_frustracao" : question32,
        "Hetero/autolesivo" : question33,
        "Medo_ans_sens_sensorial" : question34
    }
    
    
    activity(anamnese)