# Extrator e Governança de Documentos com IA

Pipeline em Python e manual de instruções ( 'SKILL.md' ) para higienização, estruturação e validação de documentos legislativos e regulatórios para consumo seguro por agentes de IA.

## Estrutura de Projeto
**'extrator_ia.py'**: Script em Python que realiza a limpeza inicial de textos brutos (remoção de espaços duplicados, quebra excessivas e caracteres inválidos ) e divide o conteúdo em blocos.
**'SKILL.md'**: Manual de regras e governança que instrui agentes IA a extrair metadados obrigatórios ('tipo', 'numero', 'ano') sem alucinações e a sinalizar documentos incompletos.
**'exemplos_saida.json'**: Amostra real da saída estruturada gerada após a aplicação das regras.

## Exemplos de Entrada e Saída

**Entrada ( Texto Bruto ):**
>' PROJETO DE LEI n° 1234/2025  -   Dispõe sobre normas de transparência...'

**Saída Esperada (JSON Validado):**
'''json
{
"tipo": "PL",
"numero": "1234",
"ano": "2025",
"status": "VALIDADO",
"conteudo_limpo": "PROJETO DE LEI n° 1234/2025  -  Dispõe sobre normas de transparência..."
}
'''

*Nota: Caso o número do documento esteja ausente ou o texto tenha menos de 30 caracteres, o status é marcado automaticamento como 'REQUER_REVISAO_IA'.*


