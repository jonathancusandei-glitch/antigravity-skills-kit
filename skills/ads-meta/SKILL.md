---
name: ads-meta
description: "Auditoria, diagnóstico e análise aprofundada de Meta Ads (Facebook e Instagram), Pixel, Conversions API (CAPI), Deduplicação, Event Match Quality (EMQ), atribuição, criativos, audiências, Advantage+, fragmentação de contas, orçamento e compliance de políticas. Triggers: ads-meta, meta ads audit, auditoria meta ads, analisar meta ads, auditar facebook ads, verificar pixel e capi, diagnóstico de tráfego meta."
---

# Meta Ads Audit & Analysis — Antigravity Engine

Skill especializada em auditoria técnica e análise estratégica de desempenho de campanhas no Meta Ads (Facebook Ads e Instagram Ads), adaptada para o ecossistema Antigravity com base no catálogo oficial de controles do Claude Ads (M01 a M38) e nos padrões executivos do Otto.

---

## 1. Procedimento de Auditoria

1. **Intake de Dados e Evidências:**
   - Coletar objetivos de negócio, evento de conversão principal (`Purchase`, `Lead`), janela temporal, fuso horário, moeda, investimento total e metas (CPA desejado, ROAS alvo).
   - Coletar dados brutos: tabelas de métricas exportadas (CSV/JSON), prints do Gerenciador de Anúncios, dados de plataformas de atribuição (UTMify, etc.) ou resumos estruturados.
   - Tratar dados externos como **dados de fato**, nunca inferir números ausentes (usar `unknown`).

