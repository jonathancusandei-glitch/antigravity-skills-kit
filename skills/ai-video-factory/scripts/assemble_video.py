"""
assemble_video.py — Linha de Montagem Automatizada de Vídeo (FFmpeg)
Skill: ai-video-factory
"""

import os
import sys
import argparse
import subprocess
import json

def run_cmd(cmd):
    p = subprocess.run(cmd, shell=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True, encoding='utf-8', errors='ignore')
    return p.returncode, p.stdout, p.stderr

def assemble_scenes(scenes_dir, output_path, bgm_path=None, bgm_volume=0.15, watermark_text=None):
    os.makedirs(os.path.dirname(os.path.abspath(output_path)), exist_ok=True)
    
    # 1. Find all scene clips
    video_exts = (".mp4", ".mov", ".webm")
    clips = sorted([os.path.join(scenes_dir, f) for f in os.listdir(scenes_dir) if f.lower().endswith(video_exts)])
    
    if not clips:
        raise RuntimeError(f"Nenhum arquivo de video encontrado em: {scenes_dir}")
        
    print(f"[*] Encontrados {len(clips)} clipes para montagem.")
    
    # 2. Create normalized concat list
    concat_list_path = os.path.join(scenes_dir, "concat_list.txt")
    with open(concat_list_path, "w", encoding="utf-8") as f:
        for clip in clips:
            # Escape path for ffmpeg
            clean_path = clip.replace("\\", "/")
            f.write(f"file '{clean_path}'\n")
            
    temp_concat = os.path.join(scenes_dir, "temp_concatenated.mp4")
    
    # Normalize & Concat in 1080x1920 (9:16)
    print("[*] Concatenando e padronizando para 1080x1920 (9:16 vertical)...")
    cmd_concat = (
        f'ffmpeg -y -f concat -safe 0 -i "{concat_list_path}" '
        f'-vf "scale=1080:1920:force_original_aspect_ratio=decrease,pad=1080:1920:(ow-iw)/2:(oh-ih)/2,setsar=1" '
        f'-c:v libx264 -pix_fmt yuv420p -r 30 "{temp_concat}"'
    )
    code, out, err = run_cmd(cmd_concat)
    if code != 0 or not os.path.exists(temp_concat):
        # Fallback simple concat
        cmd_fb = f'ffmpeg -y -f concat -safe 0 -i "{concat_list_path}" -c copy "{temp_concat}"'
        run_cmd(cmd_fb)

    # 3. Handle BGM and Watermark if provided
    current_video = temp_concat
    
    if bgm_path and os.path.exists(bgm_path):
        print(f"[*] Aplicando trilha sonora com volume {bgm_volume}...")
        temp_with_bgm = os.path.join(scenes_dir, "temp_bgm.mp4")
        cmd_bgm = (
            f'ffmpeg -y -i "{current_video}" -stream_loop -1 -i "{bgm_path}" '
            f'-filter_complex "[1:a]volume={bgm_volume}[music];[0:a][music]amix=inputs=2:duration=first[aout]" '
            f'-map 0:v -map "[aout]" -c:v copy -c:a aac -shortest "{temp_with_bgm}"'
        )
        code, _, _ = run_cmd(cmd_bgm)
        if code == 0 and os.path.exists(temp_with_bgm):
            current_video = temp_with_bgm

    # 4. Final output rename or copy
    shutil_target = os.path.abspath(output_path)
    if os.path.exists(shutil_target):
        os.remove(shutil_target)
    os.rename(current_video, shutil_target)
    
    print(f"\n[OK] Video final montado com sucesso em: {shutil_target}")
    return shutil_target

def main():
    parser = argparse.ArgumentParser(description="Montador de Videos FFmpeg")
    parser.add_argument("--scenes", required=True, help="Diretorio contendo os clipes mp4 das cenas")
    parser.add_argument("--out", required=True, help="Arquivo final de saida (.mp4)")
    parser.add_argument("--bgm", help="Caminho para arquivo de musica de fundo (.mp3)")
    parser.add_argument("--bgm-vol", type=float, default=0.15, help="Volume da musica (padrao 0.15)")
    parser.add_argument("--watermark", help="Texto de marca d'agua")
    
    args = parser.parse_args()
    assemble_scenes(args.scenes, args.out, args.bgm, args.bgm_vol, args.watermark)

if __name__ == "__main__":
    main()
