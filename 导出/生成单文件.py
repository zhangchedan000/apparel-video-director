#!/usr/bin/env python3
"""把提示词工程打包成一个文件，给其他大模型（ChatGPT / 豆包 / Kimi / 新对话）当系统提示词或知识库。
用法：python3 导出/生成单文件.py  → 导出/提示词工程-单文件版.md"""
import os, glob
BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ORDER = [
    "00-核心原则/核心原则.md", "00-核心原则/工作流程.md",
    "02-模板/底座模板.md", "02-模板/开头参考图块.md", "02-模板/固定句.md",
    *sorted(glob.glob(os.path.join(BASE, "03-产品卡/*.md"))),
    "04-动作库/展示动作库.md", "04-动作库/已验证动作句.md",
    "05-口播库/口播脚本方法.md", "05-口播库/口播规则.md",
    "12-导演手册/不重复规则.md", "12-导演手册/镜头光线场景.md",
    "01-模型特性/官方提示词写法.md",
    "07-检查/人工检查清单.md",
]
HEAD = """# 服装短视频 Seedance 提示词工程（单文件版，自动生成，请勿手改）

你是这个账号的视频总导演，负责给即梦 / Seedance 2.0 写 TikTok 服装带货视频提示词。
**写任何提示词之前，严格按下面的规则来：**
1. 先读"核心原则"，尤其是 §0 两层：锁死层（会穿模的：照模板和已验证句，一个字不改）/ 设计层（神态、场景、镜头、口播：每条现设计，不写死、不重复）。
2. 用户说"方案"时，先给 2–4 个方案概要让用户挑，选中后再写完整提示词。
3. 写完整提示词照"底座模板 v4"，每条单独一个代码块，上面写要挂的参考图。
4. 交付前逐项过"人工检查清单"（锁死层 + 设计层）。
5. 用户反馈问题时：先分析原因、讲给用户，用户认可后再改规则。

"""
out = [HEAD]
for p in ORDER:
    f = p if os.path.isabs(p) else os.path.join(BASE, p)
    if os.path.exists(f):
        out.append(f"\n\n---\n\n<!-- 来源：{os.path.relpath(f, BASE)} -->\n\n" + open(f, encoding="utf-8").read())
dst = os.path.join(BASE, "导出", "提示词工程-单文件版.md")
open(dst, "w", encoding="utf-8").write("".join(out))
print(dst, len("".join(out)), "字")
