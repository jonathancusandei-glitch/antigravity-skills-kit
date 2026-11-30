---
name: camofox-browser
description: Stealth headless browser automation server powered by Camoufox. Use for bypassing Cloudflare, Google CAPTCHA, and anti-bot defenses when prospecting businesses, researching Google Maps, checking websites, or scraping social media profiles for client analysis.
version: 1.0.0
---

# Camofox Browser - Stealth Agent Prospecting

Camofox e um navegador headless com spoofing de impressao digital (fingerprint) no nivel de C++ (baseado no Camoufox / Firefox). Ele permite navegar na web real, no Google Maps, Instagram, LinkedIn e sites com Cloudflare sem tomar bloqueios nem CAPTCHAs.

## Como Iniciar o Servidor
O servidor roda localmente em http://localhost:9377:
node C:\\Users\\danie\\camofox-browser\\server.js

## API de Prospeccao
1. Criar Aba: POST /tabs
2. Macro de Busca: POST /tabs/:tabId/navigate com @google_search
3. Snapshot Leve: GET /tabs/:tabId/snapshot
4. Clicar/Interagir: POST /tabs/:tabId/click
