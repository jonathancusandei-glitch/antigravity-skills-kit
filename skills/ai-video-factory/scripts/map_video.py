"""
map_video.py — Engenharia Reversa e Mapeamento Automatizado de Vídeos
Skill: ai-video-factory
"""

import os
import sys
import argparse
import subprocess
import json
import shutil

def run_cmd(cmd):
    p = subprocess.run(cmd, shell=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True, encoding='utf-8', errors='ignore')
    return p.returncode, p.stdout, p.stderr

def download_video(url, output_dir):
    os.makedirs(output_dir, exist_ok=True)
    video_path = os.path.join(output_dir, "reference_video.mp4")
    # Clean if exists
    if os.path.exists(video_path):
        os.remove(video_path)

    print(f"[*] Baixando video de {url}...")
    cmd = f'yt-dlp -f "best[ext=mp4]/best" --no-warnings -o "{video_path}" "{url}"'
    code, out, err = run_cmd(cmd)
    if code != 0 or not os.path.exists(video_path):
        # Fallback format
        cmd_fallback = f'yt-dlp -o "{video_path}" "{url}"'
        run_cmd(cmd_fallback)

    if not os.path.exists(video_path):
        raise RuntimeError(f"Erro ao baixar video: {err}")

    print(f"[+] Video baixado com sucesso: {video_path}")
    return video_path

def get_video_info(video_path):
    cmd = f'ffprobe -v error -select_streams v:0 -show_entries stream=width,height,duration,r_frame_rate -of json "{video_path}"'
    code, out, err = run_cmd(cmd)
    info = {}
    if code == 0:
        try:
            info = json.loads(out)
        except:
            pass
    return info

def extract_keyframes(video_path, output_dir, threshold=0.32):
    frames_dir = os.path.join(output_dir, "keyframes")
    os.makedirs(frames_dir, exist_ok=True)

    print(f"[*] Detectando mudancas de cena e extraindo keyframes (threshold={threshold})...")
    # ffmpeg scene detection filter
    filter_expr = f"select='gt(scene,{threshold})',showinfo"
    cmd = f'ffmpeg -y -i "{video_path}" -vf "{filter_expr}" -vsync vfr -q:v 2 "{frames_dir}/scene_%03d.jpg"'
    code, out, err = run_cmd(cmd)

    # Count extracted frames
    frames = sorted([f for f in os.listdir(frames_dir) if f.endswith(".jpg")])
    if len(frames) < 3:
        # Fallback: extract 1 frame every 2.5 seconds
        print("[!] Poucas cenas detectadas. Usando fallback de extracao regular a cada 2.5s...")
        cmd_fb = f'ffmpeg -y -i "{video_path}" -vf "fps=1/2.5" -q:v 2 "{frames_dir}/scene_%03d.jpg"'
        run_cmd(cmd_fb)
        frames = sorted([f for f in os.listdir(frames_dir) if f.endswith(".jpg")])

    print(f"[+] Total de {len(frames)} imagens ancora / keyframes extraidos em: {frames_dir}")
    return frames_dir, frames

def extract_audio(video_path, output_dir):
    audio_path = os.path.join(output_dir, "audio.wav")
    print("[*] Extraindo audio...")
    cmd = f'ffmpeg -y -i "{video_path}" -vn -ar 16000 -ac 1 "{audio_path}"'
    run_cmd(cmd)
    if os.path.exists(audio_path):
        print(f"[+] Audio extraido: {audio_path}")
        return audio_path
    return None

def main():
    parser = argparse.ArgumentParser(description="Mapeador de Videos para Engenharia Reversa")
    parser.add_argument("--url", help="URL do video no TikTok, YouTube Shorts ou Reels")
    parser.add_argument("--file", help="Caminho local para o arquivo de video")
    parser.add_argument("--out", default="workspace_mapping", help="Diretorio de saida")
    parser.add_argument("--threshold", type=float, default=0.32, help="Sensibilidade de deteccao de cena")

    args = parser.parse_args()

    out_dir = os.path.abspath(args.out)
    os.makedirs(out_dir, exist_ok=True)

    video_file = None
    if args.url:
        video_file = download_video(args.url, out_dir)
    elif args.file:
        video_file = os.path.abspath(args.file)
    else:
        print("Erro: Forneca --url ou --file")
        sys.exit(1)

    info = get_video_info(video_file)
    frames_dir, frames = extract_keyframes(video_file, out_dir, args.threshold)
    audio_file = extract_audio(video_file, out_dir)

    metadata = {
        "source": args.url if args.url else args.file,
        "video_path": video_file,
        "audio_path": audio_file,
        "frames_dir": frames_dir,
        "keyframe_count": len(frames),
        "keyframes": frames,
        "video_info": info
    }

    meta_path = os.path.join(out_dir, "mapping_meta.json")
    with open(meta_path, "w", encoding="utf-8") as f:
        json.dump(metadata, f, indent=2, ensure_ascii=False)

    print(f"\n[OK] Mapeamento concluido com sucesso!")
    print(f"[OK] Metadados salvos em: {meta_path}")
    print(f"[OK] Agora o agente Antigravity pode inspecionar os frames e gerar o Storyboard completo.")

if __name__ == "__main__":
    main()
