# 五色加绒运动裤：578/579 一镜到底，580 分段硬切单场景（用户 12-28 发）；公用部分读 方案515-517.py
import os
HERE=os.path.dirname(os.path.abspath(__file__)); __file__=os.path.join(HERE,"方案578-580.py")
exec(open(os.path.join(HERE,"方案515-517.py"),encoding="utf-8").read().split("A=build(")[0])
END="说完笑着点一下头的那一刻，视频结束。视觉中心是模特腿上的裤子"
PT=f"模特用食指依次点一下两侧胯前的两个拉链口袋，口袋拉链都拉着；{FACE}。视觉中心是拉链口袋"
PAT=f"模特两只手的手掌同时在两侧胯前的拉链口袋上拍两下，口袋拉链都拉着；{FACE}。视觉中心是拉链口袋"
unverified("两只手拍两侧胯前口袋（579）；倒完水把杯子放到木箱上（579）")
A=build("方案578-雪坡彩色雪橇-拍雪开头-军绿色加绒运动裤-15秒","军绿色","@=军绿色裤子正面","冬天晴朗的白天，雪坡脚下，后面雪地上插着一排红、黄、蓝色的雪橇，雪地上有滑道印和脚印；","军绿色加绒束脚运动裤","四十五岁左右的美国男人，声音沉稳带笑",[
 row(1,M,"手持，轻轻晃",f"模特穿着军绿色长裤和靴子站着，镜头左边那条大腿前面沾着一片白雪；模特用镜头左边那只手的手掌在这片雪上从上往下拍两下，拍完以后雪全部掉下去，面料还是干的；{FACE}。视觉中心是大腿上的雪","防泼水","Got snow on your legs? Two pats and it's gone, still dry"),
 row(2,"近景，膝盖到靴子","手持，往前走近",f"{FLIP}。视觉中心是翻开的{F}","加绒",None),
 row(3,M,"手持，往后退一步",f"{PINCH}；{FACE}。视觉中心是捏起的面料","里绒外压纹","thick soft fleece inside, and this tough textured fabric on the outside"),
 row(4,M,"手持，轻轻晃",PT,"拉链口袋","zip pockets here and here, so nothing falls out on the hill"),
 row(5,"全身","手持，往后退两步",FULL,"版型","roomy leg, snug cuffs, easy to run around in"),
 row(6,"全身","手持，轻轻晃",f"{TALK}，{END}","下单","Taking the kids sledding this winter? Grab a pair right here."),
],"酒红色","棕色雪地靴","靴口")
B=build("方案579-湖边水上船屋-大腿倒水开头-灰色加绒运动裤-15秒","灰色","@=灰色裤子正面","冬天晴朗的白天，湖边的木栈道上，后面是一排红、蓝、黄色的水上木板房，模特身旁放着一个齐腰高的木箱，木板上有残雪和脚印；","灰色加绒束脚运动裤","五十岁左右的美国男人，声音低沉有劲",[
 row(1,M,"手持，轻轻晃",f"模特穿着灰色长裤和靴子站着，镜头右边那只手拿着透明塑料杯，从镜头左边那条大腿上方十厘米往大腿外侧倒一点水，水变成一颗颗水珠滚下去，面料还是干的；倒完把杯子放在旁边的木箱上；{FACE}。视觉中心是大腿","防泼水","Spill water on these pants, and it just rolls right off"),
 row(2,"近景，膝盖到靴子","手持，往前走近",f"{FLIP}。视觉中心是翻开的{F}","加绒",None),
 row(3,M,"手持，往后退一步",f"{PINCH}；{FACE}。视觉中心是捏起的面料","里绒外压纹","fleece all the way down inside, and a tough textured shell outside"),
 row(4,M,"手持，轻轻晃",PAT,"拉链口袋","both pockets zip shut, so your phone stays right where it is"),
 row(5,"全身","手持，往后退两步",FULL,"版型","loose enough to move in, and snug at the ankle"),
 row(6,"全身","手持，轻轻晃",f"{TALK}，{END}","下单","Living by the water gets cold, so get a pair below."),
],"黑色","黑色马丁靴","靴口").replace("道具：无。","道具：透明塑料杯，一开始已经在模特手里，倒完水放在旁边的木箱上，之后一直留在木箱上。")
S="场景一"
C=build("方案580-滑板店-裤脚按绒特写开头-黑色加绒运动裤-15秒","黑色","@=黑色裤子正面；@=蓝色裤子正面",[
 "场景一：冬天的白天，滑板店里面，墙上挂着一排红、黄、蓝、绿色的滑板，旁边一张木凳，木地板上有轮子印；"+LIGHT,CUT.replace("全片分段硬切，","全片分段硬切，都在同一个地方拍，")],NAME.format("黑色","蓝色"),"三十五岁左右的美国男人，声音爽快有劲",[
 hrow(1,"0-2.5秒",S,"特写，小腿到鞋",f"视觉中心是翻开的{F}。模特穿着黑色长裤和运动鞋，坐在木凳上，镜头左边那条裤腿的裤脚已经翻开到小腿中间，{F}朝着镜头；模特一只手手掌平平地按进{F}里，按下去陷进去，松手又鼓回来","绒厚","Look at how thick the fleece is in these pants"),
 hrow(2,"2.5-4.5秒",S,"特写，大腿","模特站着，裤脚已经翻回原样，束脚口收在鞋口上面。"+TEX,"斜条压纹","and the outside's a tough, textured fabric"),
 hrow(3,"4.5-6秒",S,"特写，胯前",POCK,"拉链口袋","with zip pockets on both hips"),
 hrow(4,"6-8秒",S,M,HOLD("蓝色"),"多色","I'm wearing the black, here's the blue"),
 hrow(5,"8-10秒",S,"特写，脚踝","视觉中心是束脚口。"+CUFF("鞋口"),"束脚挡风","snug cuffs keep the cold air out"),
 hrow(6,"10-12秒",S,"全身",FULL,"版型","plenty of room to skate, walk, or just hang out"),
 hrow(7,"12-15秒",S,M,CTA("蓝色"),"多色下单","Five colors, one warm pair of pants, tap below for yours."),
],"芥末黄色","白色运动鞋","鞋口",hold="蓝色")
def single(p): return p.replace("场景一：","场景：").replace("| 序号 | 时间 | 场景 |","| 序号 | 时间 |").replace("秒 | 场景一 |","秒 |")
os.makedirs("/tmp/out",exist_ok=True)
for n,x in ((578,A),(579,B),(580,C)):
    x=x.replace(TALK,"模特眼睛看着镜头；"+FACE) if n==580 else x
    x=lock_wear(x).replace("模特站直，模特往","模特站直，往"); x=single(x) if n==580 else x
    open(f"/tmp/out/{n}.txt","w",encoding="utf-8").write(x+"\n"); print(n,len(x))
