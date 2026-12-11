import re
import json

# 1. FUNCAO PARA LIMPAR SUJEIRA DO TEXTO
def limpar_documento(texto_bruto):
    texto = re.sub(r"\s+", " ", texto_bruto)
    texto = re.sub(r"[^\w\s.,;:/()-°°§]", "", texto)
    return texto.strip()

    # 2. FUNCAO PARA PREENCHER A FICHA PARA O AGENTE DE IA
    def estruturar_para_ia(texto_limpo):
        busca = re.search(r"(PL|Lei)\s*n?[°°]?\s*(\d+)/(\d{4})", texto_limpo, re.IGNORECASE)

        ficha = {
            "tipo": busca.group(1).upper() if busca else "NAO IDENTIFICADO",
            "numero": busca.group(2) if busca else None,
            "ano": busca.group(3) if busca else None,
            "conteudo": texto_limpo,
            "status": "APROVADO"
        }
        # 3. FILTRO DE QUALIDADE: Se faltar numero ou texto for curto, pede revisao
        if not ficha["numero"] or len(texto_limpo) < 30:
            ficha["status"] = "REQUER_REVISAO_IA"

        return ficha

     # 4. TESTANDO O CODIGO COM UM DOCUMENTO BAGUNCADO
    documento_sujo = """
     PROJETO DE LEI
     PL n° 4521/2026   !!!

     Dispoe    sobre dados     abertos para    analise automatizada.
     """

    limpo = limpar_documento(documento_sujo)
    resultado = estruturar_para_ia(limpo)
    

    with open("documento_estruturado.json", "w", encoding="utf-8") as arquivo:
          json.dump(resultado, arquivo, ensure_ascii=False, indent=4)

    print(json.dumps(resultado, ensure_ascii=False, indent=4)) 

