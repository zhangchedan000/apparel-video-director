# CLAW 毛里连帽外套：653/654 一镜到底，655 分段硬切单场景（用户 2027-01-01 发）；三条声音行一字不差；公用部分读 方案605-607.py
import os
HERE=os.path.dirname(os.path.abspath(__file__)); __file__=os.path.join(HERE,"方案653-655.py")
exec(open(os.path.join(HERE,"方案605-607.py"),encoding="utf-8").read().split('A=build("方案605')[0])
A=build("方案653-雪后空地红黄色直升机-一拉到底露绒毛开头-黑色毛里连帽外套-15秒","黑色","黑色","冬天晴朗的白天，雪后的空地，后面停着一架红黄色直升机，螺旋桨停着，旁边立着几个橙色路锥，雪地上有脚印；",HOST,[
 row(1,M,"手持，轻轻晃",f"模特穿着长裤和靴子，外套拉链拉在胸口。{DOWN}；两片前襟松开，露出{F}；{FACE}。视觉中心是露出来的绒毛","拉开露绒毛","Clean black jacket on the outside, now check out the inside"),
 row(2,"中景","手持，往前走近",f"{O}。{Rc}；{FACE}","暗袋","thick plush, and right here, a hidden red zip pocket"),
 row(3,"中景","手持，轻轻晃",f"{O}。{Lc}；{FACE}","绒毛厚","this side's the same, dig in, it's so soft"),
 row(4,M,"手持，往后退一步",f"{O}。{HOOD}；{FACE}。视觉中心是戴好的帽子","帽子","hood up, and you're ready for the cold"),
 row(5,"全身","手持，往后退两步",f"{O}，帽子戴着。{SIDE}；{TALK}。视觉中心是模特身上的外套","版型","sits at the hip, so it's easy to move in"),
 row(6,"全身","手持，轻轻晃",f"{O}，帽子戴着。{TALK}，{END}","下单","Need a real winter jacket? Grab this one, link's below."),
],"酒红色","深蓝色牛仔长裤","黑色马丁靴",ZDN,"拉链一开始拉在胸口","帽子戴上以后一直戴着").replace("帽子搭在背后；下身","帽子一开始搭在背后；下身")
B=build("方案654-雪后锯木厂黄色叉车-翻前襟按绒毛开头-灰色毛里连帽外套-15秒","灰色","灰色","冬天晴朗的白天，雪后的锯木厂，后面停着一辆黄色叉车，旁边整齐码着木板和红色油桶，地上有残雪、木屑和车辙；",HOST,[
 row(1,"中景","手持，轻轻晃",f"模特穿着长裤和靴子，{O}。{Lc}；{FACE}。视觉中心是{F}","绒毛厚","Look how deep my fingers go, that's some serious plush"),
 row(2,"中景","手持，轻轻晃",f"{O}。{Rc}；{FACE}","暗袋","other side too, with a red zip pocket for your wallet"),
 row(3,M,"手持，往后退一步",f"{UP}；{FACE}。视觉中心是立起来的高领","高领挡风","zip it up, and that tall collar keeps the wind out"),
 row(4,M,"手持，轻轻晃",f"{UPD}。{PK}","拉链口袋","outside, you get two more pockets, both with zippers"),
 row(5,"全身","手持，往后退两步",f"{UPD}。{SIDE}；{TALK}。视觉中心是模特身上的外套","版型","throw it on for work, or for the weekend"),
 row(6,"全身","手持，轻轻晃",f"{UPD}。{TALK}，{END}","下单","Early mornings in the cold? Get yours right here."),
],"藏蓝色","黑色工装长裤","棕色工装靴",ZUP,"拉链一开始敞开","帽子一直搭在背后")
S="场景一"
C=build("方案655-乐器店-红色暗袋特写开头-蓝色毛里连帽外套-15秒","藏蓝色","蓝色",[
 "场景一：冬天的白天，乐器店里面，木板墙上整齐挂满红、黄、绿、橙色的吉他，旁边一张木凳，木地板上有磨痕；"+LIGHT,CUT.replace("全片分段硬切，","全片分段硬切，都在同一个地方拍，")],HOST,[
 hrow(1,"0-2秒",S,"特写，翻开的前襟",f"视觉中心是红色暗袋。模特穿着长裤和靴子，{O}，镜头右边那片前襟翻开着，翻开那一面朝着镜头；模特一只手的食指指着这条红色拉链暗袋，红色暗袋的拉链拉着，拉链头在最上面，周围是{F}","隐藏暗袋","See this red zipper? It's a hidden pocket"),
 hrow(2,"2-4秒",S,"特写，翻开的前襟",PR(),"绒毛厚","and all this around it is thick, soft plush"),
 hrow(3,"4-6秒",S,M,HOLD(O,"黑色"),"多色","I've got the navy on, and here's the black"),
 hrow(4,"6-7.5秒",S,"特写，胸口",f"视觉中心是白色Logo。{O}。胸口的白色Logo在画面中间，周围蓝色哑光面料的纹理清楚","Logo和面料","matte shell, one small white logo"),
 hrow(5,"7.5-9.5秒",S,"中近景，头顶到腰",f"{UP}；{FACE}。视觉中心是立起来的高领","高领挡风","zip it up and your neck stays warm"),
 hrow(6,"9.5-12秒",S,"全身",f"{UPD}。{SIDE}；{TALK}。视觉中心是模特身上的外套","版型","it goes with jeans, boots, pretty much anything"),
 hrow(7,"12-15秒",S,M,CTA(UPD,"黑色"),"多色下单","Comes in black, navy and gray, tap below for yours."),
],"芥末黄色","深灰色牛仔长裤","棕色徒步靴",ZUP,"拉链一开始敞开","帽子一直搭在背后",h="黑色")
X="，特写镜头里看不到脸，口播接着说不停"; assert X in C  # 三条声音行一字不差：这半句挪到约束
C=C.replace(X,"").replace("中间没有停顿；","中间没有停顿，特写镜头里看不到脸，口播接着说不停；",1)
def single(p): return p.replace("场景一：","场景：").replace("| 序号 | 时间 | 场景 |","| 序号 | 时间 |").replace("秒 | 场景一 |","秒 |")
os.makedirs("/tmp/out",exist_ok=True); vs=set()
for n,x in ((653,A),(654,B),(655,C)):
    x=x.replace(TALK,"模特眼睛看着镜头；"+FACE) if n==655 else x
    x=lock_wear(x); x=single(x) if n==655 else x
    vs.add(next(l for l in x.split("\n") if l.startswith("声音：")))
    open(f"/tmp/out/{n}.txt","w",encoding="utf-8").write(x+"\n"); print(n,len(x))
assert len(vs)==1,"三条声音行不一样"
