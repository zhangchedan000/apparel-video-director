# 四色连帽加绒外套：572/573 一镜到底，574 分段硬切单场景（用户 12-28 发）；公用部分读 方案512-514.py
import os
HERE=os.path.dirname(os.path.abspath(__file__)); __file__=os.path.join(HERE,"方案572-574.py")
exec(open(os.path.join(HERE,"方案512-514.py"),encoding="utf-8").read().split("A=build(")[0])
HOOD=action("戴帽子")
A=build("方案572-渔港岸边-撑开露绒开头-棕色连帽加绒外套-15秒","棕色","@=棕色外套正面","冬天晴朗的白天，渔港的岸边，后面停着一条红蓝色的渔船，旁边整齐堆着黄色蟹笼，水泥地上有水印和绳子；","棕色连帽加绒外套","五十岁左右的美国男人，声音低沉有劲",[
 row(1,M,"手持，轻轻晃",f"模特穿着长裤和靴子，{O}。{OPEN}；{FACE}。视觉中心是两边的{F}","整片加绒","Open it up and it's fleece, the whole inside"),
 row(2,"中景","手持，往前走近",f"{O}。{R}；{FACE}","绒厚","go ahead, squeeze it, it's thick, soft and really warm"),
 row(3,M,"手持，往后退一步",f"{ZIP}；{FACE}。视觉中心是拉好的外套","拉上挡风","zip it up and the wind stays outside"),
 row(4,M,"手持，轻轻晃",f"外套拉链拉在胸口。{HOOD}；{FACE}。视觉中心是戴好的帽子","帽子","still cold? pull the hood up over your ears"),
 row(5,"中近景，头顶到胸口","手持，往前走近",f"外套拉链拉在胸口，帽子戴着。{CORD}；{FACE}。视觉中心是银色绳头","帽绳","tug the cords and it stays put all day"),
 row(6,"全身","手持，往后退两步",f"外套拉链拉在胸口，帽子戴着。{TALK}，{END}","下单","If you work near the water, get this jacket, link's below."),
],"黑色","深灰色牛仔长裤","黑色马丁靴",ZUP+"帽子戴上以后一直戴着；")
B=build("方案573-雪后果园蓝色拖拉机-拍雪开头-黑色连帽加绒外套-15秒","黑色","@=黑色外套正面","冬天晴朗的白天，雪后的果园，后面停着一辆蓝色拖拉机，旁边摞着几个红色苹果筐，雪地上有车辙和脚印；","黑色连帽加绒外套","四十五岁左右的美国男人，声音沉稳带笑",[
 row(1,M,"手持，轻轻晃",f"模特穿着长裤和靴子，{O}，镜头左边那只袖子的前臂上沾着一片白雪；模特用镜头右边那只手的手掌在这片雪上从上往下拍两下，拍完以后雪全部掉下去，袖子还是干的；{FACE}。视觉中心是袖子上的雪","防泼水","Got snow on your sleeve? Two pats, gone, still dry"),
 row(2,"中景","手持，往前走近",f"{O}。{R}；{FACE}","绒厚","now the inside, thick fleece you can sink into"),
 row(3,"中景","手持，轻轻晃",f"{O}。{L}；{FACE}","两边都有绒","this side too, soft from the collar to the hem"),
 row(4,M,"手持，往后退一步",f"{ZIP}；{FACE}。视觉中心是拉好的外套","拉上挡风","zip it up and you're ready to head out"),
 row(5,M,"手持，轻轻晃",f"{UPD}。模特用食指依次点一下两侧腰部的两个拉链口袋，口袋拉链都拉着；{FACE}。视觉中心是腰部拉链口袋","拉链口袋","two zip pockets for your phone and your keys"),
 row(6,"全身","手持，往后退两步",f"{UPD}。{TALK}，{END}","下单","Working outside all winter? Go grab this jacket right here."),
],"酒红色","深蓝色牛仔长裤","棕色工装靴",ZUP)
S="场景一"
C=build("方案574-吉他店-按绒特写开头-灰色连帽加绒外套-15秒","灰色","@=灰色外套正面；@=蓝色外套正面",[
 "场景一：冬天的白天，吉他店里面，墙上挂着一排红、黄、蓝、绿色的吉他，旁边一张木凳，木地板上有磨痕和一卷电线；"+LIGHT,CUT.replace("全片分段硬切，","全片分段硬切，都在同一个地方拍，")],NAME.format("灰色","蓝色"),"三十五岁左右的美国男人，声音爽快有劲",[
 hrow(1,"0-2秒",S,"特写，翻开的前襟",f"视觉中心是{F}。模特穿着长裤和靴子，{O}，镜头左边那片前襟翻开着，翻开那一面朝着镜头；模特一只手手掌平平地按进{F}里，按下去陷进去，松手又鼓回来","绒厚","Press it down, and it pops right back up"),
 hrow(2,"2-4.5秒",S,M,f"{O}。{OPEN}；{FACE}。视觉中心是两边的{F}","整片加绒","that's thick fleece on both sides, all the way down"),
 hrow(3,"4.5-6.5秒",S,M,HOLD("蓝色"),"多色","I've got the gray on, here's the blue"),
 hrow(4,"6.5-8秒",S,"特写，袖口",f"视觉中心是袖口。{O}。袖口的罗纹收口贴着手腕，斜条压纹清楚","袖口挡风","snug cuffs keep the cold out"),
 hrow(5,"8-10秒",S,"中近景，头顶到腰",f"{ZIP}；{FACE}。视觉中心是拉好的外套","拉上保暖","zip it up and you're good to go"),
 hrow(6,"10-12秒",S,"全身",f"{UPD}。{SIDE}；{TALK}。视觉中心是模特身上的外套","版型","fits easy, never feels bulky"),
 hrow(7,"12-15秒",S,M,CTA("蓝色"),"多色下单","Four colors, so tap below and pick the one you like."),
],"藏蓝色","黑色工装长裤","棕色雪地靴",ZUP,hold="蓝色")
def single(p): return p.replace("场景一：","场景：").replace("| 序号 | 时间 | 场景 |","| 序号 | 时间 |").replace("秒 | 场景一 |","秒 |")
os.makedirs("/tmp/out",exist_ok=True)
for n,x in ((572,A),(573,B),(574,C)):
    x=x.replace(TALK,"模特眼睛看着镜头；"+FACE) if n==574 else x
    x=lock_wear(x); x=single(x) if n==574 else x
    if n==572: x=x.replace("帽子搭在背后；下身","帽子一开始搭在背后；下身")
    open(f"/tmp/out/{n}.txt","w",encoding="utf-8").write(x+"\n"); print(n,len(x))
