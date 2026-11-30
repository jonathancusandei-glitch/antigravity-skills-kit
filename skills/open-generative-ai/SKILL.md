---
name: open-generative-ai
description: "Estúdio open-source unificado de IA Generativa para Antigravity baseado no Open-Generative-AI. Suporte a 600+ modelos de vídeo e imagem (Kling, Luma, Flux, Sora, Veo), pipelines de criação sem restrições, estúdios de roteiro, lip-sync e clipping de cortes virais para e-commerce."
tags: [open-generative-ai, generative-ai, ai-video, multi-model, flux, kling, luma, shopee, tiktok-shop]
---

# 🚀 open-generative-ai — Estúdio Unificado de IA Generativa para Vídeo & E-commerce

Esta skill traz a arquitetura e os fluxos do repositório **Open-Generative-AI** (`Anil-matcha/Open-Generative-AI`) adaptados diretamente para o ambiente **Antigravity**. Ela permite orquestrar pipelines de vídeo com IA generativa, chaining de modelos (imagem -> animação -> voz -> montagem) e produção de criativos de alta retenção para a Shopee.

---

## 🏛️ Os Estúdios do Ecossistema

### 1. Image Studio (Geração de Imagens de Produto)
* **Modelos:** Flux.1 Pro/Schnell, Midjourney v6, SDXL, Ideogram.
* **Foco em E-commerce:** Renderização realista de embalagens, produtos em uso em cozinhas/quartos brasileiros, texturas sem aberrações e fundo limpo.
* **Prompt Base:**
  ```text
  Commercial product photography of [PRODUTO], placed on a clean modern Brazilian marble kitchen countertop, natural morning window lighting, shallow depth of field, 8k resolution, crisp details, zero artificial glow, photorealistic 35mm --ar 9:16
  ```

### 2. Video Studio (Image-to-Video & Text-to-Video)
* **Modelos:** Kling 1.5, Luma Dream Machine, Wan 2.1, Minimax Hailuo, Runway Gen-3.
* **Foco em Movimento Físico:** Sem distorções ou alucinações. O prompt foca em **física e ação**:
  ```text
  Realistic smooth demonstration video: A hand presses the button of [PRODUTO], liquid begins spinning rapidly creating a smooth vortex, water droplets misting gently, natural camera shake, perfectly stable geometry, 1080x1920 vertical format.
  ```

### 3. Voiceover & Audio Studio
* **Modelos:** Edge-TTS (100% gratuito e local), ElevenLabs, F5-TTS.
* **Vozes em Português do Brasil:**
  * `pt-BR-FranciscaNeural` (tom feminino amigável, entusiasmado, perfeito para achadinhos).
  * `pt-BR-AntonioNeural` (tom confiável, narrativo, firme).
  * `pt-BR-ThalitaNeural` (tom jovem descontraído, estilo criadora de TikTok).

### 4. AI Clipping & Hook Studio
* Identifica os pontos exatos de quebra de padrão nos primeiros 3 segundos de um vídeo de produto para reter o público antes de ele passar para o próximo vídeo no feed.

---

## 🔄 Pipeline Automatizado no Antigravity

```mermaid
flowchart LR
    A["Mineração de Produto Shopee"] --> B["Geração de Âncoras (Image Studio)"]
    B --> C["Animação dos Takes (Video Studio)"]
    C --> D["Locução Expressiva (Audio Studio)"]
    D --> E["Montagem & Legendas Dinâmicas (FFmpeg / Remotion)"]
    E --> F["Vídeo 9:16 Pronto para Publicação"]
```
