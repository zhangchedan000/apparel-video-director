# 四色连帽加绒外套：620/621 一镜到底，622 分段硬切单场景（用户 12-30 发）；公用部分读 方案512-514.py
import os
HERE=os.path.dirname(os.path.abspath(__file__)); __file__=os.path.join(HERE,"方案620-622.py")
exec(open(os.path.join(HERE,"方案512-514.py"),encoding="utf-8").read().split("A=build(")[0])
HOOD=action("戴帽子")
A=build("方案620-雪后乡间红色廊桥-一拉到底露绒开头-黑色连帽加绒外套-15秒","黑色","@=黑色外套正面","冬天晴朗的白天，雪后的乡间，后面是一座红色木廊桥，路边码着几捆金黄色草捆，雪地上有车辙和脚印；","黑色连帽加绒外套","五十岁左右的美国男人，声音低沉有劲",[
 row(1,M,"手持，轻轻晃",f"模特穿着长裤和靴子，外套拉链拉在胸口。{DOWN}；两片前襟松开，露出里面的{F}；{FACE}。视觉中心是露出来的绒","拉开露绒","One pull on this zipper, and it's fleece all over"),
 row(2,"中景","手持，往前走近",f"{O}。{OPEN}；{FACE}。视觉中心是两边的{F}","整片加绒","look, both sides, thick and soft right down to the hem"),
 row(3,"中景","手持，轻轻晃",f"{O}。{R}；{FACE}","绒厚","my hand sinks in, and it springs right back up"),
 row(4,M,"手持，往后退一步",f"{O}。{HOOD}；{FACE}。视觉中心是戴好的帽子","帽子","too windy out? the hood's right there"),
 row(5,"中近景，头顶到胸口","手持，轻轻晃",f"{O}，帽子戴着。{CORD}；{FACE}。视觉中心是银色绳头","帽绳","pull these cords tight and your ears stay warm"),
 row(6,"全身","手持，往后退两步",f"{O}，帽子戴着。{TALK}，{END}","下单","Long winter out here, so grab this jacket, link's below."),
],"墨绿色","浅蓝色牛仔长裤","棕色徒步靴","外套拉开以后前面的拉链一直完全敞开，整条前拉链只有一个拉链头，停在下摆底端；帽子戴上以后一直戴着；",start="拉链拉在胸口")
B=build("方案621-河边彩色皮划艇-袖子倒水开头-灰色连帽加绒外套-15秒","灰色","@=灰色外套正面","冬天晴朗的白天，河边，后面木架上整齐放着红、蓝、绿色的皮划艇，模特身旁放着一个齐腰高的黄色木箱，地上有残雪和脚印；","灰色连帽加绒外套","四十岁左右的美国男人，声音爽朗",[
 row(1,M,"手持，轻轻晃",f"模特穿着长裤和靴子，{O}。模特镜头左边那只手臂平伸，镜头右边那只手拿着透明塑料杯，从袖子上方十厘米往前臂外侧倒一点水，水变成一颗颗水珠滚下去；倒完把杯子放在旁边的木箱上；{FACE}。视觉中心是袖子","防泼水","See that? Water hits the sleeve and rolls right off"),
 row(2,"中景","手持，往前走近",f"{O}。{R}；{FACE}","绒厚","inside it's all fleece, and it's thick"),
 row(3,"中景","手持，轻轻晃",f"{O}。{L}；{FACE}","两边都有绒","this side as well, nice and soft to the touch"),
 row(4,M,"手持，往后退一步",f"{ZIP}；{FACE}。视觉中心是拉好的外套","拉上挡风","zip it up, and the wind can't get through"),
 row(5,"全身","手持，往后退两步",f"{UPD}。{SIDE}；{TALK}。视觉中心是模特身上的外套","版型","room for a sweatshirt under it, and still looks neat"),
 row(6,"全身","手持，轻轻晃",f"{UPD}。{TALK}，{END}","下单","By the river in this cold? Get yours right here."),
],"藏蓝色","黑色工装长裤","黑色马丁靴",ZUP).replace("道具：无。","道具：透明塑料杯，一开始已经在模特手里，倒完水放在旁边的木箱上，之后一直留在木箱上。")
S="场景一"
C=build("方案622-帽子店-按绒特写开头-棕色连帽加绒外套-15秒","棕色","@=棕色外套正面；@=蓝色外套正面",[
 "场景一：冬天的白天，帽子店里面，木板墙上整齐挂满红、黄、蓝、绿色的毛线帽，旁边一张木柜台，木地板上有磨痕；"+LIGHT,CUT.replace("全片分段硬切，","全片分段硬切，都在同一个地方拍，")],NAME.format("棕色","蓝色"),"三十五岁左右的美国男人，声音爽快有劲",[
 hrow(1,"0-2秒",S,"特写，翻开的前襟",f"视觉中心是{F}。模特穿着长裤和靴子，{O}，镜头左边那片前襟翻开着，翻开那一面朝着镜头；模特一只手手掌平平地按进{F}里，按下去陷进去，松手又鼓回来","绒厚","Put your hand on this, that's some thick fleece"),
 hrow(2,"2-4.5秒",S,M,f"{O}。{OPEN}；{FACE}。视觉中心是两边的{F}","整片加绒","and it's lined on both sides, all the way down"),
 hrow(3,"4.5-6.5秒",S,M,HOLD("蓝色"),"多色","brown's on me, and here's the blue"),
 hrow(4,"6.5-8秒",S,"特写，袖口",f"视觉中心是袖口。{O}。袖口的罗纹收口贴着手腕，斜条压纹清楚","袖口挡风","ribbed cuffs, so no draft"),
 hrow(5,"8-10秒",S,"中近景，头顶到腰",f"{ZIP}；{FACE}。视觉中心是拉好的外套","拉上挡风","zip it up when you head outside"),
 hrow(6,"10-12秒",S,"全身",f"{UPD}。{SIDE}；{TALK}。视觉中心是模特身上的外套","版型","wear it to work, the store, wherever"),
 hrow(7,"12-15秒",S,M,CTA("蓝色"),"多色下单","There's four colors, tap below and pick the one you want."),
],"黑色","深灰色牛仔长裤","棕色工装靴",ZUP,hold="蓝色")
def single(p): return p.replace("场景一：","场景：").replace("| 序号 | 时间 | 场景 |","| 序号 | 时间 |").replace("秒 | 场景一 |","秒 |")
os.makedirs("/tmp/out",exist_ok=True)
for n,x in ((620,A),(621,B),(622,C)):
    x=x.replace(TALK,"模特眼睛看着镜头；"+FACE) if n==622 else x
    x=lock_wear(x); x=single(x) if n==622 else x
    open(f"/tmp/out/{n}.txt","w",encoding="utf-8").write(x+"\n"); print(n,len(x))
