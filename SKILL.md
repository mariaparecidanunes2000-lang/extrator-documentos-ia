---
name: extrator-documentos-ia
description: Higieniza textos brutos de documentos legislativos e regulatórios e estrutura campos essenciais em JSON para consumo seguro por agentes de IA.
---

# Skill: Higienização e Estruturação de Documentos Regulatórios

## Objetivo
Limpar textos brutos de documentos legislativos e estruturar os campos essenciais em JSON para consumo por agentes de IA, trabalhando em conjunto com o script 'extrator_ia.py.

## Regras de Validação
1. **Limpeza:** Remover espaços duplicados, quebras de linha excessivas e caracteres inválidos.
2. **Extração:** Identificar e preencher 'tipo' (PL/Lei), 'numero' e 'ano'.
3. **Fidelidade aos Dados:** Extrair apenas informações explícitas no texto. Nunca inventar ou deduzir números ou anos ausentes.
4. **Controle de Qualidade:** Caso falte o número do documento ou o texto tenha  menos de 30 caracteres, marcar o status com 'REQUER_REVISAO_IA'.

## Fluxo de Trabalho do Agente
**Passo 1:** Ler a saída bruta gerada pelo 'extrator_ia.py'.
**Passo 2:** Aplicar as regras de limpeza e extração dos campos obrigatórios.
**Passo 3:** Validar o controle de qualidade e entregar o JSON final auditável.