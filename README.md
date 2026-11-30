# 🚀 Antigravity Skills Kit

Pacote compartilhável e **100% sanitizado** (sem chaves de API, tokens, conversas ou dados pessoais) com todas as **skills**, **subagentes** e **regras operacionais** configuradas no ecossistema **Google Antigravity**.

---

## 📦 O que está incluído

| Pasta / Arquivo | Conteúdo |
| :--- | :--- |
| `skills/` | **370+ Skills especializadas** (engenharia, tráfego pago, CRO, copywriting, automação n8n, SEO, SaaS, dados, design, Git, etc.) |
| `agents/` | **25 definições de subagentes** (`audit-*`, `copy-writer`, `creative-strategist`, `format-adapter`, `release-verifier`, `research-worker`, `skill-reviewer`, `source-verifier`, `visual-designer`) |
| `rules/` | Protocolos operacionais globais (`doe-framework.md`, `security-audit-policy.md`) e scanner de segredos (`scripts/scan-secrets.js`) |
| `mcp_config.example.json` | Modelo de configuração dos servidores MCP com placeholders (nenhuma credencial real) |
| `install.ps1` / `install.sh` | Instaladores seguros que copiam `skills/`, `agents/` e `rules/` para `~/.gemini/config` sem sobrescrever suas credenciais |

---

## 🛠️ Como Instalar

### Windows (PowerShell)
```powershell
git clone https://github.com/jonathancusandei-glitch/antigravity-skills-kit.git
cd antigravity-skills-kit
powershell -ExecutionPolicy Bypass -File .\install.ps1
```

### macOS / Linux
```bash
git clone https://github.com/jonathancusandei-glitch/antigravity-skills-kit.git
cd antigravity-skills-kit
chmod +x install.sh && ./install.sh
```

Após instalar, **reinicie o Antigravity**.

---

## 🔌 Configurando Servidores MCP (Opcional)

O arquivo [`mcp_config.example.json`](./mcp_config.example.json) lista a estrutura dos MCPs suportados (`firecrawl`, `n8n-mcp`, `stitch`, `supabase`, `google-maps`, `github`, `postgres`, `playwright`, `chrome-devtools-mcp`, `puppeteer`, `miro`, `atlassian`, `zapi`, `meta-ads`, `data-agent-kit`, `notebooks`, `visualization`).

Se quiser ativar algum deles:
1. Copie apenas os blocos desejados para o seu `~/.gemini/config/mcp_config.json`.
2. Substitua os placeholders `<SEU_...>` pelas **suas próprias chaves e tokens**.
3. **Nunca** faça commit de chaves reais no GitHub.
