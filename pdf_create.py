import reportlab
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer
from reportlab.lib.styles import getSampleStyleSheet

def pdf_creat(anamnese):
    nome = anamnese["Identificacao"]["Nome"]
    nome_arquivo = nome.replace(" ", "_").lower() + ".pdf"

    doc = SimpleDocTemplate(nome_arquivo)
    styles = getSampleStyleSheet()

    elementos = []

    def add_titulo(texto):
        elementos.append(Paragraph(f"<b>{texto}</b>", styles["Heading2"]))
        elementos.append(Spacer(1, 10))

    def add_texto(texto):
        elementos.append(Paragraph(texto, styles["Normal"]))
        elementos.append(Spacer(1, 8))

        #_______ ID_________
    add_titulo("1. IDENTIFICAÇÃO")
    for k, v in anamnese["Identificacao"].items():
        add_texto(f"{k}: {v}")

        #------------ RESPONSAVEIS _______
    add_titulo("2. RESPONSÁVEIS")
    for k, v in anamnese["Responsaveis"].items():
        add_texto(f"{k}: {v}")

            #.  ESOLA -------------
    add_titulo("3. DADOS ESCOLARES")
    for k, v in anamnese["Dados_Escolares"].items():
            add_texto(f"{k}: {v}")

            #.  DIAGNOSTICO -------------

    add_titulo("4. DIAGNÓSTICO")
    for k, v in anamnese["Diagnostico"].items():
            if isinstance(v, dict):
                add_texto(f"{k}:")
                for subk, subv in v.items():
                    add_texto(f" - {subk}: {subv}")
            else:
                add_texto(f"{k}: {v}")


            #    COMUNICACAO ---------------

    add_titulo("5. COMUNICAÇÃO E LINGUAGEM")
    for k, v in anamnese["Comunicacao_e_Linguagem"].items():
            add_texto(f"{k}: {v}")


            #.   COMPORTAMENTO  --------------

    add_titulo("6. COMPORTAMENTO")
    for k, v in anamnese["Interacao_social_e_comportamento"].items():
            add_texto(f"{k}: {v}")


            #    FINALIZACAO -------------

    add_titulo("FINALIZACÃO")
    for k, v in anamnese["Finalizacao"].items():
            add_texto(f"{k}: {v}")
                      
    doc.build(elementos)
    print(f"PDF Gerado: {nome_arquivo}")