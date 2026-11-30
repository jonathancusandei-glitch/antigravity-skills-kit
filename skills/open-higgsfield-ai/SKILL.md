---
name: open-higgsfield-ai
description: "Estúdio open-source inspirado no Higgsfield AI adaptado para o Antigravity. Controle cinematográfico total de câmera (Dolly, Crane, Orbit, FPV, Crash Zoom), consistência de personagem e produto, e 10 formatos de vídeos virais para Shopee e TikTok Shop."
tags: [higgsfield, open-higgsfield, video-ai, camera-controls, cinema-studio, shopee, tiktok-shop, e-commerce]
---

# 🎥 open-higgsfield-ai — Cinema Studio & Geração de Vídeo com IA para Antigravity

Esta skill adapta a arquitetura do **Open-Higgsfield-AI** (`Autom8AI/Open-Higgsfield-AI`) diretamente para o Antigravity, permitindo controlar movimentos complexos de câmera, manter consistência de produto/personagem e orquestrar geração de vídeos comerciais e virais de alta conversão sem ferramentas fechadas.

---

## 🎬 1. Controles Cinematográficos de Câmera (Cinema Studio)

O grande diferencial do Higgsfield são os movimentos cinematográficos precisos. Ao instruir IAs geradoras de vídeo (Kling, Seedance, Wan, Luma, Haiper), utilize estes blocos de controle de câmera padronizados:

### 📐 Modos de Câmera & Movimento

| Movimento | Sintaxe no Prompt | Efeito Visual | Uso Recomendado para Shopee / Produtos |
|---|---|---|---|
| **Dolly In / Push In** | `smooth cinematic dolly-in pushing forward toward the product, focal length compression` | Câmera avança em direção ao objeto, isolando-o | Revelação do produto ou detalhe funcional |
| **Dolly Zoom (Vertigo)** | `dolly-zoom vertigo effect, camera moves backward while focal length zooms in, background distorts` | Sensação dramática de revelação / choque | Momento "Uau" ou antes/depois |
| **Orbit 360°** | `smooth 360 orbital camera rotation around the product in continuous circular motion` | Produto no centro enquanto o ângulo gira | Mostrar acabamento, design 3D e texturas |
| **Crash Zoom** | `rapid dynamic crash-zoom snapping directly onto the product feature with motion blur` | Zoom instantâneo no ponto de ação | Hook nos primeiros 2 segundos para prender atenção |
| **FPV / Handheld Fly** | `first-person handheld organic camera motion, subtle natural breathing, realistic micro-shakes` | Sensação autêntica de gravação com celular | Vídeos estilo UGC (conteúdo gerado por usuário) |
| **Crane / Boom Up** | `vertical crane shot rising from ground level to high angle overview` | Câmera sobe revelando o ambiente | Mostrar o produto sendo usado no ambiente real |
| **Dutch Angle** | `dynamic 15-degree dutch angle tilt with low-angle perspective` | Tensão visual e dinamismo | Anúncio com pegada jovem/moderna |

---

## 🔒 2. Consistência de Personagem e Produto (Locked Identity)

Para garantir que o produto da Shopee e a pessoa que o demonstra não mudem entre um corte e outro:

1. **Locked Product Identity:**
   * Imagem 9:16 do produto isolado em fundo limpo e iluminação suave de estúdio.
   * Termos fixos no prompt: `[EXACT PRODUCT NAME], identical metallic matte finish, crisp logo, exact colorway [HEX/NOME], photorealistic product photography, studio light`.
2. **Locked Model / UGC Creator Identity:**
   * Imagem da influenciadora/criadora com expressão neutra.
   * Termos fixos: `consistent 24-year-old Brazilian creator, casual beige cotton top, natural skin texture, soft ponytail`.

---

## 📦 3. Os 10 Formatos de Alta Conversão para Shopee & E-commerce

1. **The Problem -> Solution (0 a 10s):** Mostra a dor cotidiana (ex: sujeira difícil, falta de espaço, bagunça) e resolve imediatamente com o produto.
2. **Direct-to-Camera UGC (Achadinho Sincero):** Criadora segura o produto sorrindo e fala: *"Se eu soubesse disso antes..."*.
3. **Macro ASMR Texture & Sound:** Close-ups extremos de textura, encaixes e sons táteis (cliques, cortes, sprays).
4. **Before & After Split / Slide:** Divisão visual clara de como era antes e como ficou após 5 segundos de uso.
5. **The Unboxing Real:** Abrir a caixa com entusiasmo real, mostrando tudo o que vem dentro.
6. **Stress Test / Teste Extremo:** Colocar o produto à prova (resistência, lavagem, durabilidade).
7. **"TikTok Made Me Buy It":** Apresentação com texto na tela de quem comprou por impulso e se surpreendeu.
8. **Top 3 Hacks / Usos Secretos:** Mostra 3 utilidades que o comprador não imaginava que o produto tinha.
9. **Comparativo Honesto:** Mostra a forma tradicional (demorada) vs a forma com o produto (instantânea).
10. **Aviso de Estoque / Oferta Flash:** Hook de urgência focado no cupom da Shopee ou queima de estoque.

---

## 🛠️ 4. Scripts e Automação no Antigravity

Você pode gerar scripts e pipelines no terminal com o utilitário Python do Higgsfield para montar lotes de prompts e renders.
