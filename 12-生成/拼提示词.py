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
# 12-31 16:57 用户：用的是数字人，所有方案声音只用一种，不然出戏（取爆款 458 的声音）
# 2027-01-01 13:18 用户：三条同一个数字人，音色尽量一样 → 音高、音色、口音写死，整行声音一字不差
HOST="四十岁左右的美国男人，中低音，音色厚实，声音沉稳，标准美式口音"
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

def lock_wear(prompt):
    """12-26 15:35 用户：整条视频从头到尾必须是同一套穿搭。约束写明整套；分段硬切时，每个露脸镜头再写一次卫衣（和裤子）颜色。"""
    ml = next(l for l in prompt.split("\n") if l.startswith("模特："))
    top = re.search(r"宽松的(.+?)长袖圆领卫衣", ml).group(1)
    shoe = re.search(r"脚上穿(.+?)。", ml).group(1)
    is_pants = "下身先穿" in ml
    pants = re.search(r"外面穿(.+?裤)，裤腿" if is_pants else r"下身穿(.+?裤)，裤腿", ml).group(1)
    suit = f"{top}圆领卫衣、{pants}、{shoe}"
    prompt = prompt.replace("全片只有模特一个人，长相不变；", f"全片只有模特一个人，长相不变；每个镜头里模特穿的都是同一套：{suit}，从第一个镜头到最后一个镜头颜色和款式不变；", 1)
    # 12-26 15:39 用户：分镜不能冲突。后面会变的状态，模特行只写“一开始”
    new = ml
    if re.search(r"往上拉到(胸口|下巴|领口)|往下拉到下摆底端", prompt):
        new = re.sub(r"，拉链(敞开|拉在领口|拉在胸口)", r"，拉链一开始\1", new)
    if "戴到头上" in prompt: new = new.replace("，帽子搭在背后", "，帽子一开始搭在背后")
    if "裤脚已经翻开到小腿中间" in prompt: new = re.sub(r"，束脚口收在(靴口|鞋口)上面", "", new)
    prompt = prompt.replace(ml, new, 1)
    if "全片分段硬切" not in prompt: return prompt
    out = []
    for l in prompt.split("\n"):
        c = l.split(" | ")
        if re.match(r"\| \d+ \|", l) and len(c) >= 7 and ("对着镜头说话" in c[4]):
            low = not is_pants and "到腰" not in c[3]
            first = re.match(r"模特穿着([^，。；]*?长裤和[^，。；]*?(?:靴子|运动鞋))", c[4])
            if first:  # 第一段原来就写了裤子和鞋，只补颜色
                old = first.group(1); new = old if is_pants else old.replace("长裤", pants, 1)
                c[4] = f"模特穿着{top}卫衣、{new}" + c[4][first.end():]
            else:
                c[4] = f"模特穿着{top}卫衣" + (f"和{pants}" if low else "") + "，" + c[4]
            l = " | ".join(c)
        out.append(l)
    return "\n".join(out)


# 2027-01-02 15:30 用户：红色内袋要约束好，只有衣服的一侧有（CLAW）。正面写法，产品段和约束都写死
def one_red_pocket(p):
    for a, b in (("镜头右边那片前襟翻开那一面有一条竖着的红色拉链暗袋；",
                  "红色拉链暗袋整件只有一条，竖着，在镜头右边那片前襟翻开那一面；"),
                 ("红色暗袋在镜头右边那片前襟翻开那一面，拉链一直拉着；",
                  "红色暗袋整件只有一条，一直在镜头右边那片前襟翻开那一面，拉链一直拉着；镜头左边那片翻开那一面从上到下全是黑棕竖条短绒毛；")):
        assert p.count(a) == 1, a
        p = p.replace(a, b)
    return p
