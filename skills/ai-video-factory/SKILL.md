---
name: ai-video-factory
description: "Fábrica autônoma de vídeos de IA para TikTok, Shorts e Reels baseada em engenharia reversa de virais, modelagem narrativa para qualquer nicho, geração de imagens âncora, prompts de Image-to-Video, montagem e estratégias anti-ban de monetização."
---

# 🎬 ai-video-factory — Fábrica Autônoma de Vídeos Virais de IA

Esta skill codifica o fluxo completo de produção e monetização de vídeos virais de IA para TikTok, Reels e YouTube Shorts, adaptando o processo de engenharia reversa diretamente para o ambiente **Antigravity** (dispensando ChatGPT Plus/Codex externos).

---

## ⚡ Divisão de Autonomia: O que o Agente Faz vs. O que Você Faz

| Etapa | Antigravity (Autônomo) | Você (Intervenção Mínima) |
|---|---|---|
| **1. Mineração** | Analisa padrões virais, ganchos e retenção | Envia links ou temas de interesse |
| **2. Engenharia Reversa** | Baixa o vídeo, extrai áudio, detecta cenas e extrai keyframes | Nenhuma (100% automático) |
| **3. Storyboard Técnico** | Mapeia cena por cena (visual, animação, diálogos) | Aprova ou solicita ajustes |
| **4. Transposição de Nicho** | Reescreve a história completa para o novo nicho | Escolhe o nicho alvo |
| **5. Prompts de Personagens** | Gera prompts de personagens âncora em fundo neutro | Gera no Flow/Midjourney |
| **6. Prompts de Cenas (T2I)** | Gera prompts 9:16 com referências amarradas | Gera no Flow/Midjourney |
| **7. Prompts de Vídeo (I2V)** | Gera prompts de câmera, atuação e multi-shot | Gera no Flow/Kling/Luma |
| **8. Montagem & Pós** | Gera scripts FFmpeg (concat, áudio, SFX, marca d'água) | Exporta ou valida no CapCut |
| **9. Dossiê Anti-Ban** | Salva histórico de projetos e camadas para recurso | Posta no app do TikTok |

---

## 🚀 Fluxo Operacional em 7 Fases

### Fase 1: Mineração & Radar de Padrões Virais
Ao buscar inspiração no TikTok / Shorts, priorizar canais com média sustentada de visualizações (>500k views constantes).

**Os 5 Padrões Narrativos Mais Lucrativos:**
1. **O Rejeitado / Anomalia:** Bebês siameses ou personagens nascidos com condição bizarra rejeitados pela família que depois dão a volta por cima.
2. **Partilha Injusta de Herança:** Pai favorece um filho arrogante e expulsa o humilde; anos depois o cenário se inverte.
3. **Condição Mágica / Caga Ouro:** Personagem descobre poder absurdo ou inconveniente que atrai ganância.
4. **Traição Familiar Revelada:** Segredo guardado por anos desmorona em público na frente de todos.
5. **Vingança & Transformação Estética:** Personagem ridicularizado se transforma e confronta seus algozes.

---

### Fase 2: Engenharia Reversa Automatizada no Antigravity
Para dissecar um vídeo viral sem trabalho manual de prints:

```powershell
python "C:\Users\danie\.gemini\config\skills\ai-video-factory\scripts\map_video.py" --url "URL_DO_TIKTOK_OU_YOUTUBE" --out "workspace/video_01"
```

O script:
1. Faz o download em alta definição com `yt-dlp`.
2. Extrai o áudio mestre para transcrição.
3. Detecta transições de cena e extrai todos os quadros-chave (`scene_001.jpg`, `scene_002.jpg`...).
4. O Antigravity inspeciona os frames e gera o **Storyboard Técnico Completo**.

---

### Fase 3: Transposição Narrativa para Novo Nicho
O Antigravity pega a estrutura dramática do viral (curva de dopamina, ponto de tensão e reviravolta) e adapta para o novo nicho:

* **Exemplos de Nichos:**
  * **Novelinha de Humor Ácido:** Personagens cômicos, diálogos rápidos, gírias urbanas e quebras hilárias.
  * **Dramas Humanos Realistas (Estilo Kel Contos):** Histórias de 3 a 5 minutos, idosos humildes, lições de moral, alta retenção de público mais velho (altíssimo RPM).
  * **Mistério / Sobrenatural:** Encontros sinistros, suspense psicológico, cliffhangers.
  * **Pets & Animais Antropomórficos:** Conflitos do cotidiano vividos por cães, gatos e animais silvestres.

**Regra Anti-Robô nos Diálogos:**
* Zero frases clichês de IA (*"Mas mal sabia ele...", "E assim todos aprenderam..."*).
* Comece direto na ação (*In Media Res*).

---

### Fase 4: Personagens Âncora (Consistência Visual)
Antes de produzir qualquer cena, o Antigravity gera os prompts dos personagens principais **em fundo neutro de estúdio** (`clean neutral studio grey background --ar 9:16`).

Essas imagens são as âncoras para manter o rosto, textura, roupas e estilo visual idênticos em todas as cenas seguintes.

---

### Fase 5: Imagens de Cena (Text-to-Image)
Prompts gerados individualmente para cada cena do Storyboard:
* Enquadramento (Close-up, plano médio, plongée, contra-plongée).
* Iluminação atmosférica (volumétrica, contrastada, luz de janela).
* Referência do personagem atrelada.
* Bypasses de moderação aplicados caso a cena contenha termos sensíveis.

---

### Fase 6: Image-to-Video (Animação no Flow / Kling / Luma)
Os prompts de vídeo instruem estritamente o **movimento** e a **atuação**:
* Movimento de câmera: *Slow push-in, pan left, handheld shake sutil*.
* Expressão facial: *Choro com lágrimas escorrendo, olhos arregalados de choque, boca abrindo ao gritar*.
* Técnica **Multi-Shot:** Transições coordenadas dentro do mesmo take de 8 segundos quando aplicável.

---

### Fase 7: Montagem, Áudio & Protocolo Anti-Ban

#### Linha de Montagem no CapCut ou FFmpeg:
1. **Camada Principal Magnética:** Sem vácuos entre cenas.
2. **Trilha Sonora em 2 Tempos:**
   * Parte 1 (00:00 - Clímax): Trilha de tensão sutil ou instrumental neutro.
   * Parte 2 (Clímax - Final): Beat / funk ou drop marcante sincronizado na virada.
   * *Atenção à duração:* Trilha comercial não deve passar de 40 a 60 segundos.
3. **Sound Effects (SFX):** Whoosh em cada transição, batida seca em revelações, risadas/socos em pontos cômicos.
4. **Legendas Dinâmicas:** Fonte com borda preta (stroke), palavras em destaque. (Dica de ouro: desativar faixas de música antes de gerar legendas para o áudio ficar limpo).
5. **Marca d'Água Dinâmica:** Texto sutil que sobe nos primeiros 1.5s via keyframes com opacidade 30-40%.

#### Protocolo de Segurança TikTok (Gestão de Cluster de Contas):
* **Dossiê de Originalidade:** Mantenha cada projeto salvo em pasta própria (`/contas/conta_01/video_001/`) contendo o roteiro, imagens âncora e o arquivo de projeto do CapCut. Em caso de flag de "Conteúdo não original", envie o print da timeline e das camadas para reverter o strike.
* **Estratégia do Cluster (4 Contas):**
  * O TikTok fecha o faturamento do dia 1 ao 30 e paga no dia 15 do mês seguinte.
  * Trabalhe com 4 contas ativas. Se uma conta acumular avisos perto do fim do mês, saia do programa de criadores para congelar e garantir o saldo acumulado, continuando a produção nas outras contas reservas.

---

## 🛠️ Comandos Práticos

### Dissecando um Vídeo:
```bash
python "C:\Users\danie\.gemini\config\skills\ai-video-factory\scripts\map_video.py" --url "https://tiktok.com/@..." --out "projetos/video_01"
```

### Montando Vídeo Automatizado com FFmpeg:
```bash
python "C:\Users\danie\.gemini\config\skills\ai-video-factory\scripts\assemble_video.py" --scenes "projetos/video_01/clips" --out "projetos/video_01/final.mp4" --bgm "trilha.mp3" --bgm-vol 0.15
```
