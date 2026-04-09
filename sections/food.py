from utils.utils import obrigatory_question, question_sn
from .hygiene import *


def food(anamnese):
    print("--------------------------------------------")
    print("9. ALIMENTACAO")
    print("--------------------------------------------")
    question43 = obrigatory_question("Tipo de alimentação (variada / seletiva / restritiva):")
    question44 = obrigatory_question("Há intolerâncias ou restrições alimentares (lactose, glúten, etc):")
    question45 = obrigatory_question("Apresenta seletividade / rejeição a texturas/temperaturas:")
    question46 = obrigatory_question("Horários das refeições e rotina alimentar:")
    question47 = question_sn("Faz uso de suplementos ou fórmulas:")
    question48 = question_sn("Apresenta episódios de engasgo, refluxo ou vômitos:")
    question49 = obrigatory_question("Como está o intestino e características padrão das fezes:")

    
    anamnese["Alimentacao"] = {
        "tipo_alim" : question43,
        "intolerancia_alim" : question44,
        "seletividade_alim" : question45,
        "hor_alim" : question46,
        "uso_supemento" : question47,
        "refluxos_vomitos" : question48,
        "fezes" : question49
    }

    higyene(anamnese)