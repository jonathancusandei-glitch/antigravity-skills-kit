# 📖 Manual Completo de Prompts & Engenharia Narrativa
**Skill:** `ai-video-factory` | **Ecossistema:** Antigravity

---

## 1. Prompt de Engenharia Reversa & Mapeamento de Storyboard

Quando receber um vídeo de referência (seja link do TikTok, YouTube Shorts, Reels ou arquivo MP4), o Antigravity executa a análise estrutural completa:

```markdown
Você é um Diretor de Animação e Especialista em Engenharia Reversa de Vídeos Virais de IA.
Sua missão é dissecar cirurgicamente o vídeo fornecido e mapeá-lo em formato de Storyboard Técnico para modelagem.

Estruture a saída exatamente assim:
1. Resumo Executivo do Vídeo:
   - Gancho Central (Hook): Qual a quebra de expectativa nos primeiros 3 segundos?
   - Padrão Narrativo / Trope: (ex: Bebês Siameses Rejeitados, Partilha Injusta de Herança, Mutação Mágica, Traição Familiar, Vingança).
   - Duração total e contagem exata de Cenas / Imagens Âncora.
   - Emoção dominante (Humor negro, indignação moral, drama familiar, surpresa).

2. Tabela Detalhada de Storyboard (Cena a Cena):
   | Cena # | Tempo (s) | Diálogo / Narração Exata | Descrição Visual Estática (Imagem Âncora) | Dinâmica de Animação (Image-to-Video) |
   |---|---|---|---|---|
   | 01 | 00:00 - 00:03 | [Fala transcrita] | [Sujeito, pose, expressão facial extrema, fundo, luz, plano] | [Movimento de câmera, ação física, lágrimas, virada de rosto] |
   ...

3. Elementos de Retenção & Pacing:
   - Pontos exatos de virada (Drop / Plot Twists).
   - Uso de efeitos sonoros (SFX) e batida musical.
```

---

## 2. Prompts de Personagens Âncora (Consistência Visual Absoluta)

> **Regra de Ouro do Vídeo:** NUNCA gere as cenas diretamente sem antes gerar os personagens principais isolados em **fundo neutro**. Essas imagens servirão como "Image Prompts" (referência visual) no Flow, Midjourney ou Kling.

### Template:
```text
Full body portrait of [NOME/TIPO DO PERSONAGEM], [ESTILO ARTÍSTICO: ex: 3D Pixar animation style / Hyper-realistic cinematic 35mm], [CARACTERÍSTICAS FÍSICAS ÚNICAS: ex: anthropomorphic sad little pear with round big glossy eyes, tiny green stem, detailed skin texture], standing neutral pose, clean solid neutral studio grey background, soft studio three-point lighting, clean silhouette, high detail, 8k resolution, centered composition --ar 9:16
```

### Exemplo (Nicho Frutas / Cartoon Humor Ácido):
```text
Full body portrait of a baby anthropomorphic pear, 3D animated movie style, cute expressive face with teary glossy black eyes, subtle green peel texture, wearing small diaper, standing in neutral pose, clean neutral solid grey studio background, soft cinematic studio lighting, sharp focus --ar 9:16
```

### Exemplo (Nicho Drama Humano / Realismo Emocional estilo Kel Contos):
```text
Full body portrait of an elderly 70-year-old Brazilian humble street musician, deep weathered wrinkles, warm kind eyes, holding a worn classical acoustic guitar, wearing faded denim jacket and clean white shirt, standing in neutral posture, solid neutral light-grey studio background, soft natural lighting, high dynamic range, photorealistic 35mm photography --ar 9:16
```

---

## 3. Prompts de Cena Base (Text-to-Image / Imagens Âncora)

Cada imagem de cena deve ser gerada na proporção **9:16 vertical** e amarrar os personagens de referência.

### Estrutura do Prompt de Cena:
`[Ângulo de Câmera & Enquadramento]` + `[Personagens e suas Expressões Faciais/Poses]` + `[Ambiente & Cenário]` + `[Iluminação & Clima]` + `[Estilo Artístico Consistente]`

### Exemplo de Cena 01 (Hook de Alta Retenção):
```text
Close-up dynamic front angle, two newborn baby anthropomorphic pears attached together back-to-back, one crying loudly with tears streaming down and wide open mouth, the other looking shocked and confused, lying on a pediatric medical examination table in a vibrant clinic, bright dramatic hospital ceiling lights, soft volumetric atmosphere, 3D animated film render, masterpiece, hyper-detailed --ar 9:16
```

### Exemplo de Cena 02 (Conflito / Decisão):
```text
Medium shot, an angry tall father pear standing abruptly, pointing his wooden walking stick with stern furious expression towards the small crying baby, mother in the blurred background covering her face in distress, modest vintage kitchen setting, warm moody contrast lighting with deep shadows, cinematic composition, 3D animated style --ar 9:16
```

---

## 4. Prompts de Animação (Image-to-Video / Flow / Kling / Luma / Hailuo)

No processo de Image-to-Video, o prompt NÃO deve descrever o cenário de novo, mas sim **O MOVIMENTO FÍSICO E A CÂMERA**.

### Estrutura do Prompt de Vídeo:
`[Movimento de Câmera]` + `[Atuação do Personagem / Expressão]` + `[Micro-física / Dinâmica de Partículas]`

### Exemplo 1 (Movimento Dramático Sutil):
```text
Slow cinematic push-in camera towards the baby's face. The character cries intensely, mouth opening and closing in distress, realistic tears rolling down cheeks, subtle chest breathing motion, natural blink. Keep character features and lighting strictly consistent with the first frame.
```

### Exemplo 2 (Ação Rápida / Multi-Shot):
```text
Camera tracks backward rapidly as the character points finger forward angrily, shaking hand with frustration, angry scowl, furrowing eyebrows, shouting aggressively. Smooth natural character movement, stable background.
```

---

## 5. Bypasses Seguros de Moderação (Anti-Bloqueio no Flow / IAs)

Muitas IAs de imagem/vídeo barram termos dramáticos comuns em histórias populares (ex: "divórcio", "separar bebês grudados", "choro de desespero", "morte", "sangue", "hospital cirurgia").

| Termo Bloqueado | Substituto Técnico Seguro (Gera o mesmo visual) |
|---|---|
| `separate conjoined babies` | `two identical baby characters positioned side by side, dramatic split composition` |
| `bloody wound / injury` | `worn rustic bandages, red glowing magical dust, subtle painted scuff mark` |
| `violent punch / hit` | `fast motion blur push, dynamic impact dust, character stumbling backward` |
| `funeral / cemetery` | `solemn rainy memorial garden, holding a single white flower, misty morning` |
| `angry shouting aggressively` | `animated high-energy theatrical expression, wide open speaking mouth, dramatic posture` |

---

## 6. Roteirização Anti-Robô (Diálogos Naturais de Alta Retenção)

Para evitar que os vídeos parem parecendo "gerados por robô", o roteiro deve seguir as regras de ouro:

1. **Eliminar clichês de abertura:** Proibido frases como *"Era uma vez..."*, *"Em um mundo onde..."*, *"Tudo parecia normal até que..."*.
2. **Entrar no meio da briga (In Media Res):** A primeira fala já deve ser um tapa: *"Você não é mais meu filho!"*, *"Cala a boca e escuta o que o doutor falou!"*, *"Nem a pau que eu vou dividir metade com ele!"*.
3. **Linguagem coloquial autêntica:** Usar pausas, hesitações naturais, gírias brasileiras do dia a dia e ritmo que case perfeitamente com a dublagem.
