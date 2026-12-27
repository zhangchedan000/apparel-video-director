# 四色连帽加绒外套：569/570 一镜到底，571 分段硬切单场景（用户 12-27 发）；公用部分读 方案512-514.py
import os
HERE=os.path.dirname(os.path.abspath(__file__)); __file__=os.path.join(HERE,"方案569-571.py")
exec(open(os.path.join(HERE,"方案512-514.py"),encoding="utf-8").read().split("A=build(")[0])
HOOD=action("戴帽子")
A=build("方案569-雪后草地热气球-翻前襟按绒开头-灰色连帽加绒外套-15秒","灰色","@=灰色外套正面","冬天晴朗的白天，雪后的草地上，后面停着一个红黄蓝条纹的热气球，下面连着藤编吊篮，草地上有残雪和脚印；","灰色连帽加绒外套","四十岁左右的美国男人，声音爽朗",[
 row(1,"中景","手持，轻轻晃",f"模特穿着长裤和靴子，{O}。{R}；{FACE}。视觉中心是{F}","绒厚","Look how far my hand sinks into this thick fleece"),
 row(2,"中景","手持，往前走近",f"{O}。{L}；{FACE}","两边都有绒","other side's the same, soft from top to bottom"),
 row(3,M,"手持，往后退一步",f"{ZIP}；{FACE}。视觉中心是拉好的外套","拉上挡风","zip it up and the cold air stays out"),
 row(4,M,"手持，轻轻晃",f"{UPD}。模特用食指依次点一下两侧腰部的两个拉链口袋，口袋拉链都拉着；{FACE}。视觉中心是腰部拉链口袋","拉链口袋","zip pockets on both sides keep your phone safe"),
 row(5,"全身","手持，往后退两步",f"{UPD}。{SIDE}；{TALK}。视觉中心是模特身上的外套","版型","sits right at the hip, nothing bulky about it"),
 row(6,"全身","手持，轻轻晃",f"{UPD}。{TALK}，{END}","下单","If you're out early on cold mornings, grab this one below."),
],"藏蓝色","深蓝色牛仔长裤","黑色马丁靴",ZUP)
B=build("方案570-小镇路边橙色铲雪车-一拉到底露绒开头-蓝色连帽加绒外套-15秒","蓝色","@=蓝色外套正面","冬天晴朗的白天，小镇的路边，后面停着一辆橙色铲雪车，旁边是红砖房子和黄色消防栓，路边堆着雪，地上有车辙；","蓝色连帽加绒外套","五十岁左右的美国男人，声音低沉有劲",[
 row(1,M,"手持，轻轻晃",f"模特穿着长裤和靴子，外套拉链拉在胸口。{DOWN}；两片前襟松开，露出里面的{F}；{FACE}。视觉中心是露出来的绒","拉开露绒","Looks like a plain jacket, right? Now look inside"),
 row(2,"中景","手持，往前走近",f"{O}。{OPEN}；{FACE}。视觉中心是两边的{F}","整片加绒","thick soft fleece on both sides, all the way down"),
 row(3,"中景","手持，轻轻晃",f"{O}。{R}；{FACE}","绒厚","press it and it comes right back, feels so warm"),
 row(4,M,"手持，往后退一步",f"{O}。{HOOD}；{FACE}。视觉中心是戴好的帽子","帽子","wind picks up? just throw the hood on"),
 row(5,"中近景，头顶到胸口","手持，轻轻晃",f"{O}，帽子戴着。{CORD}；{FACE}。视觉中心是银色绳头","帽绳","pull these cords and it stays right where it is"),
 row(6,"全身","手持，往后退两步",f"{O}，帽子戴着。{TALK}，{END}","下单","Shoveling snow all winter? Get this jacket, link's right here."),
],"酒红色","黑色工装长裤","棕色工装靴","外套拉开以后前面的拉链一直完全敞开，整条前拉链只有一个拉链头，停在下摆底端；帽子戴上以后一直戴着；",start="拉链拉在胸口")
S="场景一"
C=build("方案571-自行车修理铺-袖子倒水开头-黑色连帽加绒外套-15秒","黑色","@=黑色外套正面；@=棕色外套正面",[
 "场景一：冬天的白天，自行车修理铺里面，墙上挂着一排红、黄、蓝、绿色的自行车，旁边一张木工作台，台面上放着扳手和轮胎，地上有轮子印；"+LIGHT,CUT.replace("全片分段硬切，","全片分段硬切，都在同一个地方拍，")],NAME.format("黑色","棕色"),"三十五岁左右的美国男人，声音爽快有劲",[
 hrow(1,"0-2秒",S,"特写，袖子",POUR,"防泼水","Watch this, water just rolls right off the sleeve"),
 hrow(2,"2-3.5秒",S,"特写，袖子",WIPE,"防泼水","one wipe and it's dry"),
 hrow(3,"3.5-5.5秒",S,M,f"{O}。{OPEN}；{FACE}。视觉中心是两边的{F}","整片加绒","open it up, fleece on both sides"),
 hrow(4,"5.5-7秒",S,"特写，翻开的前襟",f"视觉中心是{F}。{O}，镜头左边那片前襟翻开着，翻开那一面朝着镜头；模特一只手手掌平平地按进{F}里，按下去陷进去，松手又鼓回来","绒厚","feel how soft and thick that is"),
 hrow(5,"7-9秒",S,M,HOLD("棕色"),"多色","I'm wearing black, and here's the brown"),
 hrow(6,"9-10.5秒",S,"中近景，头顶到腰",f"{ZIP}；{FACE}。视觉中心是拉好的外套","拉上挡风","zip it up, wind stays out"),
 hrow(7,"10.5-12秒",S,"全身",f"{UPD}。{TALK}。视觉中心是模特身上的外套","上身效果","easy to wear all day"),
 hrow(8,"12-15秒",S,M,CTA("棕色"),"多色下单","Four colors to choose from, tap below and grab yours today."),
],"墨绿色","浅蓝色牛仔长裤","棕色徒步靴",ZUP,prop="透明塑料杯，在倒水那个镜头开始时已经在模特手里。",hold="棕色")
def single(p): return p.replace("场景一：","场景：").replace("| 序号 | 时间 | 场景 |","| 序号 | 时间 |").replace("秒 | 场景一 |","秒 |")
os.makedirs("/tmp/out",exist_ok=True)
for n,x in ((569,A),(570,B),(571,C)):
    x=x.replace(TALK,"模特眼睛看着镜头；"+FACE) if n==571 else x
    x=lock_wear(x); x=single(x) if n==571 else x
    open(f"/tmp/out/{n}.txt","w",encoding="utf-8").write(x+"\n"); print(n,len(x))
