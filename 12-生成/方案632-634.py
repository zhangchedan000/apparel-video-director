# 几何暗纹连帽加绒外套（新款首批）：632/633 一镜到底，634 分段硬切单场景（用户 12-31 发）；声音统一 HOST；公用部分读 方案512-514.py
import os
HERE=os.path.dirname(os.path.abspath(__file__)); __file__=os.path.join(HERE,"方案632-634.py")
exec(open(os.path.join(HERE,"方案512-514.py"),encoding="utf-8").read().split("A=build(")[0].replace('F="米色短绒"','F="米黄色长绒"'))
HOOD=action("戴帽子")
unverified("双手撑开帽口露帽里绒；双手插前面斜口口袋")
def prod(name): return f"产品：{name}：深棕色哑光面料，全身有一层颜色浅一点的几何碎纹，由三角形和细线组成，颜色很淡；帽子连在衣服上，脸两边各一根黑色帽绳，绳头是银色金属；前面一条拉链，拉链只有一个黑色拉链头；肚子前面左右各一个斜口大口袋；袖口和下摆是深棕色罗纹收口；长度到胯部；帽子里面和两片前襟翻开那一面都是一整片{F}，又密又软。"
def fin(p): return p.replace("外面穿棕色款","外面穿深棕色款").replace("外套全程是棕色","外套全程是深棕色").replace("全片出现的字只有拉链挂片和口袋拉链布带上的字。","画面干净，外套上的几何碎纹颜色很淡，位置和参考图一样。").replace("两片前襟翻过来的那一面全部是","帽子里面和两片前襟翻过来的那一面全部是")
RIM=f"模特双手各捏住帽口一边的边缘，往两边撑开，帽子里面一整片{F}朝着镜头"
PK="模特双手从两侧插进前面的两个斜口大口袋里，停一下"
OH=f"{O}，帽子戴着"; ZH="外套拉链拉在胸口，帽子戴着"
N="深棕色连帽加绒外套"; REF="@=棕色外套正面"
HK="帽子戴上以后一直戴着；"
A=build("方案632-雪后小镇黄色校车-翻前襟按绒开头-棕色几何纹加绒外套-15秒","棕色",REF,"冬天晴朗的白天，雪后的小镇街边，后面停着一辆黄色校车，旁边是一排红色和蓝色的木房子，人行道上有残雪和脚印；",N,HOST,[
 row(1,"中景","手持，轻轻晃",f"模特穿着长裤和靴子，{O}。{R}；{FACE}","绒厚","Feel how deep this is, my fingers just disappear in here"),
 row(2,"中景","手持，轻轻晃",f"{O}。{L}；{FACE}","两边都有绒","and this side's the same, long fluffy fleece"),
 row(3,M,"手持，往后退一步",f"{O}。{HOOD}；{FACE}。视觉中心是戴好的帽子","帽子加绒","the hood's lined too, so your ears stay warm"),
 row(4,M,"手持，轻轻晃",f"{OH}。{PK}；{FACE}。视觉中心是前面的口袋","大口袋","and two big front pockets for when your hands get cold"),
 row(5,M,"手持，轻轻晃",f"帽子戴着，{ZIP}；{FACE}。视觉中心是拉好的外套","拉上保暖","zip it up, and all that warmth stays in"),
 row(6,"全身","手持，往后退两步",f"{ZH}。{TALK}，{END}","下单","Cold mornings on the school run? Grab this one below."),
],"黑色","深蓝色牛仔长裤","棕色工装靴",ZUP+HK)
B=build("方案633-雪后湖边彩色小木屋-撑开帽口露绒开头-棕色几何纹加绒外套-15秒","棕色",REF,"冬天晴朗的白天，雪后的湖边，后面是一排红、黄、蓝色的小木屋，旁边一条木栈道，栈道上有残雪和脚印；",N,HOST,[
 row(1,"中近景，头顶到胸口","手持，轻轻晃",f"模特穿着长裤和靴子，{O}，帽子搭在背后。{RIM}；{FACE}。视觉中心是帽子里的绒","帽子加绒","Most hoods are just thin fabric, this one's full of fleece"),
 row(2,M,"手持，往后退一步",f"{O}。{HOOD}；{FACE}。视觉中心是戴好的帽子","帽子保暖","put it on, and it's soft all around your head"),
 row(3,"中景","手持，往前走近",f"{OH}。{OPEN}；{FACE}。视觉中心是两边的{F}","整片加绒","open it up, same thick fleece on both sides"),
 row(4,M,"手持，轻轻晃",f"帽子戴着，{ZIP}；{FACE}。视觉中心是拉好的外套","拉上保暖","zip it up, and you're good to go all day"),
 row(5,"全身","手持，往后退两步",f"{ZH}。{SIDE}；{TALK}。视觉中心是外套上的几何碎纹","几何碎纹","and this pattern looks sharp, not your plain old hoodie"),
 row(6,"全身","手持，轻轻晃",f"{ZH}。{TALK}，{END}","下单","Cold days by the lake? Get yours, link's below."),
],"酒红色","黑色工装长裤","黑色马丁靴",ZUP+HK)
S="场景一"
C=build("方案634-唱片店-按绒特写开头-棕色几何纹加绒外套-15秒","棕色",REF,[
 "场景一：冬天的白天，唱片店里面，木板墙上整齐挂满红、黄、蓝、绿色的纯色唱片封套，旁边一排木头唱片架，木地板上有磨痕；"+LIGHT,CUT.replace("全片分段硬切，","全片分段硬切，都在同一个地方拍，")],N,HOST,[
 hrow(1,"0-2秒",S,"特写，翻开的前襟",f"视觉中心是{F}。模特穿着长裤和靴子，{O}，镜头左边那片前襟翻开着，翻开那一面朝着镜头；模特一只手手掌平平地按进{F}里，按下去陷进去，松手又鼓回来","绒厚","Look how this fleece bounces right back up"),
 hrow(2,"2-4秒",S,M,f"{O}。{OPEN}；{FACE}。视觉中心是两边的{F}","整片加绒","it's long, it's soft, and it's on both sides"),
 hrow(3,"4-6秒",S,"特写，胸口",f"视觉中心是几何碎纹。{O}。镜头左边胸口的深棕色面料在画面中间，浅色的三角形和细线清楚，黑色帽绳垂在旁边","几何碎纹","outside, you get this cool geometric print"),
 hrow(4,"6-8秒",S,"中近景，头顶到胸口",f"{O}，帽子搭在背后。{RIM}；{FACE}。视觉中心是帽子里的绒","帽子加绒","the hood's lined with fleece as well"),
 hrow(5,"8-10秒",S,M,f"{O}。{PK}；{FACE}。视觉中心是前面的口袋","大口袋","deep pockets right up front for your hands"),
 hrow(6,"10-12秒",S,"全身",f"{O}，帽子搭在背后。{SIDE}；{TALK}。视觉中心是模特身上的外套","上身效果","throw it on with jeans, done"),
 hrow(7,"12-15秒",S,"全身",f"{O}，帽子搭在背后。{TALK}，{END}","下单","Warm inside and good looking outside, tap below and get yours."),
],"墨绿色","深灰色牛仔长裤","棕色徒步靴","外套前面的拉链一直完全敞开，整条前拉链只有一个拉链头，停在下摆底端；",hold="棕色").replace("棕色款只在模特手里的衣架上，拉链拉着；","")
def single(p): return p.replace("场景一：","场景：").replace("| 序号 | 时间 | 场景 |","| 序号 | 时间 |").replace("秒 | 场景一 |","秒 |")
os.makedirs("/tmp/out",exist_ok=True)
for n,x in ((632,A),(633,B),(634,C)):
    x=fin(x); x=x.replace(TALK,"模特眼睛看着镜头；"+FACE) if n==634 else x
    x=lock_wear(x).replace("头顶到胸口 | 模特穿着墨绿色卫衣和深灰色牛仔长裤，","头顶到胸口 | 模特穿着墨绿色卫衣，"); x=single(x) if n==634 else x
    open(f"/tmp/out/{n}.txt","w",encoding="utf-8").write(x+"\n"); print(n,len(x))
