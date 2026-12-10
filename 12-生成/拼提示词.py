#!/usr/bin/env python3
"""从工程文件里读锁死层句子拼提示词：固定句、已验证动作句（镜头方向版）、产品卡。
设计层（场景、神态、镜头安排、口播）在每条方案的 spec 里写。用法见 方案363v2.py。"""
import re, os
BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def _read(p): return open(os.path.join(BASE, p), encoding="utf-8").read()
FIX = _read("02-模板/固定句.md")
def fixed(no):
    m = re.search(r"^\| %s \| [^|]+\| (.+?) \|$" % re.escape(no), FIX, re.M)
    return m.group(1).strip()
VER = _read("04-动作库/已验证动作句.md")
_v = VER[VER.index("## 已验证动作句——镜头方向版"):VER.index("## 原始已验证句")]
def action(name, **fill):
    m = re.search(r"^\| %s \| (.+?) \|$" % re.escape(name), _v, re.M)
    s = m.group(1).strip()
    for k, v in fill.items(): s = s.replace("[" + k + "]", v)
    return s
def card_product(card, color):
    t = _read("03-产品卡/" + card)
    m = re.search(r"## 产品段（照抄）\n```\n(.+?)\n```", t, re.S)
    return m.group(1).replace("X色", color)
