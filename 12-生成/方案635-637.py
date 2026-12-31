# 四色连帽加绒外套：635/636 一镜到底，637 分段硬切单场景（用户 12-31 发）；声音统一 HOST；公用部分读 方案512-514.py
import os
HERE=os.path.dirname(os.path.abspath(__file__)); __file__=os.path.join(HERE,"方案635-637.py")
exec(open(os.path.join(HERE,"方案512-514.py"),encoding="utf-8").read().split("A=build(")[0])
HOOD=action("戴帽子")
A=build("方案635-雪后彩色集装箱-撑开前襟开头-蓝色连帽加绒外套-15秒","蓝色","@=蓝色外套正面","冬天晴朗的白天，雪后的货场，后面整齐码着红、黄、绿色的纯色集装箱，旁边立着两个橙色路锥，地上有残雪和车辙；","蓝色连帽加绒外套",HOST,[
 row(1,M,"手持，轻轻晃",f"模特穿着长裤和靴子，{O}。{OPEN}；{FACE}。视觉中心是两边的{F}","整片加绒","This whole jacket is lined with fleece, left side, right side"),
 row(2,"中景","手持，往前走近",f"{O}。{R}；{FACE}","绒厚","push your hand in, it's thick and really soft"),
 row(3,M,"手持，往后退一步",f"{ZIP}；{FACE}。视觉中心是拉好的外套","拉上挡风","zip it up, and the cold wind stays out"),
 row(4,M,"手持，轻轻晃",f"{UPD}。模特用食指依次点一下两侧腰部的两个拉链口袋，口袋拉链都拉着；{FACE}。视觉中心是腰部拉链口袋","拉链口袋","your phone and keys go in these zip pockets"),
 row(5,"全身","手持，往后退两步",f"{UPD}。{SIDE}；{TALK}。视觉中心是模特身上的外套","版型","roomy enough to layer, and it still looks clean"),
 row(6,"全身","手持，轻轻晃",f"{UPD}。{TALK}，{END}","下单","Early shift in the cold? Get this one, link's below."),
],"酒红色","深灰色牛仔长裤","棕色徒步靴",ZUP)
B=build("方案636-雪后空地红黄色直升机-拍雪开头-棕色连帽加绒外套-15秒","棕色","@=棕色外套正面","冬天晴朗的白天，雪后的空地，后面停着一架红黄色直升机，螺旋桨停着，旁边立着几个橙色路锥，雪地上有脚印；","棕色连帽加绒外套",HOST,[
 row(1,M,"手持，轻轻晃",f"模特穿着长裤和靴子，{O}，镜头左边那只袖子的前臂上沾着一片白雪；模特用镜头右边那只手的手掌在这片雪上从上往下拍两下，拍完以后雪全部掉下去，袖子还是干的；{FACE}。视觉中心是袖子上的雪","防泼水","Snow all over my arm? Two pats and it's gone"),
 row(2,"中景","手持，往前走近",f"{O}。{R}；{FACE}","绒厚","and here's the best part, thick fleece on the inside"),
 row(3,"中景","手持，轻轻晃",f"{O}。{L}；{FACE}","两边都有绒","other side too, soft all over, no thin spots anywhere"),
 row(4,M,"手持，往后退一步",f"{O}。{HOOD}；{FACE}。视觉中心是戴好的帽子","帽子","throw the hood on when it starts coming down"),
 row(5,"中近景，头顶到胸口","手持，往前走近",f"{O}，帽子戴着。{CORD}；{FACE}。视觉中心是银色绳头","帽绳","give the cords a pull, and it stays put"),
 row(6,"全身","手持，往后退两步",f"{O}，帽子戴着。{TALK}，{END}","下单","Snow's not slowing you down, so grab yours right here."),
],"墨绿色","黑色工装长裤","黑色马丁靴","外套前面的拉链全程完全敞开，整条前拉链只有一个拉链头，停在下摆底端；帽子戴上以后一直戴着；")
S="场景一"
C=build("方案637-油漆店-袖子倒水开头-灰色连帽加绒外套-15秒","灰色","@=灰色外套正面；@=黑色外套正面",[
 "场景一：冬天的白天，油漆店里面，木架上整齐摆满红、黄、蓝、绿色的纯色油漆桶，旁边一张木柜台，水泥地上有几道拖车印；"+LIGHT,CUT.replace("全片分段硬切，","全片分段硬切，都在同一个地方拍，")],NAME.format("灰色","黑色"),HOST,[
 hrow(1,"0-2秒",S,"特写，袖子",POUR,"防泼水","Water on this sleeve? Look, it just rolls off"),
 hrow(2,"2-3.5秒",S,"特写，袖子",WIPE,"防泼水","quick wipe, and it's dry"),
 hrow(3,"3.5-6秒",S,M,f"{O}。{OPEN}；{FACE}。视觉中心是两边的{F}","整片加绒","now open it up, and it's fleece on both sides"),
 hrow(4,"6-8秒",S,"特写，翻开的前襟",f"视觉中心是{F}。{O}，镜头左边那片前襟翻开着，翻开那一面朝着镜头；模特一只手手掌平平地按进{F}里，按下去陷进去，松手又鼓回来","绒厚","so thick, you can see my hand sink in"),
 hrow(5,"8-10秒",S,M,HOLD("黑色"),"多色","I've got the gray on, here's the black"),
 hrow(6,"10-12秒",S,"中近景，头顶到腰",f"{ZIP}；{FACE}。视觉中心是拉好的外套","拉上挡风","zip it up and head on out"),
 hrow(7,"12-15秒",S,M,CTA("黑色"),"多色下单","It comes in four colors, tap below and grab yours today."),
],"藏蓝色","深蓝色牛仔长裤","棕色工装靴",ZUP,prop="透明塑料杯，在倒水那个镜头开始时已经在模特手里。",hold="黑色")
def single(p): return p.replace("场景一：","场景：").replace("| 序号 | 时间 | 场景 |","| 序号 | 时间 |").replace("秒 | 场景一 |","秒 |")
os.makedirs("/tmp/out",exist_ok=True)
for n,x in ((635,A),(636,B),(637,C)):
    x=x.replace(TALK,"模特眼睛看着镜头；"+FACE) if n==637 else x
    x=lock_wear(x); x=single(x) if n==637 else x
    open(f"/tmp/out/{n}.txt","w",encoding="utf-8").write(x+"\n"); print(n,len(x))