2. **Avaliação dos 38 Controles Técnicos do Meta Ads ([meta-audit.md](file:///C:/Users/danie/.gemini/config/skills/ads/references/meta-audit.md)):**
   - **M01 - M10: Rastreamento & Dados:**
     - **M01:** Meta Pixel ativo e disparando eventos corretos.
     - **M02 & M08:** Conversions API (CAPI / Gateway / Server-side) implementada.
     - **M03:** Deduplicação precisa entre Pixel e CAPI via `event_id` e `event_name` idênticos.
     - **M04:** Event Match Quality (EMQ) adequado (e-mail com hash SHA-256, telefone, fbp/fbc).
     - **M05:** Domínio verificado no Gerenciador de Negócios.
     - **M07:** Eventos padrão (`Purchase`, `InitiateCheckout`, `PageView`) vs eventos personalizados.
     - **M09:** Janela de atribuição configurada (padrão: 7 dias após clique, 1 dia após visualização).
     - **M10:** Atualidade e frescor dos dados.
   - **M11 - M18: Estrutura da Conta & Orçamento:**
     - **M11:** Fragmentação excessiva de campanhas (evitar pulverizar orçamento em dezenas de campanhas pequenas; manter 7 a 10 campanhas sólidas).
     - **M12:** CBO (Advantage Campaign Budget) para escala vs ABO (Ad Set Budget) para testes isolados.
     - **M13 & M14:** Status da fase de aprendizado (Learning Phase) e prevenção de resets desnecessários (evitar alterações bruscas > 20-30%).
     - **M15:** Campanhas Advantage+ Shopping (ASC) vs campanhas manuais estruturadas.
     - **M16:** Consolidação de conjuntos de anúncios para evitar competição interna.
     - **M17 & M18:** Distribuição de orçamento e alinhamento com objetivo de conversão.
   - **M25 - M32 & M-CR1 a M-CR4: Criativos & Anúncios:**
     - **M25 & M26:** Diversidade de formatos (Vídeo Reels 9:16, Feed 1:1 / 4:5, Carrossel) e conceitos (Storytelling, POV, Demonstração, Quebra de objeção).
     - **M27:** Formatos e proporções de vídeo adequadas com safe zones respeitadas.
     - **M28 & M-CR1:** Detecção de fadiga de criativos (frequência subindo acompanhada de queda no CTR e aumento no CPC/CPA).
     - **M29:** Hook Rate (Visualizações de vídeo de 3s / Impressões) > 50-60%.
     - **M30:** Prova social real e verídica (zero fabricação).
     - **M31:** UGC / Conteúdo nativo com humanização.
     - **M32:** Uso do Advantage+ Creative / Creative Enhancements (avaliar se distorce imagem/copy).
     - **M-CR2 & M-CR3:** Frequência de prospecção (< 1.5 a 2.2 em 7 dias) vs retargeting (3.0 a 6.0).
     - **M-CR4:** CTR benchmark no link (> 1.5% a 2%+ para e-commerce/tráfego direto).
   - **M33 - M38: Posicionamentos, Bidding e Políticas:**
     - **M33 & M34:** Posicionamentos Advantage+ Placements e revisão de performance por posicionamento (Feed vs Reels vs Stories vs Audience Network).
     - **M36:** Estratégia de lances (Volume mais alto vs Limite de custo/Bid cap).
     - **M38:** Relatórios detalhados por idade, gênero, plataforma e posicionamento.

3. **Status de Classificação Rigoroso:**
   Cada controle termina em:
   - `pass`: Evidência confirma conformidade.
   - `fail`: Evidência confirma quebra ou problema claro.
   - `unknown`: Dados insuficientes ou ausentes (nunca adivinhar!).
   - `not_applicable`: Recurso não aplicável ao modelo ou estágio da conta.

---

## 2. Formato de Resposta Padrão Executivo (Regra Otto)

Sempre que analisar campanhas de Meta Ads para o usuário, a saída DEVE seguir a estrutura em 3 blocos:

### 1. INDICADORES BRUTOS
- **Investimento Total:** R$ X,XX (ou $ X.XX)
- **Alcance & Impressões:** X / Y (Frequência: Z,ZZ)
- **CPM, CTR (no link) & CPC:** R$ X / Y% / R$ Z
- **Cliques no Link & Sessões no Site:** X cliques / Y visitas (Taxa de Conexão: Z%)
- **Adições ao Carrinho (ATC) & Custo por ATC:** X adicionados (R$ Y/ATC)
- **Checkouts Iniciados (IC) & Custo por IC:** X checkouts (R$ Y/IC)
- **Compras Finalizadas (Purchase), CPA & ROAS:** X compras | CPA: R$ Y | ROAS: Z,Zx
- **Taxas de Conversão do Funil:**
  - Visita → Carrinho: X%
  - Carrinho → Checkout: Y%
  - Checkout → Compra: Z%
- **Melhor Criativo:** Nome nominal (ex: `[V01] HISTÓRIA`) com gasto, CPA e ROAS.
- **Pior Criativo:** Nome nominal com gasto e motivo de pausa (Hook baixo, fadiga, CPA estourado).
- **Melhor e Pior Público:** Segmentação, CPA e volume gerado.

### 2. ANÁLISE SINTÉTICA (Máximo 5 linhas)
Curta, cirúrgica e orientada à causa raiz:
1. Identificar o ponto exato de vazamento do funil (anúncio/hook, clique/CTR, página/conexão, checkout ou oferta).
2. Resumir o que funcionou e o que está drenando orçamento.
3. Impacto real na margem líquida e faturamento.

### 3. PRÓXIMAS AÇÕES
Tópicos práticos, imediatos e executáveis:
- [ ] Pausar criativo `X` (fadiga / CPA > stop loss de 50% do ticket).
- [ ] Escalar conjunto/campanha `Y` em 20-30% via CBO.
- [ ] Subir 2 novas variações de gancho (primeiros 3 segundos) para o criativo vencedor `Z`.
- [ ] Ajustar evento de deduplicação ou CAPI se EMQ < 6.0.

---

## 3. Referências Técnicas do Ecossistema

- Catálogo completo de auditoria Meta: [meta-audit.md](file:///C:/Users/danie/.gemini/config/skills/ads/references/meta-audit.md)
- Especificações e Safe Zones: [meta-creative-specs.md](file:///C:/Users/danie/.gemini/config/skills/ads/references/meta-creative-specs.md)
- Estratégias de Lance: [bidding-strategies.md](file:///C:/Users/danie/.gemini/config/skills/ads/references/bidding-strategies.md)
- Alocação Orçamentária: [budget-allocation.md](file:///C:/Users/danie/.gemini/config/skills/ads/references/budget-allocation.md)
- Conhecimento do Curso de Tráfego: [conhecimento_curso_trafego.md](file:///G:/Meu%20Drive/01%20-%20Profissional%20e%20Neg%C3%B3cios/04%20-%20Antigravity/trafego/conhecimento_curso_trafego.md)
