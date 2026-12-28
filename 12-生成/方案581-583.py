# CLAW 毛里连帽外套：581/582 一镜到底，583 分段硬切单场景（用户 12-28 发）；公用部分读 方案527-529.py
import os
HERE=os.path.dirname(os.path.abspath(__file__)); __file__=os.path.join(HERE,"方案581-583.py")
exec(open(os.path.join(HERE,"方案527-529.py"),encoding="utf-8").read().split("A=build(")[0])
END="说完笑着点一下头的那一刻，视频结束。视觉中心是模特身上的外套"
SIDE="模特往镜头左边侧过身，再转回正面"
unverified("CLAW 双手同时撑开两片前襟（581，照四色撑开句换成条纹短绒毛）")
OP=f"模特双手各捏住一片前襟的边缘，同时往两边撑开一个手掌宽，两片前襟翻开的那一面都是{F}，正对着镜头"
PK=f"模特用食指依次点一下两侧腰部的两个拉链口袋，口袋拉链都拉着；{FACE}。视觉中心是腰部拉链口袋"
A=build("方案581-雪后河边彩色皮划艇-撑开露绒毛开头-黑色毛里连帽外套-15秒","黑色","黑色","冬天晴朗的白天，雪后的河边，后面木架上整齐放着红、黄、蓝色的皮划艇，地上有残雪和脚印；","五十岁左右的美国男人，声音低沉有劲",[
 row(1,M,"手持，轻轻晃",f"模特穿着长裤和靴子，{O}。{OP}；{FACE}。视觉中心是两边的{F}","绒毛厚","Open this jacket up, and look at all that thick plush"),
 row(2,"中景","手持，往前走近",f"{O}。{Rc}；{FACE}","暗袋","there's a red hidden pocket in here for your wallet"),
 row(3,M,"手持，往后退一步",f"{UP}；{FACE}。视觉中心是立起来的高领","高领挡风","zip it up, and the tall collar keeps the wind out"),
 row(4,M,"手持，轻轻晃",f"{UPD}。{PK}","拉链口袋","two more zip pockets for your phone and keys"),
 row(5,"全身","手持，往后退两步",f"{UPD}。{SIDE}；{TALK}。视觉中心是模特身上的外套","版型","sits at the hip, so it's easy to move"),
 row(6,"全身","手持，轻轻晃",f"{UPD}。{TALK}，{END}","下单","Out by the river this winter? Get this jacket, link's below."),
],"酒红色","深蓝色牛仔长裤","棕色工装靴","外套敞开的时候前面的拉链完全敞开，整条前拉链只有一个拉链头，停在下摆底端；","拉链一开始敞开","帽子一直搭在背后")
B=build("方案582-雪后棒球场边-红色暗袋开头-蓝色毛里连帽外套-15秒","藏蓝色","蓝色","冬天晴朗的白天，雪后的棒球场边，后面是蓝色看台座椅和黄色围栏杆，旁边放着一个红色球桶，地上有残雪和脚印；","四十岁左右的美国男人，声音爽朗",[
 row(1,"中景","手持，轻轻晃",f"模特穿着长裤和靴子，{O}。{Rc}；{FACE}。视觉中心是红色暗袋","暗袋","Most people miss this, there's a red pocket hidden inside"),
 row(2,"中景","手持，往前走近",f"{O}。{Lc}；{FACE}","绒毛厚","and it's thick striped plush, so soft and so warm"),
 row(3,M,"手持，往后退一步",f"{O}。{HOOD}；{FACE}。视觉中心是戴好的帽子","帽子","cold wind on your ears? just pull the hood right up"),
 row(4,M,"手持，轻轻晃",f"{O}，帽子戴着。{PK}","拉链口袋","zip pockets on both sides, nothing falls out"),
 row(5,"全身","手持，往后退两步",f"{O}，帽子戴着。{SIDE}；{TALK}。视觉中心是模特身上的外套","版型","clean look, and it never feels bulky"),
 row(6,"全身","手持，轻轻晃",f"{O}，帽子戴着。{TALK}，{END}","下单","Sitting in the cold stands again? Grab this one right here."),
],"黑色","深灰色牛仔长裤","黑色马丁靴","外套前面的拉链全程完全敞开，整条前拉链只有一个拉链头，停在下摆底端；","拉链敞开","帽子戴上以后一直戴着").replace("帽子搭在背后；下身","帽子一开始搭在背后；下身")
S="场景一"
C=build("方案583-保龄球馆-按绒毛特写开头-灰色毛里连帽外套-15秒","灰色","灰色",[
 "场景一：冬天的白天，保龄球馆里面，球架上摆着一排红、黄、蓝、绿色的保龄球，后面是浅色木球道，地板上有鞋印；"+LIGHT,CUT.replace("全片分段硬切，","全片分段硬切，都在同一个地方拍，")],"三十五岁左右的美国男人，声音爽快有劲",[
 hrow(1,"0-2秒",S,"特写，翻开的前襟",PR().replace("。外套拉链敞开","。模特穿着长裤和靴子，外套拉链敞开",1),"绒毛厚","Press into this lining, that's how thick it is"),
 hrow(2,"2-4.5秒",S,M,f"{O}。{Rc}；{FACE}。视觉中心是红色暗袋","暗袋","same on this side, with a red hidden pocket"),
 hrow(3,"4.5-6.5秒",S,M,HOLD(O,"黑色"),"多色","I've got the gray, and here's the black"),
 hrow(4,"6.5-8秒",S,"特写，胸口",f"视觉中心是白色Logo。{O}。胸口的白色Logo在画面中间，周围灰色哑光面料的纹理清楚","Logo和面料","matte shell, small clean logo"),
 hrow(5,"8-10秒",S,"中近景，头顶到腰",f"{UP}；{FACE}。视觉中心是立起来的高领","高领挡风","zip it up and the collar stands tall"),
 hrow(6,"10-12秒",S,"全身",f"{UPD}。{SIDE}；{TALK}。视觉中心是模特身上的外套","版型","goes with jeans, boots, whatever you've got"),
 hrow(7,"12-15秒",S,M,CTA(UPD,"黑色"),"多色下单","Comes in black, navy and gray, tap below and get yours."),
],"墨绿色","黑色工装长裤","棕色雪地靴",ZUP,"拉链一开始敞开","帽子一直搭在背后",h="黑色")
def single(p): return p.replace("场景一：","场景：").replace("| 序号 | 时间 | 场景 |","| 序号 | 时间 |").replace("秒 | 场景一 |","秒 |")
os.makedirs("/tmp/out",exist_ok=True)
for n,x in ((581,A),(582,B),(583,C)):
    x=x.replace(TALK,"模特眼睛看着镜头；"+FACE) if n==583 else x
    x=lock_wear(x); x=single(x) if n==583 else x
    open(f"/tmp/out/{n}.txt","w",encoding="utf-8").write(x+"\n"); print(n,len(x))
