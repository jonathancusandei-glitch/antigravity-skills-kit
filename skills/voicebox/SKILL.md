---
name: voicebox
description: Operate Voicebox (by Jamie Pine) for local zero-shot voice cloning, text-to-speech synthesis, speech transcription, and automated WhatsApp voice note pipelines via REST API (port 17493) and FastMCP server.
---

# Voicebox Skill (Voice Cloning & TTS Studio)

Operate and automate workflows with **Voicebox** (https://github.com/jamiepine/voicebox), an open-source, local-first voice synthesis and cloning studio powered by a Tauri (Rust) desktop app and Python FastAPI backend.

---

## 🚀 Architecture & Endpoints

By default, Voicebox runs its local REST API and FastMCP server on:
- **Base URL:** `http://127.0.0.1:17493`
- **Swagger Docs:** `http://127.0.0.1:17493/docs`
- **FastMCP Endpoint:** `http://127.0.0.1:17493/mcp` (Streamable HTTP)

---

## 🎙️ Core Operations

### 1. List Cloned Voice Profiles
Discover available voice profiles on the system:
```bash
curl http://127.0.0.1:17493/profiles
```
Response returns profile IDs, names (e.g., "Jonathan", "Helton", "Clinica"), language capabilities, and reference sample metadata.

### 2. Generate Speech from Cloned Voice (`POST /generate`)
Generate raw audio with specific engine and cloned profile parameters:
```bash
curl -X POST http://127.0.0.1:17493/generate \
  -H "Content-Type: application/json" \
  -d '{
    "text": "Olá, tudo bem? Aqui é o Jonathan da clínica.",
    "profile_id": "<profile_uuid>",
    "language": "pt"
  }' \
  --output output.wav
```

### 3. Agent Voice Output (`POST /speak`)
Speak directly using profile name or ID:
```bash
curl -X POST http://127.0.0.1:17493/speak \
  -H "Content-Type: application/json" \
  -H "X-Voicebox-Client-Id: n8n-automation" \
  -d '{
    "text": "Seu agendamento foi confirmado com sucesso para amanhã.",
    "profile": "Jonathan"
  }'
```

### 4. OpenAI Compatibility Route (`POST /v1/audio/speech`)
Drop-in replacement for OpenAI TTS nodes in n8n and LangChain:
```bash
curl -X POST http://127.0.0.1:17493/v1/audio/speech \
  -H "Content-Type: application/json" \
  -d '{
    "model": "tts-1",
    "voice": "<profile_id_or_name>",
    "input": "Mensagem para ser enviada pelo WhatsApp.",
    "response_format": "mp3"
  }' \
  --output voice.mp3
```

### 5. Transcription (`POST /transcribe`)
Transcribe client audio messages using local Whisper / Whisper Turbo:
```bash
curl -X POST http://127.0.0.1:17493/transcribe \
  -F "audio=@recording.ogg" \
  -F "model=whisper-turbo"
```

---

## 📲 WhatsApp Voice Note (PTT) Automation Pattern

To send the generated cloned voice as a **native WhatsApp voice note** (the green microphone bubble that plays inline, not as an audio attachment file):

### 1. Audio Conversion (FFmpeg / OGG Opus)
WhatsApp requires OGG container with Opus codec:
```bash
ffmpeg -i input.wav -c:a libopus -b:a 32k -vbr on -application voip output.ogg
```

### 2. n8n Node Configuration for Z-API / WhatsApp API
- **Endpoint:** `POST https://api.z-api.io/instances/{instanceId}/token/{token}/send-audio`
- **Body:**
```json
{
  "phone": "5533999999999",
  "audio": "https://seu-servidor-de-arquivos.com/audio.ogg",
  "waveform": [10, 25, 40, 80, 60, 40, 20, 10]
}
```
*Note: For Z-API, sending `.ogg` formatted with Opus will automatically render as a recorded voice message.*

---

## 🏢 Multi-Client & Multi-Tenant Setup (Agency / Clinic Workflow)

When managing multiple clients (e.g., Jonathan, Dr. Helton, Dr. Maria):
1. **Sample Ingestion:** Ingest a clean 30-60 second reference audio (.wav or .mp3) of each professional speaking naturally without background noise.
2. **Profile Mapping:** Store the `profile_id` associated with each client in Supabase / Postgres:
   - `client_id`: `helton` -> `voicebox_profile_id`: `e4b...`
   - `client_id`: `jonathan` -> `voicebox_profile_id`: `8a1...`
3. **Dynamic Dispatch in n8n:**
   - AI Agent generates contextual text response.
   - HTTP Request node in n8n queries `POST http://127.0.0.1:17493/generate` using the dynamic `voicebox_profile_id`.
   - Audio is converted to base64 or hosted URL and dispatched via WhatsApp API.

---

## 🛡️ Best Practices & Quality Controls
- **Audio Quality:** Never use noisy WhatsApp voice samples as reference audio. Use clean mic recordings.
- **PT-BR Pronunciation:** Ensure the chosen engine (Qwen3-TTS, Kokoro, or Chatterbox Multilingual) is loaded with Portuguese language support.
- **Honesty & Ethics:** Ensure the client and professional explicitly authorize the cloning of their voice. Never fabricate deceptive identity claims.
