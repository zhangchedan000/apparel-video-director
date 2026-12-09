#!/usr/bin/env python3
"""翻车 / 爆款视频分析：python3 07-检查/analyze_video.py 视频.mp4 [输出目录]
输出：每秒2帧拼图 grid.jpg、切镜头时间点、口播停顿、每秒音量。"""
import subprocess, sys, os, re
v = sys.argv[1]; out = sys.argv[2] if len(sys.argv) > 2 else "/tmp/analyze_" + os.path.basename(v)[:20]
os.makedirs(out, exist_ok=True)
def run(cmd): return subprocess.run(cmd, shell=True, capture_output=True, text=True)
dur = float(run(f'ffprobe -v error -show_entries format=duration -of csv=p=0 "{v}"').stdout.strip())
rows = max(1, int(dur * 2 / 10 + 0.999))
run(f'ffmpeg -loglevel error -y -i "{v}" -vf "fps=2,scale=200:-1,tile=10x{rows}" -frames:v 1 "{out}/grid.jpg"')
cuts = re.findall(r"pts_time:([0-9.]+)", run(f'ffmpeg -i "{v}" -vf "select=\'gt(scene,0.25)\',showinfo" -f null -').stderr)
run(f'ffmpeg -loglevel error -y -i "{v}" -ar 16000 -ac 1 "{out}/a.wav"')
sil = re.findall(r"silence_(start|end): ([0-9.]+)", run(f'ffmpeg -i "{out}/a.wav" -af silencedetect=n=-35dB:d=0.2 -f null -').stderr)
rms = re.findall(r"RMS_level=(-?[0-9.]+|-inf)", run(f'ffmpeg -i "{out}/a.wav" -af "asetnsamples=16000,astats=metadata=1:reset=1,ametadata=print:key=lavfi.astats.Overall.RMS_level" -f null -').stderr)
print(f"时长 {dur:.1f}s；拼图 {out}/grid.jpg（每格0.5秒，从左到右、从上到下）")
print("切镜头：", ", ".join(f"{float(c):.1f}" for c in cuts) or "无（一镜到底）")
pairs = [(float(sil[i][1]), float(sil[i+1][1])) for i in range(0, len(sil)-1, 2) if sil[i][0]=="start"]
print("口播停顿：", ", ".join(f"{a:.1f}-{b:.1f}" for a, b in pairs) or "无")
print("每秒音量(dB)：", " ".join(r[:5] for r in rms))
