---
name: ads-creative
description: "Auditoria, diagnóstico e análise de criativos de anúncios (Meta Ads, Google, TikTok, etc.): Hook Rate, Hold Rate, CTR no link, detecção de fadiga de criativos, diversidade de formatos (1:1, 4:5, 9:16), conformidade com safe zones e alinhamento com a mensagem da oferta. Triggers: ads-creative, auditoria de criativos, analisar criativos, hook rate, hold rate, fadiga de criativos, creative fatigue, diversidade de formatos."
---

# Creative Performance & Fatigue Audit — Antigravity Engine

Skill responsável pela auditoria cirúrgica de criativos em vídeo e imagem, identificação precoce de fadiga de anúncios, diagnóstico de ganchos (Hook Rate), retenção (Hold Rate) e conformidade com especificações técnicas oficiais da Meta e demais plataformas.

---

## 1. Métricas de Diagnóstico de Criativos em Vídeo

| Métrica | Fórmula de Cálculo | Benchmark / Diagnóstico | Ação Recomendada |
|---|---|---|---|
| **Hook Rate** (Taxa de Gancho) | $\frac{\text{Visualizações de 3s}}{\text{Impressões}} \times 100$ | **> 50% a 60%:** Excelente<br>**35% a 50%:** Médio<br>**< 35%:** Crítico | Se < 35%, o início falhou em capturar a atenção. Manter o corpo do vídeo e regravar/re-editar apenas os **primeiros 3 segundos** com novo gancho visual e verbal. |
| **Hold Rate** (Taxa de Retenção) | $\frac{\text{ThruPlays (ou 15s)}}{\text{Visualizações de 3s}} \times 100$ | **> 25% a 35%:** Narrativa envolvente<br>**< 15%:** Queda brusca | Se o Hook Rate for alto mas o Hold Rate for baixo, a promessa inicial gerou curiosidade mas o desenvolvimento é lento, prolixo ou confuso. Cortar pausas, acelerar o ritmo e reforçar o dinamismo. |
| **CTR no Link (Anúncio)** | $\frac{\text{Cliques no Link}}{\text{Impressões}} \times 100$ | **> 1.5% a 2.5%+:** Forte desejo de compra<br>**< 1.0%:** Oferta/CTA fraca | Se o vídeo tem boa retenção mas CTR baixo, a CTA no final do anúncio não deixou claro o benefício do clique ou a oferta não despertou urgência. |

---

## 2. Diagnóstico de Fadiga de Anúncio (Creative Fatigue)

A fadiga do criativo ocorre quando o público saturou daquele anúncio. Ela se manifesta através da confluência de 3 sinais:
1. **Frequência em alta contínua:** > 2.2 a 2.5 em prospecção de público frio.
2. **CTR no link em declínio progressivo:** Queda de mais de 25% a 30% em relação à média histórica do anúncio.
3. **Custo por Conversão (CPA) / CPC em disparada:** Indicando leilão mais caro para tentar extrair conversão do mesmo público.

> [!IMPORTANT]
> **Decisão Operacional:** Identificada a fadiga, o criativo deve ser pausado imediatamente antes que sangre o orçamento da conta. Deve ser substituído por um novo ângulo ou nova roupagem do mesmo conceito vencedor.

---

## 3. Matriz de Diversidade Criativa

Não basta mudar apenas a cor de fundo ou a trilha sonora. Uma conta escalada precisa de **diversidade conceitual real**:

- **[V01] Storytelling / Jornada Real:** História humanizada, mostrando a frustração anterior e como a solução resolveu a rotina.
- **[V02] POV (Ponto de Vista):** Câmera na primeira pessoa demonstrando o manuseio real ou uso do produto/ferramenta na prática.
- **[V03] Demonstração Cirúrgica do Mecanismo:** Foco no "como funciona por dentro" (sem falsas promessas, com transparência).
- **[V04] Quebra de Objeção Frontal:** O criativo aborda diretamente a principal dúvida ou medo que impede o lead de comprar.
- **[V05] Comparativo Honesto:** "O que você costuma fazer vs O que esta solução faz", sem difamação ou desrespeito.

---

## 4. Auditoria de Safe Zones & Especificações Oficiais

Consulte [meta-creative-specs.md](file:///C:/Users/danie/.gemini/config/skills/ads/references/meta-creative-specs.md) para verificar:
- Proporção 9:16 (1080x1920) com margens seguras (250px topo e 140px rodapé livres de texto).
- Legendas nativas legíveis sem sobreposição na interface do Instagram/TikTok.
- Ausência de distorção provocada por melhorias automáticas de IA da plataforma.

---

## 5. Rastreamento Nominal de Criativos (Regra Otto)

Toda análise deve referenciar os criativos por seu **código nominal identificável** (ex: `[V01] POV_ROTEIRO_A`, `[F02] CARROSSEL_3_PASSOS`, `FEED_ESTATICO_PROVA_REAL`), destacando:
- O criativo **vencedor** para alocação de orçamento e iteração de novos ganchos.
- O criativo **perdedor/fadigado** para pausa imediata.
