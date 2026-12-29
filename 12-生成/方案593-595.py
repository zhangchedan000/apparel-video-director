# 三色圆领羊羔绒内里卫衣：593/594 一镜到底，595 分段硬切单场景（用户 12-29 发）；公用部分读 方案551-553.py
import os
HERE=os.path.dirname(os.path.abspath(__file__)); __file__=os.path.join(HERE,"方案593-595.py")
exec(open(os.path.join(HERE,"方案551-553.py"),encoding="utf-8").read().split("A=build(")[0])
unverified("卫衣单手斜着掀起下摆、掀着按绒（593–595，照用户 12-29 模特图）")
def LIFT(t): return f"模特用镜头左边那只手抓住镜头左边的下摆罗纹边，斜着往上掀到胸口下面，翻开的那一面是一整片{F}，正对着镜头，{t}T恤盖住肚子"
PRESS=f"下摆还斜着掀着，模特镜头右边那只手的手掌按进{F}里，按下去陷进去，抓两下"
def sw(p,c,front,h=None):
    p=p.replace("@=黑色卫衣正面",front).replace("外面穿黑色圆领卫衣；",f"外面穿{c}款圆领卫衣；")
    p=p.replace("产品：黑色圆领卫衣：套头款，纯黑色面料，",(f"产品：圆领卫衣，{c}和{h}两件款式完全一样：" if h else f"产品：{c}圆领卫衣：")+"套头款，素面，").replace("都是黑色罗纹收口","都是同色罗纹收口")
    return p.replace("长袖T恤、黑色圆领卫衣、",f"长袖T恤、{c}圆领卫衣、").replace("卫衣外面全程是黑色，",f"模特身上的卫衣外面全程是{c}，").replace("卫衣正面是纯黑色。",f"卫衣正面是一整片素面{c}。")
A=sw(build("方案593-雪后篮球场-掀下摆露绒开头-灰色羊羔绒内里卫衣-15秒","冬天晴朗的白天，雪后的社区篮球场，红蓝色地面，后面立着黄色篮球架，场边有残雪和脚印；","四十岁左右的美国男人，声音爽朗",[
 row(1,M,"手持，轻轻晃",f"模特穿着长裤和运动鞋。{LIFT('黑色')}；{FACE}。视觉中心是掀开的{F}","羊羔绒内里","Looks like a basic gray sweatshirt, until you see the inside"),
 row(2,"中近景，头顶到腰","手持，往前走近",f"{PRESS}；{FACE}。视觉中心是{F}","绒厚","that's thick sherpa, soft enough to sink your hand in"),
 row(3,"中近景，头顶到腰","手持，轻轻晃",f"{DOWNH}；{NECK}；{FACE}。视觉中心是领口的{F}","领口露绒","and it goes all the way up to the collar"),
 row(4,M,"手持，往后退一步",f"{PINCH.replace('黑色','灰色')}；{FACE}。视觉中心是胸口的面料","素面百搭","outside stays smooth and simple, so it goes with anything"),
 row(5,"全身","手持，往后退两步",f"{SIDE}；{TALK}。视觉中心是模特身上的卫衣","版型","no bulk, just a clean easy fit"),
 row(6,"全身","手持，轻轻晃",f"{TALK}，{END}","下单","Skip the heavy coat, grab this one right here."),
],"黑色","深蓝色牛仔长裤","白色运动鞋"),"灰色","@=灰色卫衣正面")
B=sw(build("方案594-山间木屋门廊-拉领口露绒开头-藏蓝色羊羔绒内里卫衣-15秒","冬天晴朗的白天，山间木屋的门廊，后面是一扇黄色木门，旁边整齐码着木柴，柴堆边放着一双红色雨靴，木地板上有残雪和脚印；","五十岁左右的美国男人，声音低沉有劲",[
 row(1,"中近景，头顶到腰","手持，轻轻晃",f"模特穿着长裤和靴子。{NECK}；{FACE}。视觉中心是领口的{F}","领口露绒","Peek inside this collar, there's thick soft sherpa in there"),
 row(2,M,"手持，往后退一步",f"{LIFT('酒红色')}；{FACE}。视觉中心是掀开的{F}","羊羔绒内里","lift it up, and it's the whole inside of the body"),
 row(3,"中近景，头顶到腰","手持，往前走近",f"{PRESS}；{FACE}。视觉中心是{F}","绒厚","press it down, feel how warm that gets"),
 row(4,"中近景，头顶到腰","手持，轻轻晃",f"{DOWNH}；{CUFF}；{FACE}。视觉中心是罗纹袖口","罗纹袖口","ribbed cuffs sit snug, so the cold stays out"),
 row(5,"全身","手持，往后退两步",f"{SIDE}；{TALK}。视觉中心是模特身上的卫衣","版型","and it still looks neat, not puffy at all"),
 row(6,"全身","手持，轻轻晃",f"{TALK}，{END}","下单","Chopping wood or just staying in, get yours, link's below."),
],"酒红色","浅蓝色牛仔长裤","棕色工装靴"),"藏蓝色","@=藏蓝色卫衣正面")
W="模特穿着黑色卫衣和黑色工装长裤，"
H="双手举着衣架上的灰色款放在胸前，正面朝着镜头"
C=sw(build("方案595-糖果店-按绒特写开头-黑色羊羔绒内里卫衣-15秒","冬天的白天，糖果店里面，木架上整齐摆满红、黄、蓝、绿色的糖果罐，前面一张白色柜台，地砖上有几个脚印；","三十五岁左右的美国男人，声音爽快有劲",[
 hrow(1,"0-2秒","特写，掀起的下摆",f"视觉中心是{F}。模特穿着长裤和靴子，身上卫衣的下摆往上掀开着，翻开那一面朝着镜头，下面是墨绿色T恤；模特一只手手掌按进{F}里，按下去陷进去，松手又鼓回来","绒厚","Feel that? It's sherpa, and it's so thick"),
 hrow(2,"2-4.5秒",M,f"{W}{LIFT('墨绿色')[2:]}；{EYE}。视觉中心是掀开的{F}","羊羔绒内里","lift it up, the whole body's lined with it"),
 hrow(3,"4.5-6.5秒",M,f"{W}下摆已经放回去；{H}；{EYE}。视觉中心是手里的灰色款","多色","I'm in black, and here's the gray"),
 hrow(4,"6.5-8秒","特写，领口",f"视觉中心是领口。{NECK}","领口露绒","you can see it right at the collar"),
 hrow(5,"8-9.5秒","特写，下摆","视觉中心是罗纹下摆。卫衣下摆贴在胯部，黑色罗纹清楚","罗纹下摆","ribbed hem keeps the heat in"),
 hrow(6,"9.5-12秒","全身",f"{W}{SIDE[2:]}；{EYE}。视觉中心是模特身上的卫衣","版型","soft inside, and sharp enough to go out"),
 hrow(7,"12-15秒",M,f"{W}{H}；{EYE}，说完笑着点一下头，视频结束。视觉中心是手里的灰色款","多色下单","Gray, navy or black, tap below and pick yours today."),
],"墨绿色","黑色工装长裤","黑色马丁靴",hard=True,extra="灰色款只在模特手里的衣架上；"),"黑色","@=黑色卫衣正面；@=灰色卫衣正面",h="灰色")
os.makedirs("/tmp/out",exist_ok=True)
for n,x in ((593,A),(594,B),(595,C)): open(f"/tmp/out/{n}.txt","w",encoding="utf-8").write(x+"\n"); print(n,len(x))
