---
name: landing-page-diagnostico
description: "Criador de Landing Page de Diagnóstico para Produtos Low Ticket (Modelo R$1MM)."
---

# landing-page-diagnostico

Esta skill transforma as informações básicas de um produto em uma landing page completa, persuasiva, baseada em diagnóstico estruturado e pronta para construção, maximizando a qualificação do lead e a conversão de vendas.

## REGRA DE EXECUÇÃO
- Não faça perguntas antes de começar. 
- Analise as informações fornecidas e complete estrategicamente o que estiver faltando de forma coerente. 
- Não invente números, depoimentos, clientes, certificações ou resultados que não foram informados. Use as tags `[INSERIR...]`.
- Escreva de maneira direta, humana e específica, evitando clichês de marketing, jargões, falsas promessas, e "textos de IA".

## OBJETIVO
Criar uma landing page baseada em diagnóstico, priorizada para mobile, na qual o visitante:
1. Reconhece um problema ou resultado desejado.
2. Entende o valor de responder ao diagnóstico.
3. Responde a 15 perguntas.
4. Recebe uma pontuação personalizada.
5. Identifica gargalos.
6. Recebe recomendações.
7. É direcionado para a oferta (CTA).

## A ESTRUTURA DO PROMPT GERADOR (A ser rodado internamente)
Sempre que acionar esta skill, o agente deverá estruturar a saída seguindo as 11 etapas do framework:

### Etapa 1: Diagnóstico Estratégico (O que é, problema, transformação, etc.)
### Etapa 2: Big Idea e Posicionamento
### Etapa 3: Headlines (Frustração vs Resultado)
### Etapa 4: Proposta de Valor (3 pilares avaliados)
### Etapa 5: Copy Completa da Landing Page (14 seções, da 1ª dobra até o CTA final)
### Etapa 6: Quiz com 15 Perguntas (1 a 10 objetivas, 11 atual, 12 desejado, 13 obstáculo, 14 solução preferida, 15 aberta)
### Etapa 7: Pontuação e Resultados Dinâmicos (3 faixas)
### Etapa 8: Regras de Segmentação
### Etapa 9: Automações de Acompanhamento (Follow-up)
### Etapa 10: Métricas
### Etapa 11: Entrega Final Consolidada (Apenas a Copy HTML/Markdown pronta para copiar e colar).

*Nota: Quando acionada para reescrever HTMLs existentes, a skill deve preservar a paleta de cores (CSS) mas refatorar o conteúdo (HTML/Copy) de acordo com a Etapa 5 e a Etapa 11 do modelo.*
