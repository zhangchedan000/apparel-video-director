#!/usr/bin/env python3
"""冲突排查：作废的旧写法不能留在现行文件里（12-10 17:31 用户：流程不能错，不再用老的记忆）。
用法：python3 07-检查/冲突排查.py   有残留就列出来并退出 1。
每次作废一个写法，就把它加进 RETIRED（旧写法 → 现在的写法 / 原因）。
标了“作废 / 以前 / 原来 / 17:25 / 方案50 / 不写”的行是历史记录，不算。"""
import os, re, sys
BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ACTIVE = ["SKILL.md", "00-核心原则", "02-模板", "03-产品卡", "04-动作库", "05-口播库", "07-检查/人工检查清单.md", "12-生成/拼提示词.py"]
RETIRED = {
    r"上身里面穿": "穿着写“他上身穿一件X卫衣，卫衣外面套着X款外套”（方案50、364、20:18）",
    r"外套里面从领口": "写“两片前襟翻过来的那一面，从领口到下摆……”",
    r"前襟里面是": "写“前襟翻过来的那一面是……”",
    r"1\.2 ?倍速": "产品动作慢一点、稳一点、一次做到位（12-10 17:25）",
    r"干脆利落": "同上",
    r"参考图：@=人物；": "参考图每张写“只管什么”",
    r"领夹麦克风": "声音段只写“主播身上戴着隐藏式麦克风”（360、用户 12-11 20:19）",
    r"从里到外，全片完全一样": "穿着段不加这句；每件衣服从“他”开始写（12-10 20:18）",
    r"长相和身材": "人物图只管“脸和发型”（人物图光着上身）",
    r"比画面中心稍微靠上": "视觉中心写“正在展示的部位放在画面从上往下五分之二的高度、左右居中”（12-11 00:13）",
    r"稳定器": "运镜要手持感（用户 12-11 13:24：平稳推进也生硬）",
    r"慢一点、稳一点": "节奏要快：动作流畅利落，没有慢动作（12-11 19:35）",
    r"切回": "结尾不写切回（361/363/364）",
}
HIST = re.compile(r"不加|用户：|作废|以前|原来|17:25|方案50|不写|没写|去掉|改掉|改成|→|替换|禁|检查|❌|报错|回归|”（|\"（")
bad = 0
for a in ACTIVE:
    p = os.path.join(BASE, a)
    files = [p] if os.path.isfile(p) else [os.path.join(r, f) for r, _, fs in os.walk(p) for f in fs if f.endswith((".md", ".py"))]
    for f in files:
        dead = False  # 标题带“作废”的整节都是历史记录
        for i, l in enumerate(open(f, encoding="utf-8"), 1):
            if l.startswith("#"): dead = "作废" in l
            if dead: continue
            for pat, why in RETIRED.items():
                if re.search(pat, l, re.M) and not HIST.search(l):
                    bad += 1; print(f"❌ {os.path.relpath(f, BASE)}:{i}  旧写法「{pat}」→ {why}\n     {l.strip()[:90]}")
print("✅ 现行文件里没有作废写法" if not bad else f"共 {bad} 处残留")
sys.exit(1 if bad else 0)
