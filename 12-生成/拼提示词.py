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

def say(line, wide=False):
    """12-10 框架：台词写进镜头里。中景 / 全身（wide=True）用开口句，不然会变画外音（12-10 20:22）。"""
    if wide: return fixed("开口说") + "{" + line + "}"
    return "对着镜头说：{" + line + "}"

# ===== 12-10 17:25 融合优化 =====
def refs(color, lining=True):
    """参考图写明各自管什么（官方：没分配任务的参考图会把不想要的特征搬进来；364 平铺图格纹画到胸前）。"""
    m = re.search(r"^参考图：(.+)$", TPL, re.M); s = "参考图：" + m.group(1).replace("X色", color)
    if not lining: s = re.sub(r"；@=内里[^；]*$", "", s)
    _src("底座模板", "参考图分工"); return s
def lining(card_file):
    """内里只在翻前襟的镜头里写（方案39/50：产品段写内里，卫衣会变成内里）。"""
    t = _read("03-产品卡/" + card_file)
    m = re.search(r"## 翻前襟时的内里写法[^\n]*\n```\n(.+?)\n```", t, re.S)
    _src("产品卡", card_file + " 翻前襟内里"); return m.group(1).strip()
CN = "一二三四五六七八九十"
def shot(n):
    """镜头标签，不写秒数（官方：精确时长不可靠；时长靠台词长短分）。"""
    return "镜头" + CN[n - 1] + "："

def who(sentence):
    """12-10 20:22：动作句前写明是模特做的（已验证句一个字不改，只在前面加主语）。"""
    if sentence.startswith("镜头"): return "模特用" + sentence
    if sentence.startswith(("双手", "两只手")): return "模特" + sentence
    return sentence
