# CLAW 毛里连帽外套：545/546 一镜到底，547 分段硬切单场景（用户 12-26 发）；公用部分读 方案527-529.py
import os
HERE=os.path.dirname(os.path.abspath(__file__)); __file__=os.path.join(HERE,"方案545-547.py")
exec(open(os.path.join(HERE,"方案527-529.py"),encoding="utf-8").read().split("A=build(")[0])
END="说完笑着点一下头的那一刻，视频结束。视觉中心是模特身上的外套"
SIDE="模特往镜头左边侧过身，再转回正面"
A=build("方案545-修船厂-翻前襟露暗袋开头-灰色毛里连帽外套-15秒","灰色","灰色","冬天晴朗的白天，户外修船厂，木架上架着红、蓝、黄色的三条小木船，地上有木屑和脚印；","五十岁左右的美国男人，声音低沉有劲",[
 row(1,"中景","手持，轻轻晃",f"模特穿着长裤和靴子，{O}。{Rc}；{FACE}。视觉中心是红色暗袋","绒毛、暗袋","There's a red hidden pocket in here, and all this thick plush"),
 row(2,"中景","手持，往前走近",f"{O}。{Lc}；{FACE}","两边都有绒毛","this side is just as soft, warm all the way down"),
 row(3,M,"手持，往后退一步",f"{O}。模特用食指依次点一下两侧腰部的两个拉链口袋，口袋拉链都拉着；{FACE}。视觉中心是腰部拉链口袋","拉链口袋","two more zip pockets on the outside"),
 row(4,M,"手持，轻轻晃",f"{UP}；{FACE}。视觉中心是立起来的高领","高领挡风","zip it up, and that tall collar blocks the wind"),
 row(5,"全身","手持，往后退两步",f"{UPD}。{SIDE}；{TALK}。视觉中心是模特身上的外套","版型","sits at the hip, easy to work in"),
 row(6,"全身","手持，轻轻晃",f"{UPD}。{TALK}，{END}","下单","If you work out in the cold, get this jacket below."),
],"酒红色","深蓝色牛仔长裤","棕色工装靴",ZUP,"拉链敞开","帽子一直搭在背后")
B=build("方案546-乡间红色廊桥-一拉到底露绒毛开头-黑色毛里连帽外套-15秒","黑色","黑色","冬天晴朗的白天，乡间路边，后面是一座红色木廊桥，旁边一道黄色护栏，路边积着雪，雪地上有脚印；","四十岁左右的美国男人，声音爽朗",[
 row(1,M,"手持，轻轻晃",f"模特穿着长裤和靴子，外套拉链拉在胸口。{DOWN}；两片前襟松开，露出{F}；{FACE}。视觉中心是露出来的绒毛","拉开露绒毛","It's just a black jacket, until you open it up"),
 row(2,"中景","手持，往前走近",f"{O}。{Lc}；{FACE}","绒毛厚","thick striped plush, press it and it bounces right back"),
 row(3,"中景","手持，轻轻晃",f"{O}。{Rc}；{FACE}","暗袋","same on this side, plus a red hidden pocket for your wallet"),
 row(4,M,"手持，往后退一步",f"{O}。{HOOD}；{FACE}。视觉中心是戴好的帽子","帽子","stepping out in the snow? hood goes up"),
 row(5,"全身","手持，往后退两步",f"{O}，帽子戴着。{SIDE}；{TALK}。视觉中心是模特身上的外套","版型","warm, and it's still not bulky"),
 row(6,"全身","手持，轻轻晃",f"{O}，帽子戴着。{TALK}，{END}","下单","Keep one in the truck all winter, link's right below."),
],"芥末黄色","深灰色牛仔长裤","黑色马丁靴",ZDN,"拉链拉在胸口","帽子戴上以后一直戴着")
S="场景一"
C=build("方案547-工具租赁行-按绒毛特写开头-蓝色毛里连帽外套-15秒","藏蓝色","蓝色",[
 "场景一：冬天的白天，工具租赁行里面，蓝色货架前停着两台橙色机器，旁边靠着一排黄色梯子，水泥地上有轮子印；"+LIGHT,CUT.replace("全片分段硬切，","全片分段硬切，都在同一个地方拍，")],"三十五岁左右的美国男人，声音爽快有劲",[
 hrow(1,"0-2秒",S,"特写，翻开的前襟",PR().replace("。外套拉链敞开","。模特穿着长裤和靴子，外套拉链敞开",1),"绒毛厚","Feel this lining, my fingers sink right in"),
 hrow(2,"2-4.5秒",S,M,f"{O}。{Rc}；{FACE}。视觉中心是红色暗袋","暗袋","it's on both sides, plus a red hidden pocket"),
 hrow(3,"4.5-6.5秒",S,M,HOLD(O,"灰色"),"多色","I'm wearing navy, this one's the gray"),
 hrow(4,"6.5-8秒",S,"特写，胸口",f"视觉中心是白色Logo。{O}。胸口的白色Logo在画面中间，周围蓝色哑光面料的纹理清楚","Logo和面料","smooth matte shell, and a clean logo"),
 hrow(5,"8-10秒",S,"中近景，头顶到腰",f"{UP}；{FACE}。视觉中心是立起来的高领","高领挡风","zip it up and your neck's covered"),
 hrow(6,"10-12秒",S,"全身",FULL(UPD),"上身效果","tough enough for work, clean enough for weekends"),
 hrow(7,"12-15秒",S,M,CTA(UPD,"灰色"),"多色下单","Black, navy or gray, tap below and get yours today."),
],"墨绿色","黑色工装长裤","棕色徒步靴",ZUP,"拉链敞开","帽子一直搭在背后",h="灰色")
def single(p): return p.replace("场景一：","场景：").replace("| 序号 | 时间 | 场景 |","| 序号 | 时间 |").replace("秒 | 场景一 |","秒 |")
os.makedirs("/tmp/out",exist_ok=True)
for n,x in ((545,A),(546,B),(547,C)):
    x=x.replace(TALK,"模特眼睛看着镜头；"+FACE) if n==547 else x
    x=lock_wear(x); x=single(x) if n==547 else x
    open(f"/tmp/out/{n}.txt","w",encoding="utf-8").write(x+"\n"); print(n,len(x))
