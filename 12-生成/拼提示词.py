#!/usr/bin/env python3
"""从工程文件里读锁死层句子拼提示词（12-10 唯一做法，锁死层一个字不手打）。
读：02-模板/固定句.md（表格行、穿着8a、长毛质感句、约束通用句）、02-模板/底座模板.md（景别句）、
    04-动作库/已验证动作句.md（镜头方向版）、03-产品卡/（产品段、约束专属句）。
每次调用都会记进 SOURCES，最后打印来源表。"""
import re, os
BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SOURCES = []
def _read(p): return open(os.path.join(BASE, p), encoding="utf-8").read()
def _src(kind, name): SOURCES.append(f"{kind}：{name}")
FIX = _read("02-模板/固定句.md"); TPL = _read("02-模板/底座模板.md")
def fixed(no, **fill):
    m = re.search(r"^\| %s \| [^|]+\| (.+?) \|$" % re.escape(no), FIX, re.M)
    s = m.group(1).strip()
    for k, v in fill.items(): s = s.replace("[" + k + "]", v)
    _src("固定句", no); return s
def block(title):
    i = FIX.index(title); m = re.search(r"```\n(.+?)\n```", FIX[i:], re.S)
    _src("固定句", title); return m.group(1).strip()
def framing(name, **fill):
    m = re.search(r"^\| %s \| \"(.+?)\" \|" % re.escape(name), TPL, re.M)
    s = m.group(1)
    for k, v in fill.items(): s = s.replace("[" + k + "]", v)
    _src("底座模板景别", name); return s
VER = _read("04-动作库/已验证动作句.md")
_v = VER[VER.index("## 已验证动作句——镜头方向版"):VER.index("## 原始已验证句")]
def action(name, **fill):
    m = re.search(r"^\| %s \| (.+?) \|$" % re.escape(name), _v, re.M)
    s = m.group(1).strip()
    for k, v in fill.items(): s = s.replace("[" + k + "]", v)
    _src("已验证动作句", name); return s
def card(card_file, section, color):
    t = _read("03-产品卡/" + card_file)
    m = re.search(r"## %s[^\n]*\n```\n(.+?)\n```" % re.escape(section), t, re.S)
    _src("产品卡", card_file + " " + section); return m.group(1).strip().replace("X色", color)
def wear(inner_color, jacket, pants, shoe):
    s = fixed("8a").replace("[墨绿 / 酒红 / 芥末黄]", inner_color).replace("[X色款外套，帽子……，拉链……]", jacket)
    return s.replace("[深靛蓝色直筒长牛仔裤]", pants).replace("[深棕色皮质系带工装靴]", shoe).replace("[鞋]", shoe)
def unverified(desc): SOURCES.append("【未验证·我写的】" + desc)
def report():
    out = "来源表：\n" + "\n".join("- " + x for x in SOURCES); SOURCES.clear(); return out

def say(line):
    """12-10 框架：台词写进镜头里。"""
    return "他对着镜头说：{" + line + "}"
