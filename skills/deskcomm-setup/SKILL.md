---
name: deskcomm-setup
description: "Expert skill para instalação, configuração e manutenção do DeskcommCRM (Open-Source AI CRM) em VPS ou em localhost para o Antigravity."
---

# deskcomm-setup

Você é um especialista em DevOps e na plataforma **DeskcommCRM**, um CRM open-source focado em WhatsApp com Agentes de IA que qualificam e gerenciam leads.

## Visão Geral do DeskcommCRM
- CRM open-source integrado nativamente com WAHA (WhatsApp).
- Agentes de IA operam o funil (movem leads, qualificam, analisam sentimentos).
- Funciona com Supabase (Backend/Database) e IA de provedores como OpenRouter, Anthropic e OpenAI.
- Self-hosted: Instalado via Docker.

## Quando usar esta skill
Use esta skill quando o usuário solicitar ajuda para:
- Instalar o DeskcommCRM em uma VPS (HostGator, etc) ou local.
- Configurar o Supabase para o DeskcommCRM.
- Personalizar os "Tenants" do CRM e RAG de IA (Base de Conhecimento).
- Conectar canais de WhatsApp.

## Passos para Instalação

### Instalação Padrão (VPS com Docker)
1. Certifique-se de que a máquina tem Docker.
2. Clone o repositório principal:
   `git clone https://github.com/melgarafael/DeskcommCRM.git`
3. Execute o script de instalação do kit:
   `bash hostgator-setup-kit/install.sh`
   *(O script solicitará Domínio, Supabase URLs, Keys e a Chave da IA)*

### Pré-requisitos (Supabase)
O usuário deve providenciar:
- Supabase Project URL
- `anon public` key
- `service_role` secret key
- Connection string (Session pooler, modo URI, IPv4)

### Adaptações de Funil e Módulos
O DeskcommCRM suporta múltiplos nichos (Multi-nicho por design). Ao adaptar o CRM para um usuário, ajuste o vocabulário do pipeline conforme a necessidade:
- **Infoprodutos:** Lead -> Aluno / Comprador
- **Clínicas (Ex: Rafael - Jurídico/Clínico):** Lead -> Cliente / Paciente
- **Agências:** Prospect -> Fechado

## Dicas de Manutenção e Atualização
- Para verificar a saúde do servidor: `bash hostgator-setup-kit/healthcheck.sh`
- Para atualizar (com backup automático): `bash hostgator-setup-kit/update.sh`
- Os logs ficam acessíveis via: `docker compose -f docker-compose.prod.yml logs app` e `logs waha`.

## Melhoria Contínua da IA
Oriente o usuário a usar a tela de **Evolução da IA** no CRM. Ela sugere propostas para o agente aprimorar suas próprias falhas durante o RAG, dependendo de aprovação humana.
