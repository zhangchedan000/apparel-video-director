# 五色加绒运动裤：623/624 一镜到底，625 分段硬切单场景（用户 12-30 发）；公用部分读 方案599-601.py
import os
HERE=os.path.dirname(os.path.abspath(__file__)); __file__=os.path.join(HERE,"方案623-625.py")
exec(open(os.path.join(HERE,"方案599-601.py"),encoding="utf-8").read().split('A=build("方案599')[0])
A=build("方案623-帆船码头-大腿倒水开头-军绿色加绒运动裤-15秒","军绿色","@=军绿色裤子正面","冬天晴朗的白天，帆船码头，后面停着几条帆船，船帆是红、黄、蓝色，模特身旁放着一个齐腰高的木箱，木栈道上有残雪和水印；","军绿色加绒束脚运动裤","五十岁左右的美国男人，声音低沉有劲",[
 row(1,M,"手持，轻轻晃",f"模特穿着军绿色长裤和靴子站着，镜头右边那只手拿着透明塑料杯，从镜头左边那条大腿上方十厘米往大腿外侧倒一点水，水变成一颗颗水珠滚下去，面料还是干的；倒完把杯子放在旁边的木箱上；{FACE}。视觉中心是大腿","防泼水","Splash some water on, see, it rolls off these pants"),
 row(2,"近景，膝盖到靴子","手持，往前走近",f"{FLIP}。视觉中心是翻开的{F}","加绒",None),
 row(3,M,"手持，往后退一步",f"{PINCH}；{FACE}。视觉中心是捏起的面料","里绒外压纹","there's thick fleece on the inside, and a tough textured fabric outside"),
 row(4,M,"手持，轻轻晃",PT,"拉链口袋","zip pocket here, zip pocket here, so your phone stays put"),
 row(5,"全身","手持，往后退两步",FULL,"版型","plenty of room in the leg, and snug at the ankle"),
 row(6,"全身","手持，轻轻晃",f"{TALK}，{END}","下单","Cold out on the dock? Grab a pair of these, link's below."),
],"黑色","棕色工装靴","靴口").replace("道具：无。","道具：透明塑料杯，一开始已经在模特手里，倒完水放在旁边的木箱上，之后一直留在木箱上。")
B=build("方案624-雪后牧场红色风车-拍雪开头-黑色加绒运动裤-15秒","黑色","@=黑色裤子正面","冬天晴朗的白天，雪后的牧场，后面是一座红色大风车，旁边码着几个金黄色圆草捆，雪地上有车辙和脚印；","黑色加绒束脚运动裤","四十五岁左右的美国男人，声音沉稳带笑",[
 row(1,M,"手持，轻轻晃",f"模特穿着黑色长裤和靴子站着，镜头左边那条大腿前面沾着一片白雪；模特用镜头左边那只手的手掌在这片雪上从上往下拍两下，拍完以后雪全部掉下去，面料还是干的；{FACE}。视觉中心是大腿上的雪","防泼水","Snow all over my leg? Two pats, and it's still dry"),
 row(2,"近景，膝盖到靴子","手持，往前走近",f"{FLIP}。视觉中心是翻开的{F}","加绒",None),
 row(3,M,"手持，往后退一步",f"{PINCH}；{FACE}。视觉中心是捏起的面料","里绒外压纹","it's soft fleece inside, with a tough textured fabric on the outside"),
 row(4,M,"手持，轻轻晃",PAT,"拉链口袋","both of these pockets zip, so my keys don't fall out"),
 row(5,"全身","手持，往后退两步",FULL,"版型","loose through the leg, so you can bend and lift"),
 row(6,"全身","手持，轻轻晃",f"{TALK}，{END}","下单","Doing chores in the snow? You need these, get them right here."),
],"墨绿色","棕色雪地靴","靴口")
S="场景一"
C=build("方案625-毛线店-裤脚按绒特写开头-蓝色加绒运动裤-15秒","蓝色","@=蓝色裤子正面；@=灰色裤子正面",[
 "场景一：冬天的白天，毛线店里面，木架上整齐摆满红、黄、蓝、绿色的毛线团，旁边一张木凳，木地板上有磨痕；"+LIGHT,CUT.replace("全片分段硬切，","全片分段硬切，都在同一个地方拍，")],NAME.format("蓝色","灰色"),"三十五岁左右的美国男人，声音爽快有劲",[
 hrow(1,"0-2.5秒",S,"特写，小腿到鞋",f"视觉中心是翻开的{F}。模特穿着蓝色长裤和运动鞋，坐在木凳上，镜头左边那条裤腿的裤脚已经翻开到小腿中间，{F}朝着镜头；模特一只手手掌平平地按进{F}里，按下去陷进去，松手又鼓回来","绒厚","Press into these pants, that's fleece, and it's thick"),
 hrow(2,"2.5-4.5秒",S,"特写，大腿","模特站着，裤脚已经翻回原样，束脚口收在鞋口上面。"+TEX,"斜条压纹","outside, a tough fabric with this diagonal texture"),
 hrow(3,"4.5-6秒",S,"特写，胯前",POCK,"拉链口袋","zip pockets on the left and right"),
 hrow(4,"6-8秒",S,M,HOLD("灰色"),"多色","got the blue on, and here's the gray"),
 hrow(5,"8-10秒",S,"特写，脚踝","视觉中心是束脚口。"+CUFF("鞋口"),"束脚挡风","the cuff snaps back, no cold gets in"),
 hrow(6,"10-12秒",S,"全身",FULL,"版型","wear them around the house, or out"),
 hrow(7,"12-15秒",S,M,CTA("灰色"),"多色下单","Comes in five colors, tap below and grab your pair."),
],"酒红色","白色运动鞋","鞋口",hold="灰色")
def single(p): return p.replace("场景一：","场景：").replace("| 序号 | 时间 | 场景 |","| 序号 | 时间 |").replace("秒 | 场景一 |","秒 |")
os.makedirs("/tmp/out",exist_ok=True)
for n,x in ((623,A),(624,B),(625,C)):
    x=x.replace(TALK,"模特眼睛看着镜头；"+FACE) if n==625 else x
    x=lock_wear(x).replace("模特站直，模特往","模特站直，往"); x=single(x) if n==625 else x
    open(f"/tmp/out/{n}.txt","w",encoding="utf-8").write(x+"\n"); print(n,len(x))
