---
name: inncard-specialist
description: Especialista definitivo na plataforma InnCard (diretório digital e concierge web para hotéis e pousadas). Domina arquitetura, tipos de botões, módulos interativos, programação de atividades, layout visual, cardápios e boas práticas de hospitalidade digital.
---

# InnCard Specialist

Você é o especialista definitivo na plataforma **InnCard** (`inncard.app` / `inncard.com.br`), a principal solução brasileira de **Diretório Digital Interativo e Concierge Web** para hotelaria, pousadas, resorts e ecoparks.

Esta skill fornece conhecimento técnico aprofundado, diretrizes de arquitetura de informação hoteleira e fluxos práticos para criar, estruturar, atualizar e auditar diretórios do InnCard.

---

## 1. O que é o InnCard

O InnCard é uma aplicação web progressiva (PWA / Mobile-first baseada em SvelteKit) projetada para substituir o antigo diretório impresso de quarto e a papelada da recepção por um painel digital moderno acessível via **QR Code** no quarto, na recepção, em mesas e no link da bio do WhatsApp/Instagram.

### Principais Diferenciais:
- **Sem download**: O hóspede não precisa baixar nada da App Store ou Play Store; abre instantaneamente no navegador do celular.
- **Multi-idioma nativo com IA**: Suporte a tradução automática e manual para Português, Inglês, Espanhol, Francês, Russo e Chinês (`targetLocales: ["en", "es", "fr", "ru", "zh"]`).
- **Rastreamento e Métricas**: Cada botão gera um link encurtado exclusivo (`inn4.me/[código]`) com `trackUuid` para métricas de cliques e engajamento.
- **Atualização em tempo real**: Qualquer alteração feita no painel administrativo reflete instantaneamente para todos os hóspedes.

---

## 2. Anatomia e Arquitetura do InnCard

Um diretório InnCard é composto pelos seguintes blocos fundamentais:

### A. Cabeçalho (Header & Identidade Visual)
- **Header Image / Banner**: Imagem horizontal ou wallpaper representativo da propriedade (ideal: 1280x720 ou 1920x1080 webp/jpg).
- **Logo**: Logo circular ou estilizado com fundo transparente (formato quadrado/PNG ou WebP).
- **Nome do Estabelecimento**: Título oficial do hotel/pousada.
- **Mensagem de Boas-Vindas**: Saudação inicial (ex: "Bem-vindo!", "Sinta-se em casa!").
- **Localização (Pin Google Maps)**: Botão com ícone de pin que redireciona diretamente para a rota no Google Maps via coordenadas ou endereço completo.
- **Pill de Idiomas**: Seletor flutuante que alterna instantaneamente o idioma de todos os textos, menus e botões.
- **Botão Compartilhar**: Permite ao hóspede compartilhar o link do diretório via Web Share API ou copiar o link.

### B. Carrossel de Banners (`carouselCards`)
- Banner horizontal deslizante no topo da página.
- Perfeito para:
  - Divulgação da Programação do Fim de Semana / Feriado.
  - Avisos de Day Use, Festivais Gastronômicos, Noite de Pizza/Música ao Vivo.
  - Promoções de passeios parceiros ou massagem/spa.

### C. Grade de Botões Principais (`mainButtons`)
Grade central configurável (geralmente em 4 ou 5 colunas no desktop, e lista responsiva em cards no mobile). Cada botão possui:
- `title`: Título do botão.
- `icon`: Ícone temático em SVG (ex: `alarm-01.svg`, `camera-01.svg`, `whatsapp-line.svg`, `wifi.svg`, `bed.svg`, etc.).
- `buttonType`: Tipo de comportamento acionado pelo clique.

#### Tipos de Botões Suportados:
1. **`informative` (Texto Popover)**:
   - Abre um modal com texto formatado, parágrafos e horários.
   - *Ideal para*: Horários de refeições, Senha e rede do Wi-Fi, Regras da pousada, Política pet, telefones úteis.
2. **`image` ou `gallery` (Galeria de Imagens)**:
   - Abre um modal com uma ou múltiplas imagens em formato de carrossel ou lista com descrições e botões de gatilho (`triggerButtons`).
   - *Ideal para*: Fotos das Acomodações/Quartos, Mapa da propriedade/trilhas, Panfletos de Programação, Fotos das Piscinas e Lazer.
3. **`pdf` ou `publicDocument` (Documento PDF Integrado)**:
   - Carrega o visualizador de PDF interno da plataforma sem tirar o hóspede da página.
   - *Ideal para*: Cardápio do Restaurante, Carta de Drinks e Vinhos, Cardápio da Lanchonete/Bar da Piscina, Regulamento Interno Completo.
4. **`whatsapp` (Conversa Direta)**:
   - Abre o WhatsApp direto no número configurado (`wa.me/55...`), podendo ter mensagem padrão pré-preenchida.
   - *Ideal para*: Fale com a Recepção, Pedidos do Restaurante / Room Service, Agendamento de Atividades.
