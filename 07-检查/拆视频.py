#!/usr/bin/env python3
"""拆视频（12-11 23:13 用户：要一次拆到位，不要说几个问题之后再拆第二遍）
用法：python3 07-检查/拆视频.py 视频.mp4 [方案提示词.txt] [方案编号] [输出目录]
一次产出：
  1. grid.jpg       每 0.5 秒一格的总览
  2. rows.jpg       提示词每一行的开头 / 中间 / 结尾三帧（大图，看动作有没有做完、衣服状态）
  3. detail.jpg     每 1.5 秒一帧的上半身放大（领口、拉链头、胸口、帽绳、口袋），专门看细节穿模
  4. 文字：切镜头、口播停顿、每秒音量、每行计划时长 vs 音量起伏、全身段音量差
然后按 07-检查/拆视频清单.md 逐项过，一次写完所有问题。"""
import subprocess, sys, os, re
v = sys.argv[1]
_a = sys.argv[2:]
prompt = next((x for x in _a if x.endswith(".txt")), None)
planno = next((x for x in _a if x.isdigit()), None)
out = next((x for x in _a if not x.endswith(".txt") and not x.isdigit()), "/tmp/拆_" + os.path.basename(v)[:16])
os.makedirs(out, exist_ok=True)
def run(cmd): return subprocess.run(cmd, shell=True, capture_output=True, text=True)
dur = float(run(f'ffprobe -v error -show_entries format=duration -of csv=p=0 "{v}"').stdout.strip())
rows = max(1, int(dur * 2 / 10 + 0.999))
run(f'ffmpeg -loglevel error -y -i "{v}" -vf "fps=2,scale=200:-1,tile=10x{rows}" -frames:v 1 "{out}/grid.jpg"')
# 细节放大：上半身（画面上 15%–75%）每 1.5 秒
n = int(dur / 1.5) + 1
run(f'ffmpeg -loglevel error -y -i "{v}" -vf "fps=1/1.5,crop=iw*0.8:ih*0.6:iw*0.1:ih*0.15,scale=300:-1,tile={min(n,10)}x{(n+9)//10}" -frames:v 1 "{out}/detail.jpg"')
cuts = re.findall(r"pts_time:([0-9.]+)", run(f'ffmpeg -i "{v}" -vf "select=\'gt(scene,0.25)\',showinfo" -f null -').stderr)
run(f'ffmpeg -loglevel error -y -i "{v}" -ar 16000 -ac 1 "{out}/a.wav"')
sil = re.findall(r"silence_(start|end): ([0-9.]+)", run(f'ffmpeg -i "{out}/a.wav" -af silencedetect=n=-35dB:d=0.2 -f null -').stderr)
rms = re.findall(r"RMS_level=(-?[0-9.]+|-inf)", run(f'ffmpeg -i "{out}/a.wav" -af "asetnsamples=16000,astats=metadata=1:reset=1,ametadata=print:key=lavfi.astats.Overall.RMS_level" -f null -').stderr)
print(f"时长 {dur:.1f}s；总览 {out}/grid.jpg；细节 {out}/detail.jpg")
print("切镜头：", ", ".join(f"{float(c):.1f}" for c in cuts) or "无（一镜到底）")
pairs = [(float(sil[i][1]), float(sil[i+1][1])) for i in range(0, len(sil)-1, 2) if sil[i][0]=="start"]
print("口播停顿：", ", ".join(f"{a:.1f}-{b:.1f}" for a, b in pairs) or "无", f"（共 {sum(b-a for a,b in pairs):.1f} 秒）")
vals = [float(r) if r != "-inf" else -90 for r in rms]
print("每秒音量(dB)：", " ".join(f"{x:.0f}" for x in vals))
if prompt:
    t = open(prompt, encoding="utf-8").read()
    _parts = re.split(r"\n(?=方案\d+)", t)
    if planno:
        t = next((x for x in _parts if x.startswith("方案" + planno)), t)
    elif len(_parts) > 1:
        print("提示词文件里有多条方案，请在命令里加方案编号，比如 387"); t = _parts[0]
    segs = re.findall(r"^\|\s*(\d+)\s*\|\s*([\d.]+)-([\d.]+)秒\s*\|\s*([^|]+)\|", t, re.M) or [(str(i+1), a, b, "") for i, (a, b) in enumerate(re.findall(r"^([\d.]+)-([\d.]+)秒", t, re.M))]
    frames = []
    for no, a, b, shot in segs:
        a, b = float(a), float(b)
        for k, ts in enumerate((a + 0.2, (a + b) / 2, max(a, b - 0.2))):
            f = f"{out}/r{no}_{k}.jpg"; run(f'ffmpeg -loglevel error -y -ss {ts:.2f} -i "{v}" -frames:v 1 -vf "scale=260:-1" "{f}"'); frames.append(f)
        seg_vol = [x for i, x in enumerate(vals) if a <= i < b]
        print(f"第{no}行 {a:g}-{b:g}秒 {shot.strip()}：音量 {min(seg_vol) if seg_vol else 0:.0f}~{max(seg_vol) if seg_vol else 0:.0f}dB")
    if frames:
        run(f'ffmpeg -loglevel error -y ' + " ".join(f'-i "{f}"' for f in frames) + f' -filter_complex "' + "".join(f"[{i}:v]" for i in range(len(frames))) + f'xstack=inputs={len(frames)}:layout=' + "|".join(f"{(i%9)*260}_{(i//9)}*h0" .replace("*h0", "") for i in range(len(frames))) + '" "' + out + '/rows.jpg"')
        # 简单拼法（xstack 布局复杂时退回 PIL）
        try:
            from PIL import Image
            ims = [Image.open(f) for f in frames]; w, h = ims[0].size; cols = 9
            c = Image.new("RGB", (w * cols, h * ((len(ims) + cols - 1) // cols)))
            for i, im in enumerate(ims): c.paste(im, ((i % cols) * w, (i // cols) * h))
            c.save(f"{out}/rows.jpg", quality=85)
        except Exception as e:
            print("rows.jpg 拼图失败：", e)
        print(f"每行三帧（开头/中间/结尾，一行 3 个格子）：{out}/rows.jpg")
    full = [i for i, (no, a, b, shot) in enumerate(segs) if "全身" in shot]
    if full and vals:
        fv = [x for i, (no, a, b, shot) in enumerate(segs) if "全身" in shot for j, x in enumerate(vals) if float(a) <= j < float(b)]
        ov = [x for i, (no, a, b, shot) in enumerate(segs) if "全身" not in shot for j, x in enumerate(vals) if float(a) <= j < float(b)]
        if fv and ov: print(f"全身段平均音量 {sum(fv)/len(fv):.0f}dB，其他段 {sum(ov)/len(ov):.0f}dB，差 {sum(ov)/len(ov)-sum(fv)/len(fv):.0f}dB（≥4dB 说明声音跟着镜头变）")
