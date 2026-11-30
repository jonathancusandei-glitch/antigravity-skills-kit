#!/usr/bin/env node

/**
 * Antigravity Secret Scanner
 * Escaneia código-fonte e arquivos de projeto em busca de segredos vazados
 */

const fs = require('fs');
const path = require('path');

const SECRET_PATTERNS = [
  { name: 'GitHub Personal Access Token', regex: /gh[pousr]_[A-Za-z0-9_]{36,255}/ },
  { name: 'OpenAI / AI Secret Key', regex: /sk-[a-zA-Z0-9_-]{32,}/ },
  { name: 'AWS Access Key ID', regex: /AKIA[0-9A-Z]{16}/ },
  { name: 'Generic Private Key', regex: /-----BEGIN (RSA|EC|DSA|OPENSSH|PGP)?\s?PRIVATE KEY-----/ },
  { name: 'Stripe Secret Key', regex: /sk_live_[0-9a-zA-Z]{24}/ },
  { name: 'Google API Key', regex: /AIzaSy[0-9A-Za-z_-]{33}/ },
  { name: 'Database Connection String with Password', regex: /postgres(ql)?:\/\/[^:]+:[^@]+@[^/]+/i },
  { name: 'JWT Token', regex: /eyJ[A-Za-z0-9-_=]+\.[A-Za-z0-9-_=]+\.[A-Za-z0-9-_.+/=]+/ },
  { name: 'Slack Bot Token', regex: /xoxb-[0-9]{11,13}-[0-9]{11,13}-[a-zA-Z0-9]{24}/ },
  { name: 'Meta Ads Bearer Token', regex: /EAB[a-zA-Z0-9]{100,}/ },
];

const IGNORED_DIRS = new Set(['node_modules', '.git', '.gemini', 'dist', 'build', '.next', 'coverage']);
const IGNORED_EXTS = new Set(['.png', '.jpg', '.jpeg', '.gif', '.ico', '.pdf', '.zip', '.enc', '.exe']);

function scanDirectory(dirPath, findings = []) {
  if (!fs.existsSync(dirPath)) return findings;

  const entries = fs.readdirSync(dirPath, { withFileTypes: true });

  for (const entry of entries) {
    const fullPath = path.join(dirPath, entry.name);

    if (entry.isDirectory()) {
      if (!IGNORED_DIRS.has(entry.name)) {
        scanDirectory(fullPath, findings);
      }
    } else if (entry.isFile()) {
      const ext = path.extname(entry.name).toLowerCase();
      if (IGNORED_EXTS.has(ext)) continue;

      try {
        const stats = fs.statSync(fullPath);
        if (stats.size > 2 * 1024 * 1024) continue; // Pular arquivos > 2MB

        const content = fs.readFileSync(fullPath, 'utf8');
        const lines = content.split('\n');

        lines.forEach((line, index) => {
          for (const pattern of SECRET_PATTERNS) {
            if (pattern.regex.test(line)) {
              findings.push({
                file: fullPath,
                line: index + 1,
                secretType: pattern.name,
                snippet: line.trim().slice(0, 80) + '...',
              });
              break;
            }
          }
        });
      } catch (err) {
        // Ignora arquivos ilegíveis
      }
    }
  }

  return findings;
}

const targetDir = process.argv[2] || process.cwd();
console.log(`\n🔍 Escaneando diretório em busca de segredos: ${targetDir}`);
const findings = scanDirectory(targetDir);

if (findings.length === 0) {
  console.log('✅ Nenhum segredo exposto encontrado no código!\n');
  process.exit(0);
} else {
  console.log(`\n⚠️  ALERTA: Foram detectados ${findings.length} possíveis segredos expostos:`);
  findings.forEach((f) => {
    console.log(`  [${f.secretType}] ${f.file}:${f.line}`);
    console.log(`     Trecho: ${f.snippet}`);
  });
  console.log('\n❌ Por favor, migre estes segredos para variáveis de ambiente ou arquivos .env antes de salvar ou publicar!\n');
  process.exit(1);
}
