#!/usr/bin/env bash
set -euo pipefail

KIT_ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
TARGET_CONFIG="$HOME/.gemini/config"

echo "=================================================================="
echo "Instalando Antigravity Skills Kit em $TARGET_CONFIG..."
echo "=================================================================="

mkdir -p "$TARGET_CONFIG"

for folder in skills agents rules; do
  if [ -d "$KIT_ROOT/$folder" ]; then
    echo "[+] Copiando $folder -> $TARGET_CONFIG/$folder"
    mkdir -p "$TARGET_CONFIG/$folder"
    cp -R "$KIT_ROOT/$folder/." "$TARGET_CONFIG/$folder/"
  fi
done

if [ ! -f "$TARGET_CONFIG/mcp_config.json" ] && [ -f "$KIT_ROOT/mcp_config.example.json" ]; then
  cp "$KIT_ROOT/mcp_config.example.json" "$TARGET_CONFIG/mcp_config.json"
  echo "[INFO] Template mcp_config.json criado. Preencha suas próprias chaves de API."
else
  echo "[INFO] mcp_config.json existente foi preservado. Veja mcp_config.example.json para referência."
fi

echo "=================================================================="
echo "[SUCESSO] Instalação concluída! Reinicie o Antigravity."
echo "=================================================================="
