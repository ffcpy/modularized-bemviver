from datetime import datetime
from utils.utils import obrigatory_question, int_question
from save import *

def finish(anamnese):
    print("\n---------- FINALIZAÇÃO ----------\n")
    data = datetime.now().strftime("%d/%m/%Y")

    print(f"Data Automática: {data}")

    profissional = obrigatory_question("Profissional Responsável pela Anamnese:\n")
    crp = int_question("CRP / Registro:\n")

    anamnese["Finalizacao"] = {
        "data_preenchimento" : data,
        "profissional_resp" : profissional,
        "crp_registro" : crp
    }

    save_tksgod(anamnese)