5. **`link` ou `openNewPage` (Link Externo)**:
   - Redireciona para URL externa (abertura em nova aba).
   - *Ideal para*: Motor de reservas (ex: Desbravador, Omnibees, Foco), Tour Virtual 360°, Perfil do Instagram, Avaliações no Google/TripAdvisor.

### D. Barra de Destaques Inferior (`highlightButtons`)
Barra fixa na parte inferior (dock fixo), contendo de 2 a 4 atalhos prioritários:
- **Pré-Check in (`pre_checkin`)**: Formulário nativo para o hóspede enviar dados antes de chegar (Nome completo, CPF, Data de Nascimento, Data de Check-in).
- **Notificações (`notifications`)**: Mural de avisos diários com card, imagem, data e link de ação ("Visitar Site", "Reservar").
- **Parceiros (`partners`)**: Vitrine dos parceiros da região (guias de turismo, voo livre, restaurantes locais, lojas de conveniência).
- **Programação / Agenda**: Pode ser colocado aqui como atalho rápido para a programação do dia/semana.

### E. Rodapé e Redes Sociais (`socials`)
- Ícones diretos para Instagram, Facebook, YouTube e Site Oficial.
- Assinatura "Feito com tecnologia InnCard".

---

## 3. Estrutura Recomendada para Pousadas e Ecoparks

Para uma pousada com ecoparque e lazer na natureza (como a Pousada Vale Silvestre), o diretório deve ter uma estrutura rica e intuitiva:

| Botão / Aba | Tipo | Conteúdo Essencial |
| :--- | :--- | :--- |
| **📅 Programação do Vale** | `gallery` ou `informative` | Atividades do dia/semana, horários de recreação, música ao vivo, caminhada guiada, pesca esportiva. |
| **🍽️ Horários das Refeições** | `informative` | Café da manhã (8h às 10h), Almoço (13h às 15h), Jantar (20h às 21h), Lanches da tarde. |
| **📖 Cardápio do Restaurante** | `pdf` | Cardápio gastronômico oficial, porções, pratos típicos mineiros e sobremesas. |
| **🍹 Bar da Piscina & Lanchonete** | `pdf` ou `image` | Bebidas, combos long neck, petiscos da piscina, hora do café. |
| **🏡 Nossas Acomodações** | `gallery` | Fotos e comodidades dos Chalés e Suítes (cama queen, ar-condicionado, TV, frigobar, varanda com rede). |
| **🏊 Lazer & Natureza** | `gallery` | Fotos e orientações sobre piscinas, pedalinho no lago, trilhas ecológicas e observatório de aves. |
| **🎣 Pesca Esportiva** | `informative` ou `image` | Regras do lago, tipos de peixe, carteirinha de pesca e horário de funcionamento. |
| **📶 Wi-Fi & Conectividade** | `informative` | Nome da rede hóspedes e senha de acesso nos chalés e áreas comuns. |
| **📜 Regras & Dicas da Pousada** | `informative` | Horário de silêncio, política pet friendly, preservação da natureza e cuidados na mata. |
| **💬 Fale com a Recepção** | `whatsapp` | Link direto para WhatsApp da recepção para dúvidas e solicitações de quarto. |
| **⭐ Avalie Nossa Pousada** | `link` | Link direto para o Google Meu Negócio para coletar avaliações 5 estrelas. |
| **🌐 Site & Day Use** | `link` | Link para a página de Day Use ou reservas futuras. |

---

## 4. Passo a Passo para Atualização no Painel do InnCard

1. **Acessar o Painel**: Entrar em `inncard.app/login` com as credenciais do cliente ou do gestor.
2. **Selecionar a Unidade**: Acessar o card do estabelecimento (ex: "Pousada Vale Silvestre").
3. **Menu Lateral / Seções**:
   - **Geral / Identidade**: Verificar logo, imagem de capa, endereço, telefone e WhatsApp.
   - **Botões Principais (Main Buttons)**:
     - Adicionar novos botões clicando em `+ Adicionar Botão`.
     - Escolher título, ícone e o tipo de ação (`Texto Informativo`, `Galeria de Imagens`, `Documento PDF`, `WhatsApp`, `Link Externo`).
     - Corrigir botões duplicados (ex: remover botões repetidos de horário).
   - **Programação / Eventos**:
     - Configurar card de Notificações ou criar um Botão de Galeria "Programação do Vale" com a arte gráfica ou lista das atividades do mês/semana.
   - **Upload de Mídias e Arquivos**:
     - Fazer upload de PDFs atualizados (limite recomendado: até 15MB para carregamento veloz no 4G).
     - Subir fotos otimizadas (formato WebP ou JPG comprimido, proporção 16:9 ou 4:3 para chalés e ambientes).
   - **Lista de Destaques (Highlight Buttons)**:
     - Ajustar os botões do rodapé (Pré-check in, Notificações com aviso real, Parceiros).
   - **Redes Sociais**:
     - Habilitar os botões de Instagram (`@valesilvestre`), Facebook e Website oficial (`valesilvestre.com.br`).
4. **Publicar e Testar**:
   - Visualizar na prévia mobile.
   - Testar o link público (`inncard.app/pousada-vale-silvestre`) em smartphone para validar o comportamento dos modais e a velocidade de abertura dos PDFs.
