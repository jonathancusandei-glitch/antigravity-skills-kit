---
name: remotion
description: "Criação, animação e renderização programática de vídeos com React e Remotion adaptado para Antigravity. Ideal para vídeos 9:16 verticais, overlays de produtos, tipografia cinética, animações de dados e legendas automáticas."
tags: [remotion, react, video, programmatic-video, motion-graphics, shopee, tiktok]
---

# ⚛️ remotion — Programmatic Video Creation with React & Antigravity

Esta skill integra o poder do **Remotion** (`remotion-dev/remotion`) ao Antigravity. Com o Remotion, os vídeos são construídos como código React reutilizável e renderizados em arquivos MP4 determinísticos e de alta definição diretamente pelo terminal.

---

## ⚡ Comandos Principais no Terminal

```bash
# Inicializar um projeto Remotion 9:16 (TikTok / Reels / Shorts)
npx create-video --template=tiktok

# Abrir o Remotion Studio (Player e Timeline interativa)
npx remotion preview

# Renderizar composição para MP4 final
npx remotion render src/index.ts MainComposition out/video.mp4 --props='{"productName": "Mini Liquidificador"}'
```

---

## 📐 Estrutura de Composição 9:16 para Shopee

```tsx
import { Composition } from 'remotion';
import { ShopeeProductAd } from './ShopeeProductAd';

export const RemotionRoot: React.FC = () => {
  return (
    <Composition
      id="ShopeeAd"
      component={ShopeeProductAd}
      durationInFrames={30 * 15} // 15 segundos a 30fps
      fps={30}
      width={1080}
      height={1920}
      defaultProps={{
        productName: "Escova de Limpeza Elétrica 5 em 1",
        price: "R$ 39,90",
        discount: "55% OFF",
        freeShipping: true,
        primaryColor: "#EE4D2D", // Laranja Shopee
      }}
    />
  );
};
```
