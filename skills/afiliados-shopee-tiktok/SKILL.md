---
name: afiliados-shopee-tiktok
description: Estratégias completas para atuação como afiliado no TikTok Shop e Shopee, com influenciadora IA, mineração, Higgsfield MCP para geração de 10 vídeos, e gestão na pasta lojinhas.
tags: [afiliados, shopee, tiktok-shop, vendas, n8n, automacao, marketing, video-creator, higgsfield, ai-influencer]
---

# Estratégias e Automação para Afiliados: Shopee e TikTok Shop com Influenciadora IA

Bem-vindo à Skill de Marketing de Afiliados e Criação de Vídeos, otimizada para ecossistemas de alta tração como **Shopee** e **TikTok Shop**. Esta skill foca na utilização de uma **Influenciadora IA**, geração de vídeos em lote via **Higgsfield MCP**, e organização automatizada na pasta `lojinhas`.

## 1. Mineração e Organização na Pasta `lojinhas` no Google Drive

A escolha do produto é 80% do sucesso de uma campanha de afiliado. 

### Shopee & TikTok Shop
- **Estratégia:** Foco em produtos práticos, curiosos, inovadores ou soluções estéticas (ex: organizadores, gadgets, moda, skincare).
- **Parâmetros:** Vendas expressivas (1k+), avaliação 4.5+, apelo visual forte (efeito wow, #TikTokMadeMeBuyIt).

### Workflow de Organização (Obrigatório)
Sempre que minerar e aprovar um produto para criação de conteúdo:
1. Crie uma subpasta com o nome do produto dentro do diretório principal da lojinha no Drive: `G:\Meu Drive\01 - Profissional e Negócios\04 - Antigravity\lojinhas` (ex: `G:\...\lojinhas\mini-liquidificador\`).
2. Salve **todas as informações do produto** (links, descrição, preço, benefícios, imagens de referência) em um arquivo `.md` ou `.json` dentro desta pasta.
3. Salve as imagens de referência da sua Influenciadora IA e do Produto Isolado nesta mesma pasta para uso posterior no Higgsfield.

## 2. Automação de Vendas e Links (Workflow n8n)

Seu motor de crescimento está em conectar fontes de produtos aos canais de distribuição.
1. **Trigger:** Um webhook recebe a URL do produto.
2. **Transformação:** Conversão em URL de afiliado usando API ou manipulação de texto.
3. **Cérebro:** Geração de copy via IA (OpenAI/Anthropic).
4. **Distribuição:** Disparo imediato com o link rastreável para canais de destino.

## 3. Criação de Vídeos com Influenciadora IA via Higgsfield MCP

A retenção depende de ganchos visuais e consistência de personagem. Utilizaremos o **Higgsfield MCP** integrado ao Antigravity para gerar 10 formatos de vídeos simultâneos com sua Influenciadora IA.

### O Método de 3 Passos (Adaptado do GPT-6 Astra)

**Passo 1: Definir a Influenciadora IA (Model Reference)**
Tenha sempre a imagem base da sua influenciadora IA. Ela deve ser uma imagem ultra-realista 9:16 de corpo inteiro. Esta imagem será a "Locked Character Identity".

**Passo 2: Isolar o Produto/Roupa (Product Reference)**
Tenha uma imagem de referência do produto exato ou roupa isolada, em fundo limpo, realista e em alta qualidade (flat-lay ou produto puro). Esta imagem será a "Locked Product Identity".

**Passo 3: Geração em Lote no Higgsfield**
Com as imagens salvas na pasta do produto em `lojinhas/`, utilize a ferramenta Higgsfield MCP para gerar os 10 vídeos abaixo, garantindo a mesma pessoa (Influenciadora IA) e o mesmo produto em todos.

### Configurações Globais do Higgsfield:
- **Modelo:** Seedance 2.5
- **Resolução e Aspecto:** 720p, Vertical 9:16
- **Duração:** ~10 segundos por vídeo
- **Estilo:** Ultra-fotorealista, conteúdo autêntico de rede social (TikTok Shop Brazil)
- **Idioma/Áudio:** Português do Brasil (caso haja suporte de áudio no workflow)

### Os 10 Formatos de Vídeo a Serem Gerados:
Solicite ao Higgsfield MCP as seguintes 10 gerações separadas:
1. **Direct-to-Camera UGC:** Ela segura o produto perto da câmera, com um gancho curioso.
2. **First-Person POV:** Apenas mãos femininas interagindo com o produto (rosto não visível).
3. **Honest Review:** Ela sentada em ambiente casual, falando sobre a experiência sincera.
4. **Unboxing:** Close-ups abrindo a embalagem e a primeira reação.
5. **Problem -> Solution:** Demonstração visual rápida de um problema diário e a introdução do produto.
6. **Before & After:** Demonstração clara do estado anterior e do resultado com o produto (storytelling visual).
7. **Friend Recommendation:** Clima íntimo e casual, como se indicasse para um amigo no WhatsApp.
8. **Product Demonstration:** Foco total no produto operando, com close-ups.
9. **Lifestyle:** Produto inserido naturalmente na rotina dela, sem parecer anúncio de início.
10. **Viral Discovery:** Hook visual agressivo no primeiro segundo, gerando curiosidade imediata.

## 4. Prompts de Criação de Copies e Scripts de Vídeo

Para complementar os vídeos gerados, crie a copy para a legenda ou para grupos de WhatsApp.

### Prompt: Copy para WhatsApp / Telegram / Legendas
```text
Atue como um especialista em copywriting direto focado em conversão.
Dado o nome do produto "[NOME]", preço "R$[PRECO]" e detalhes presentes na pasta lojinhas/[PRODUTO], crie uma legenda para TikTok/Shopee ou mensagem para grupo contendo:
1. Um Hook forte com emojis.
2. O principal benefício destacado.
3. Call to action claro (ex: "Link na bio" ou "Clica no carrinho").
Seja extremamente natural, focado no público brasileiro.
```

## 5. Agregação e Marketing
- Utilize selos de "Compra Segura" e sempre utilize SubIDs nos links de afiliados para rastrear o desempenho de cada um dos 10 formatos de vídeos gerados.
