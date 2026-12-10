import sys, os; sys.path.insert(0, os.path.dirname(__file__))
from 拼提示词 import *
from 拼提示词 import _read
# 12-10 20:48 简约版样稿（只用来验证长度和检查，不发给用户）
def c(sec): 
    t=_read("03-产品卡/CLAW毛里外套.md"); m=re.search(r"## %s[^\n]*\n```\n(.+?)\n```"%sec,t,re.S); return m.group(1).strip()
SHOE="深棕色皮靴"; PANTS="深靛蓝色长牛仔裤"
P = "\n".join([
"方案样稿-雪地红色邮筒-黑色款毛里外套-15秒",
fixed("S参考图").replace("X色款","黑色款"),
"模特：就是模特参考图里的这个男人，长相不变。",
fixed("S节奏"),
"场景：严冬晴天的上午，白雪地上一排白色木栅栏和一个亮红色邮筒，阳光照在模特正面。" + fixed("S画面"),
"模特神态：模特表情放松，眼睛看着镜头，说话时轻轻点头，带着笑意。",
fixed("S穿着").replace("[颜色]","酒红色").replace("[外套]","黑色款外套，拉链一开始敞开，帽子搭在背后").replace("[裤子]",PANTS).replace("[鞋]",SHOE),
c("简约产品段"),
"",
f"0-5秒：镜头推近到模特的胸口到腰，模特穿着{PANTS}和{SHOE}。" + who(action("CLAW 翻前襟")) + "；" + who(action("CLAW 翻左边前襟（未验证 12-10，照 CLAW 翻前襟镜像）")) + "。",
f"5-8秒：镜头拉回到模特的上半身。" + who(action("拉上外套").replace("[胸口 / 下巴]","胸口")).replace("拉链头在下摆底端。镜头","拉链头在下摆底端。模特用镜头") + "；模特轻轻点一下头，对着镜头说：{Zip it up and it looks clean and simple.}",
f"8-11.5秒：镜头拉回到全身。模特往前迈一步，穿着{SHOE}的脚踩在雪地上，模特脸朝镜头，张嘴说：{{Light, warm, and it stops right at the hip.}}",
"11.5-15秒：模特对着镜头说：{Grab yours from the orange cart before the cold hits.}说完点一下头的那一刻，视频结束。",
"",
fixed("S声音"),
"",
block("## S约束").replace("[状态]","拉链5秒以后拉到胸口停住，以后一直停在胸口；帽子一直搭在背后；").replace("[产品]", c("简约约束")).replace("[产品自带的字]","外套胸口的Logo"),
])
open("/tmp/out/slim.txt","w",encoding="utf-8").write(P+"\n"); print(len(P))
