#!/usr/bin/env python3
"""回归测试：每条翻车提示词，检查脚本都必须报出当时的问题。
用法：python3 07-检查/回归测试.py
新的翻车：把提示词存进 08-测试记录/回归样本/，在下面 CASES 里加一行（文件名 → 必须出现的关键词）。"""
import subprocess, sys, os
BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CASES = {
    "344-雪地松林.txt": ["毛衣", "神态", "侧光"],
    "345-户外用品店.txt": ["胸口到胯部", "只露出脸", "毛衣", "神态"],
    "346-平铺到上身.txt": ["解说腔", "折扣", "两边前襟", "拉链敞开", "运镜句", "推近", "没有人脸", "质感", "结束状态"],
    "351-滑雪场.txt": ["红色暗袋", "头顶到胸口", "视觉中心写成了画面正中间", "比例", "幅度"],
    "354-全局视觉中心版.txt": ["没有开口", "道具里不写手机", "复述动作", "没写放下", "手边", "特写 / 近景没写外套拉链状态"],
    "356-冰场.txt": ["帽子状态", "对着镜头说话", "起始状态", "空着", "只有一个拉链头", "先戴帽子"],
    "334-T1第一版.txt": ["镜头跟着", "推 / 拉镜头"],
    "331-铲雪剧情开头-复原.txt": ["剧情开头", "铲雪", "折扣", "阴天"],
    "357-圣诞树集市.txt": ["不穿短裤", "脚下各留", "裤子和鞋", "腿脚动作", "立正", "打架"],
    "358-彩色木屋街.txt": ["不穿短裤", "脚下各留", "裤子和鞋", "腿脚动作", "立正"],
    "359-雪地栅栏.txt": ["不穿短裤", "脚下各留", "裤子和鞋", "腿脚动作", "立正"],
    "360-冰湖冰钓小屋.txt": ["麦克风", "布面平整", "前襟不再翻开", "暗袋状态", "否定句“不碰", "撑开前襟写到哪里停", "产品段写了内里", "里面穿"],
    "361-红色皮卡-v5.txt": ["切回", "撑开两边前襟", "麦克风", "句子"],
    "363-独木舟架.txt": ["一根手指顺着拉链划", "哪几根手指", "没照抄", "左右", "全片只有模特一个人在说话", "产品段写了内里", "里面穿", "各自管什么"],
    "376-377-一整块口播.txt": ["台词没写进每一段"],
    "364-橙色帐篷.txt": ["一根手指顺着拉链划", "没照抄", "全片只有模特一个人在说话", "产品段写了内里", "各自管什么"],
}
fail = 0
for f, keys in CASES.items():
    out = subprocess.run([sys.executable, os.path.join(BASE, "07-检查/check_prompt.py"), os.path.join(BASE, "08-测试记录/回归样本", f)], capture_output=True, text=True).stdout
    miss = [k for k in keys if k and k not in out]
    print(("✅ " if not miss else "❌ ") + f + ("" if not miss else "  没拦住：" + "、".join(miss)))
    fail += bool(miss)
# 12-10 17:31：顺带查现行文件里有没有作废的旧写法
r = subprocess.run([sys.executable, os.path.join(BASE, "07-检查/冲突排查.py")], capture_output=True, text=True)
print(r.stdout.strip().splitlines()[-1] if r.stdout.strip() else "")
fail += r.returncode != 0
sys.exit(1 if fail else 0)
