# 四色连帽加绒外套：539/540 一镜到底，541 分段硬切单场景（用户 12-26 发）；公用部分读 方案512-514.py
import os
HERE=os.path.dirname(os.path.abspath(__file__)); __file__=os.path.join(HERE,"方案539-541.py")
exec(open(os.path.join(HERE,"方案512-514.py"),encoding="utf-8").read().split("A=build(")[0])
HOOD=action("戴帽子"); unverified("点两侧腰部口袋（540）")
A=build("方案539-儿童游乐场-翻前襟按绒开头-灰色连帽加绒外套-15秒","灰色","@=灰色外套正面","冬天晴朗的白天，儿童游乐场，后面一座红黄相间的滑梯，旁边一个蓝色秋千架，地上有残雪和脚印；","灰色连帽加绒外套","四十岁左右的美国男人，声音爽朗",[
 row(1,"中景","手持，轻轻晃",f"模特穿着长裤和靴子，{O}。{R}；{FACE}。视觉中心是{F}","绒厚","Watch my hand, see how thick the fleece is in here"),
 row(2,"中景","手持，往前走近",f"{O}。{L}；{FACE}","两边都有绒","same on this side, soft all the way down"),
 row(3,M,"手持，往后退一步",f"{O}。{HOOD}；{FACE}。视觉中心是戴好的帽子","帽子","hood up when the wind gets going"),
 row(4,"中近景，头顶到胸口","手持，轻轻晃",f"{O}，帽子戴着。{CORD}；{FACE}。视觉中心是银色绳头","帽绳","pull the cords and it stays right where it is"),
 row(5,"全身","手持，往后退两步",f"{O}，帽子戴着。{SIDE}；{TALK}。视觉中心是模特身上的外套","版型","easy fit, nothing bulky about it at all"),
 row(6,"全身","手持，轻轻晃",f"{O}，帽子戴着。{TALK}，{END}","下单","If your kids never want to go home, get this jacket below."),
],"藏蓝色","黑色工装长裤","棕色雪地靴","外套前面的拉链全程完全敞开，整条前拉链只有一个拉链头，停在下摆底端；帽子戴上以后一直戴着；")
B=build("方案540-小型机场停机坪-一拉到底露绒开头-蓝色连帽加绒外套-15秒","蓝色","@=蓝色外套正面","冬天晴朗的白天，小型机场的停机坪，后面停着一架红白相间的小飞机，机轮旁边放着黄色轮挡，水泥地上有水印和轮胎印；","蓝色连帽加绒外套","五十岁左右的美国男人，声音低沉有劲",[
 row(1,M,"手持，轻轻晃",f"模特穿着长裤和靴子，外套拉链拉在胸口。{DOWN}；两片前襟松开，露出里面的{F}；{FACE}。视觉中心是露出来的绒","拉开露绒","Just a regular blue jacket? Wait till you see inside"),
 row(2,"中景","手持，往前走近",f"{O}。{OPEN}；{FACE}。视觉中心是两边的{F}","整片加绒","thick soft fleece on both sides, front to back"),
 row(3,M,"手持，往后退一步",f"{O}。模特用食指依次点一下两侧腰部的两个拉链口袋，口袋拉链都拉着；{FACE}。视觉中心是腰部拉链口袋","拉链口袋","zip pockets here and here, so nothing falls out"),
 row(4,M,"手持，轻轻晃",f"{ZIP}；{FACE}。视觉中心是拉好的外套","拉上挡风","zip it back up and the wind stays out"),
 row(5,"全身","手持，往后退两步",f"{UPD}。{SIDE}；{TALK}。视觉中心是模特身上的外套","版型","sits right at the hip, moves with you"),
 row(6,"全身","手持，轻轻晃",f"{UPD}。{TALK}，{END}","下单","Windy days are no problem now, go grab one right here."),
],"酒红色","深灰色牛仔长裤","黑色马丁靴","外套敞开的时候前面的拉链完全分开，整条前拉链只有一个拉链头，停在下摆底端；",start="拉链拉在胸口")
S="场景一"
C=build("方案541-彩色木桶仓库-袖子倒水开头-棕色连帽加绒外套-15秒","棕色","@=棕色外套正面；@=黑色外套正面",[
 "场景一：冬天的白天，仓库里面，一整排红、蓝、黄色的木桶靠墙摆着，旁边一辆绿色平板车，水泥地上有轮子印；"+LIGHT,CUT.replace("全片分段硬切，","全片分段硬切，都在同一个地方拍，")],NAME.format("棕色","黑色"),"三十五岁左右的美国男人，声音爽快有劲",[
 hrow(1,"0-2秒",S,"特写，袖子",POUR,"防泼水","See that? Water rolls right off the sleeve"),
 hrow(2,"2-3.5秒",S,"特写，袖子",WIPE,"防泼水","quick wipe and it's dry"),
 hrow(3,"3.5-5.5秒",S,M,f"{O}。{OPEN}；{FACE}。视觉中心是两边的{F}","整片加绒","open it up and it's fleece everywhere"),
 hrow(4,"5.5-7秒",S,"特写，翻开的前襟",f"视觉中心是{F}。{O}，镜头左边那片前襟翻开着，翻开那一面朝着镜头；模特一只手手掌平平地按进{F}里，按下去陷进去，松手又鼓回来","绒厚","feel how soft that is"),
 hrow(5,"7-9秒",S,M,HOLD("黑色"),"多色","I've got the brown, here's the black"),
 hrow(6,"9-10.5秒",S,"中近景，头顶到腰",f"{ZIP}；{FACE}。视觉中心是拉好的外套","拉上挡风","zip it up and you're set to go"),
 hrow(7,"10.5-12秒",S,"全身",f"{UPD}。{TALK}。视觉中心是模特身上的外套","上身效果","great for work or weekends"),
 hrow(8,"12-15秒",S,M,CTA("黑色"),"多色下单","There are four colors, so tap below and pick your favorite."),
],"墨绿色","深蓝色牛仔长裤","棕色工装靴",ZUP,prop="透明塑料杯，在倒水那个镜头开始时已经在模特手里。",hold="黑色")
def single(p): return p.replace("场景一：","场景：").replace("| 序号 | 时间 | 场景 |","| 序号 | 时间 |").replace("秒 | 场景一 |","秒 |")
os.makedirs("/tmp/out",exist_ok=True)
for n,x in ((539,A),(540,B),(541,C)):
    x=x.replace(TALK,"模特眼睛看着镜头；"+FACE) if n==541 else x
    x=lock_wear(x); x=single(x) if n==541 else x
    open(f"/tmp/out/{n}.txt","w",encoding="utf-8").write(x+"\n"); print(n,len(x))
