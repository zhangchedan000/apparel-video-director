# CLAW 毛里连帽外套：617/618 一镜到底，619 分段硬切单场景（用户 12-30 发）；公用部分读 方案605-607.py
import os
HERE=os.path.dirname(os.path.abspath(__file__)); __file__=os.path.join(HERE,"方案617-619.py")
exec(open(os.path.join(HERE,"方案605-607.py"),encoding="utf-8").read().split('A=build("方案605')[0])
OP=f"模特双手各捏住一片前襟的边缘，同时往两边撑开一个手掌宽，两片前襟翻开的那一面都是{F}，正对着镜头"
A=build("方案617-雪后牧场红色风车-撑开露绒毛开头-蓝色毛里连帽外套-15秒","藏蓝色","蓝色","冬天晴朗的白天，雪后的牧场，后面是一座红色大风车，旁边码着几个金黄色圆草捆，雪地上有车辙和脚印；","四十五岁左右的美国男人，声音沉稳带笑",[
 row(1,M,"手持，轻轻晃",f"模特穿着长裤和靴子，{O}。{OP}；{FACE}。视觉中心是两边的{F}","绒毛厚","Open it wide, that's thick striped plush on both sides"),
 row(2,"中景","手持，往前走近",f"{O}。{Rc}；{FACE}","暗袋","look here, a hidden red pocket for your cards"),
 row(3,M,"手持，往后退一步",f"{O}。{HOOD}；{FACE}。视觉中心是戴好的帽子","帽子","wind picking up? just pull the hood over your head"),
 row(4,M,"手持，轻轻晃",f"{O}，帽子戴着。{PK}","拉链口袋","zip pockets on the sides for your phone and gloves"),
 row(5,"全身","手持，往后退两步",f"{O}，帽子戴着。{SIDE}；{TALK}。视觉中心是模特身上的外套","版型","clean fit, so it's not bulky at all"),
 row(6,"全身","手持，轻轻晃",f"{O}，帽子戴着。{TALK}，{END}","下单","Out on the farm all winter? Grab this one right here."),
],"墨绿色","深灰色牛仔长裤","棕色工装靴","外套前面的拉链全程完全敞开，整条前拉链只有一个拉链头，停在下摆底端；","拉链敞开","帽子戴上以后一直戴着").replace("帽子搭在背后；下身","帽子一开始搭在背后；下身")
B=build("方案618-海边红白灯塔-红色暗袋开头-黑色毛里连帽外套-15秒","黑色","黑色","冬天晴朗的白天，海边的石板路上，后面是一座红白条纹的灯塔，旁边停着一条蓝色小木船，地上有残雪和水印；","五十岁左右的美国男人，声音低沉有劲",[
 row(1,"中景","手持，轻轻晃",f"模特穿着长裤和靴子，{O}。{Rc}；{FACE}。视觉中心是红色暗袋","暗袋","Not everybody notices this, a red zip pocket on the inside"),
 row(2,"中景","手持，往前走近",f"{O}。{Lc}；{FACE}","绒毛厚","and feel the plush, it's dense and really soft"),
 row(3,M,"手持，往后退一步",f"{UP}；{FACE}。视觉中心是立起来的高领","高领挡风","zip it up, that high collar stops the wind cold"),
 row(4,M,"手持，轻轻晃",f"{UPD}。{PK}","拉链口袋","there's a zip pocket on each side too"),
 row(5,"全身","手持，往后退两步",f"{UPD}。{SIDE}；{TALK}。视觉中心是模特身上的外套","版型","it hits at the hip, so walking around is easy"),
 row(6,"全身","手持，轻轻晃",f"{UPD}。{TALK}，{END}","下单","Cold walks by the ocean? Get this jacket, link's below."),
],"酒红色","黑色工装长裤","棕色雪地靴",ZUP,"拉链一开始敞开","帽子一直搭在背后")
S="场景一"
C=build("方案619-花店-按绒毛特写开头-灰色毛里连帽外套-15秒","灰色","灰色",[
 "场景一：冬天的白天，花店里面，木架上整齐摆满红、黄、粉、紫色的鲜花，旁边放着一个蓝色铁皮水桶，地砖上有水印；"+LIGHT,CUT.replace("全片分段硬切，","全片分段硬切，都在同一个地方拍，")],"三十五岁左右的美国男人，声音爽快有劲",[
 hrow(1,"0-2秒",S,"特写，翻开的前襟",PR().replace("。外套拉链敞开","。模特穿着长裤和靴子，外套拉链敞开",1),"绒毛厚","Push your fingers in, this plush is seriously thick"),
 hrow(2,"2-4秒",S,"特写，翻开的前襟",f"视觉中心是红色暗袋。{O}，镜头右边那片前襟翻开着，翻开那一面朝着镜头；模特一只手的食指指着这条红色拉链暗袋，红色暗袋的拉链拉着，拉链头在最上面，周围是{F}","隐藏暗袋","plus a red zip pocket hidden inside"),
 hrow(3,"4-6秒",S,M,HOLD(O,"蓝色"),"多色","I'm in the gray, and here's the navy"),
 hrow(4,"6-7.5秒",S,"特写，胸口",f"视觉中心是白色Logo。{O}。胸口的白色Logo在画面中间，周围灰色哑光面料的纹理清楚","Logo和面料","matte fabric, with a small white logo"),
 hrow(5,"7.5-10秒",S,"中近景，头顶到腰",f"{UP}；{FACE}。视觉中心是立起来的高领","高领挡风","zip it up, and the collar keeps your neck warm"),
 hrow(6,"10-12秒",S,"全身",f"{UPD}。{SIDE}；{TALK}。视觉中心是模特身上的外套","版型","simple enough to wear with anything"),
 hrow(7,"12-15秒",S,M,CTA(UPD,"蓝色"),"多色下单","Three colors to pick from, tap below and get yours."),
],"黑色","深蓝色牛仔长裤","棕色徒步靴",ZUP,"拉链一开始敞开","帽子一直搭在背后",h="蓝色")
def single(p): return p.replace("场景一：","场景：").replace("| 序号 | 时间 | 场景 |","| 序号 | 时间 |").replace("秒 | 场景一 |","秒 |")
os.makedirs("/tmp/out",exist_ok=True)
for n,x in ((617,A),(618,B),(619,C)):
    x=x.replace(TALK,"模特眼睛看着镜头；"+FACE) if n==619 else x
    x=lock_wear(x); x=single(x) if n==619 else x
    open(f"/tmp/out/{n}.txt","w",encoding="utf-8").write(x+"\n"); print(n,len(x))
