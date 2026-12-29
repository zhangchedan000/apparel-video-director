# CLAW 毛里连帽外套：605/606 一镜到底，607 分段硬切单场景（用户 12-29 发）；公用部分读 方案527-529.py
import os
HERE=os.path.dirname(os.path.abspath(__file__)); __file__=os.path.join(HERE,"方案605-607.py")
exec(open(os.path.join(HERE,"方案527-529.py"),encoding="utf-8").read().split("A=build(")[0])
END="说完笑着点一下头的那一刻，视频结束。视觉中心是模特身上的外套"
SIDE="模特往镜头左边侧过身，再转回正面"
PK=f"模特用食指依次点一下两侧腰部的两个拉链口袋，口袋拉链都拉着；{FACE}。视觉中心是腰部拉链口袋"
A=build("方案605-雪后林间黄色雪地摩托-一拉到底露绒毛开头-黑色毛里连帽外套-15秒","黑色","黑色","冬天晴朗的白天，雪后的林间空地，后面停着一辆黄色雪地摩托，旁边立着一排红色木桩，雪地上有履带印和脚印；","五十岁左右的美国男人，声音低沉有劲",[
 row(1,M,"手持，轻轻晃",f"模特穿着长裤和靴子，外套拉链拉在胸口。{DOWN}；两片前襟松开，露出{F}；{FACE}。视觉中心是露出来的绒毛","拉开露绒毛","Plain black jacket, right? Unzip it, and look at that"),
 row(2,"中景","手持，往前走近",f"{O}。{Rc}；{FACE}","暗袋","thick striped plush, and a red pocket hiding right here"),
 row(3,"中景","手持，轻轻晃",f"{O}。{Lc}；{FACE}","绒毛厚","same plush on this side, your fingers sink right in"),
 row(4,M,"手持，往后退一步",f"{O}。{HOOD}；{FACE}。视觉中心是戴好的帽子","帽子","cold ears? throw the hood on and you're good"),
 row(5,"全身","手持，往后退两步",f"{O}，帽子戴着。{SIDE}；{TALK}。视觉中心是模特身上的外套","版型","it's warm without looking big and bulky"),
 row(6,"全身","手持，轻轻晃",f"{O}，帽子戴着。{TALK}，{END}","下单","Out in the snow a lot? Grab this one right here."),
],"芥末黄色","深灰色牛仔长裤","棕色徒步靴",ZDN,"拉链一开始拉在胸口","帽子戴上以后一直戴着").replace("帽子搭在背后；下身","帽子一开始搭在背后；下身")
B=build("方案606-帆船码头-翻前襟按绒毛开头-灰色毛里连帽外套-15秒","灰色","灰色","冬天晴朗的白天，帆船码头，后面停着几条帆船，船帆是红、黄、蓝色，木栈道上有残雪和水印；","四十岁左右的美国男人，声音爽朗",[
 row(1,"中景","手持，轻轻晃",f"模特穿着长裤和靴子，{O}。{Lc}；{FACE}。视觉中心是{F}","绒毛厚","Feel this lining, it's thick, soft, and warm right away"),
 row(2,"中景","手持，往前走近",f"{O}。{Rc}；{FACE}","暗袋","this side too, plus a red hidden pocket for your cash"),
 row(3,M,"手持，往后退一步",f"{UP}；{FACE}。视觉中心是立起来的高领","高领挡风","zip it up, and the tall collar covers your neck"),
 row(4,M,"手持，轻轻晃",f"{UPD}。{PK}","拉链口袋","two zip pockets outside for your phone and keys"),
 row(5,"全身","手持，往后退两步",f"{UPD}。{SIDE}；{TALK}。视觉中心是模特身上的外套","版型","cut right at the hip, easy to move around in"),
 row(6,"全身","手持，轻轻晃",f"{UPD}。{TALK}，{END}","下单","Windy by the water? Get this jacket, link's below."),
],"藏蓝色","深蓝色牛仔长裤","黑色马丁靴",ZUP,"拉链一开始敞开","帽子一直搭在背后")
S="场景一"
C=build("方案607-地毯店-红色暗袋特写开头-蓝色毛里连帽外套-15秒","藏蓝色","蓝色",[
 "场景一：冬天的白天，地毯店里面，木架上整齐摆满卷起来的红、黄、蓝、绿色地毯，旁边一张木凳，木地板上有磨痕；"+LIGHT,CUT.replace("全片分段硬切，","全片分段硬切，都在同一个地方拍，")],"三十五岁左右的美国男人，声音爽快有劲",[
 hrow(1,"0-2.5秒",S,"特写，翻开的前襟",f"视觉中心是红色暗袋。模特穿着长裤和靴子，{O}，镜头右边那片前襟翻开着，翻开那一面朝着镜头；模特一只手的食指指着这条红色拉链暗袋，红色暗袋的拉链拉着，拉链头在最上面，周围是{F}","隐藏暗袋","There's a secret in this jacket, a red zip pocket"),
 hrow(2,"2.5-4秒",S,"特写，翻开的前襟",PR(),"绒毛厚","and thick plush all around it"),
 hrow(3,"4-6秒",S,M,HOLD(O,"灰色"),"多色","I'm wearing the navy, and here's the gray"),
 hrow(4,"6-7.5秒",S,"特写，胸口",f"视觉中心是白色Logo。{O}。胸口的白色Logo在画面中间，周围蓝色哑光面料的纹理清楚","Logo和面料","smooth matte shell, clean little logo"),
 hrow(5,"7.5-9.5秒",S,"中近景，头顶到腰",f"{UP}；{FACE}。视觉中心是立起来的高领","高领挡风","zip it up, and that collar blocks the wind"),
 hrow(6,"9.5-12秒",S,"全身",f"{UPD}。{SIDE}；{TALK}。视觉中心是模特身上的外套","版型","looks good at work, and on the weekend too"),
 hrow(7,"12-15秒",S,M,CTA(UPD,"灰色"),"多色下单","Black, navy or gray, tap below and pick yours."),
],"酒红色","黑色工装长裤","棕色工装靴",ZUP,"拉链一开始敞开","帽子一直搭在背后",h="灰色")
def single(p): return p.replace("场景一：","场景：").replace("| 序号 | 时间 | 场景 |","| 序号 | 时间 |").replace("秒 | 场景一 |","秒 |")
os.makedirs("/tmp/out",exist_ok=True)
for n,x in ((605,A),(606,B),(607,C)):
    x=x.replace(TALK,"模特眼睛看着镜头；"+FACE) if n==607 else x
    x=lock_wear(x); x=single(x) if n==607 else x
    open(f"/tmp/out/{n}.txt","w",encoding="utf-8").write(x+"\n"); print(n,len(x))
