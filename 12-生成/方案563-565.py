# CLAW 毛里连帽外套：563/564 一镜到底，565 分段硬切单场景（用户 12-27 发）；公用部分读 方案527-529.py
import os
HERE=os.path.dirname(os.path.abspath(__file__)); __file__=os.path.join(HERE,"方案563-565.py")
exec(open(os.path.join(HERE,"方案527-529.py"),encoding="utf-8").read().split("A=build(")[0])
END="说完笑着点一下头的那一刻，视频结束。视觉中心是模特身上的外套"
SIDE="模特往镜头左边侧过身，再转回正面"
A=build("方案563-雪山观景台-翻前襟按绒毛开头-蓝色毛里连帽外套-15秒","藏蓝色","蓝色","冬天晴朗的白天，雪山公路边的观景台，后面停着一辆红色越野车，旁边一道黄色护栏，雪地上有车辙和脚印；","四十岁左右的美国男人，声音爽朗",[
 row(1,"中景","手持，轻轻晃",f"模特穿着长裤和靴子，{O}。{Lc}；{FACE}。视觉中心是{F}","绒毛厚","Watch my fingers disappear, that's how thick this lining is"),
 row(2,"中景","手持，往前走近",f"{O}。{Rc}；{FACE}","暗袋","other side too, plus a red hidden pocket for your wallet"),
 row(3,M,"手持，往后退一步",f"{O}。{HOOD}；{FACE}。视觉中心是戴好的帽子","帽子","wind gets rough up here, so hood goes up"),
 row(4,M,"手持，轻轻晃",f"{O}，帽子戴着。模特用食指依次点一下两侧腰部的两个拉链口袋，口袋拉链都拉着；{FACE}。视觉中心是腰部拉链口袋","拉链口袋","two zip pockets for your keys and phone"),
 row(5,"全身","手持，往后退两步",f"{O}，帽子戴着。{SIDE}；{TALK}。视觉中心是模特身上的外套","版型","and it's not bulky, even behind the wheel"),
 row(6,"全身","手持，轻轻晃",f"{O}，帽子戴着。{TALK}，{END}","下单","Heading for the mountains? Get this jacket first, link's below."),
],"酒红色","黑色工装长裤","棕色雪地靴","外套前面的拉链全程完全敞开，整条前拉链只有一个拉链头，停在下摆底端；","拉链敞开","帽子戴上以后一直戴着")
B=build("方案564-港口码头-一拉到底露绒毛开头-灰色毛里连帽外套-15秒","灰色","灰色","冬天晴朗的白天，港口码头，后面一台黄色大吊车，岸边一排蓝色缆桩，水泥地上有水印和轮胎印；","五十岁左右的美国男人，声音低沉有劲",[
 row(1,M,"手持，轻轻晃",f"模特穿着长裤和靴子，外套拉链拉在胸口。{DOWN}；两片前襟松开，露出{F}；{FACE}。视觉中心是露出来的绒毛","拉开露绒毛","Just a gray jacket, nothing special, right? Now look inside"),
 row(2,"中景","手持，往前走近",f"{O}。{Rc}；{FACE}","暗袋","thick striped plush, and there's a red hidden pocket"),
 row(3,"中景","手持，轻轻晃",f"{O}。{Lc}；{FACE}","两边都有绒毛","press this side, it's just as soft and warm"),
 row(4,M,"手持，往后退一步",f"{UP}；{FACE}。视觉中心是立起来的高领","高领挡风","zip it back up, and the tall collar blocks the wind"),
 row(5,"全身","手持，往后退两步",f"{UPD}。{SIDE}；{TALK}。视觉中心是模特身上的外套","版型","sits at the hip, easy to work in"),
 row(6,"全身","手持，轻轻晃",f"{UPD}。{TALK}，{END}","下单","If your job's outside, you need this one, grab it below."),
],"墨绿色","深蓝色牛仔长裤","棕色工装靴","外套敞开的时候前面的拉链完全敞开，整条前拉链只有一个拉链头，停在下摆底端；","拉链拉在胸口","帽子一直搭在背后")
S="场景一"
C=build("方案565-汽车配件店-红色暗袋特写开头-黑色毛里连帽外套-15秒","黑色","黑色",[
 "场景一：冬天的白天，汽车配件店里面，一排红色工具柜，后面架子上整齐摆满蓝色和黄色的工具箱，水泥地上有轮胎印；"+LIGHT,CUT.replace("全片分段硬切，","全片分段硬切，都在同一个地方拍，")],"三十五岁左右的美国男人，声音爽快有劲",[
 hrow(1,"0-2秒",S,"特写，翻开的前襟",f"视觉中心是红色暗袋。模特穿着长裤和靴子，{O}，镜头右边那片前襟翻开着，翻开那一面朝着镜头；模特一只手的食指指着这条红色拉链暗袋，红色暗袋的拉链拉着，拉链头在最上面，周围是{F}","隐藏暗袋","Bet you didn't see this red hidden pocket coming"),
 hrow(2,"2-3.5秒",S,"特写，翻开的前襟",PR(),"绒毛厚","and it's thick plush all around"),
 hrow(3,"3.5-5.5秒",S,M,HOLD(O,"蓝色"),"多色","I went with black, but navy's nice too"),
 hrow(4,"5.5-8秒",S,"中近景，头顶到腰",f"{UP}；{FACE}。视觉中心是立起来的高领","高领挡风","zip it up, and that collar keeps your neck warm"),
 hrow(5,"8-9.5秒",S,"特写，腰部口袋",f"视觉中心是腰部口袋。{UPD}。镜头左边那个腰部口袋在画面中间，口袋拉链拉着，模特的手不碰口袋","拉链口袋","two zip pockets outside too"),
 hrow(6,"9.5-12秒",S,"全身",FULL(UPD),"上身效果","cold garage or cold street, it does the job"),
 hrow(7,"12-15秒",S,M,CTA(UPD,"蓝色"),"多色下单","Black, navy or gray, go pick yours right here."),
],"芥末黄色","深灰色牛仔长裤","黑色马丁靴",ZUP,"拉链敞开","帽子一直搭在背后",h="蓝色")
def single(p): return p.replace("场景一：","场景：").replace("| 序号 | 时间 | 场景 |","| 序号 | 时间 |").replace("秒 | 场景一 |","秒 |")
os.makedirs("/tmp/out",exist_ok=True)
for n,x in ((563,A),(564,B),(565,C)):
    x=x.replace(TALK,"模特眼睛看着镜头；"+FACE) if n==565 else x
    x=lock_wear(x); x=single(x) if n==565 else x
    open(f"/tmp/out/{n}.txt","w",encoding="utf-8").write(x+"\n"); print(n,len(x))
