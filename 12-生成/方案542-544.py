# 五色加绒运动裤：542/543 一镜到底，544 分段硬切单场景（用户 12-26 发）；公用部分读 方案515-517.py
import os
HERE=os.path.dirname(os.path.abspath(__file__)); __file__=os.path.join(HERE,"方案542-544.py")
exec(open(os.path.join(HERE,"方案515-517.py"),encoding="utf-8").read().split("A=build(")[0])
unverified("坐椅子、裤脚已翻开、手按绒（542 开头）")
END="说完笑着点一下头的那一刻，视频结束。视觉中心是模特腿上的裤子"
PT=f"模特用食指依次点一下两侧胯前的两个拉链口袋，口袋拉链都拉着；{FACE}。视觉中心是拉链口袋"
A=build("方案542-山谷露营地-坐着按绒开头-军绿色加绒运动裤-15秒","军绿色","@=军绿色裤子正面","冬天晴朗的白天，山谷里的露营地，草地上摆着红、蓝、黄色的三把折叠椅，后面一顶橙色帐篷，地上有残雪和脚印；","军绿色加绒束脚运动裤","五十岁左右的美国男人，声音低沉有劲",[
 row(1,"中景，头顶到靴子","手持，轻轻晃",f"模特穿着军绿色长裤和靴子，坐在红色折叠椅上，镜头左边那条裤腿的裤脚已经翻开到小腿中间，{F}朝着镜头；模特一只手手掌按进{F}里，抓两下；{FACE}。视觉中心是翻开的{F}","加绒","Freezing out here, but my legs feel great, look at this fleece"),
 row(2,"中景，头顶到靴子","手持，往后退一步",f"模特把裤脚翻回去，束脚口重新收在靴口上面，然后从椅子上站起来；{FACE}。视觉中心是束脚口","束脚挡风","cuffs fit snug, so no cold air gets in"),
 row(3,M,"手持，往前走近",f"{PINCH}；{FACE}。视觉中心是捏起的面料","斜条压纹","the outside is tough, with this diagonal texture"),
 row(4,M,"手持，轻轻晃",PT,"拉链口袋","zip pockets on both sides for your phone and keys"),
 row(5,"全身","手持，往后退两步",FULL,"版型","roomy leg, easy to move around in"),
 row(6,"全身","手持，轻轻晃",f"{TALK}，{END}","下单","Camping this winter? Pack a pair of these, link's below."),
],"酒红色","棕色徒步靴","靴口")
B=build("方案543-自家前院雪人旁-拍雪开头-蓝色加绒运动裤-15秒","蓝色","@=蓝色裤子正面","冬天晴朗的白天，自家前院，旁边一个围着红围巾的雪人，后面是白色房子的黄色大门，雪地上有脚印；","蓝色加绒束脚运动裤","四十岁左右的美国男人，声音爽朗",[
 row(1,M,"手持，轻轻晃",f"模特穿着蓝色长裤和靴子站着，镜头左边那条大腿前面沾着一片白雪；模特用镜头左边那只手的手掌在这片雪上从上往下拍两下，拍完以后雪全部掉下去，面料还是干的；{FACE}。视觉中心是大腿上的雪","防泼水","Snow all over your pants? Pat it off and you're still dry"),
 row(2,"近景，膝盖到靴子","手持，往前走近",f"{FLIP}。视觉中心是翻开的{F}","加绒",None),
 row(3,M,"手持，往后退一步",f"{PINCH}；{FACE}。视觉中心是捏起的面料","里绒外压纹","full fleece on the inside, and a tough textured fabric on the outside"),
 row(4,M,"手持，轻轻晃",PT,"拉链口袋","both pockets zip shut, so nothing gets lost in the snow"),
 row(5,"全身","手持，往后退两步",FULL,"版型","loose in the leg, and snug at the ankle"),
 row(6,"全身","手持，轻轻晃",f"{TALK}，{END}","下单","Build a snowman, stay all afternoon, grab a pair right here."),
],"芥末黄色","棕色雪地靴","靴口")
S="场景一"
POUR="视觉中心是大腿。模特穿着灰色长裤和靴子，镜头右边那只手拿着透明塑料杯，从镜头左边那条大腿上方十厘米往大腿外侧倒一点水，水变成一颗颗水珠滚下去"
WIPE="视觉中心是大腿。大腿上挂着几颗水珠，模特用手指一抹，水珠掉下去，面料还是干的"
C=build("方案544-渔市彩色箱子仓库-大腿倒水开头-灰色加绒运动裤-15秒","灰色","@=灰色裤子正面；@=棕色裤子正面",[
 "场景一：冬天的白天，渔市的仓库里，靠墙码着一摞摞红、蓝、黄色的塑料箱，旁边一辆绿色平板车，水泥地上有水印；"+LIGHT,CUT.replace("全片分段硬切，","全片分段硬切，都在同一个地方拍，")],NAME.format("灰色","棕色"),"三十五岁左右的美国男人，声音爽快有劲",[
 hrow(1,"0-2秒",S,"特写，大腿",POUR,"防泼水","Water on these pants? Watch it roll right off"),
 hrow(2,"2-3.5秒",S,"特写，大腿",WIPE,"防泼水","one wipe and it's dry"),
 hrow(3,"3.5-6.5秒",S,"特写，小腿到靴子",f"视觉中心是翻开的{F}。"+FLIP,"加绒","roll up the leg, and it's thick cream fleece all the way through"),
 hrow(4,"6.5-8秒",S,"特写，胯前",POCK,"拉链口袋","zip pockets on both hips"),
 hrow(5,"8-10秒",S,M,HOLD("棕色"),"多色","mine are gray, here's the brown"),
 hrow(6,"10-12秒",S,"全身",FULL,"上身效果","made for long cold shifts like this"),
 hrow(7,"12-15秒",S,M,CTA("棕色"),"多色下单","Five colors to choose from, tap below and get yours today."),
],"藏蓝色","黑色马丁靴","靴口",hold="棕色").replace("道具：无。","道具：透明塑料杯，在倒水那个镜头开始时已经在模特手里。")
def single(p): return p.replace("场景一：","场景：").replace("| 序号 | 时间 | 场景 |","| 序号 | 时间 |").replace("秒 | 场景一 |","秒 |")
os.makedirs("/tmp/out",exist_ok=True)
for n,x in ((542,A),(543,B),(544,C)):
    x=x.replace(TALK,"模特眼睛看着镜头；"+FACE) if n==544 else x
    x=lock_wear(x).replace("模特站直，模特往","模特站直，往"); x=single(x) if n==544 else x
    open(f"/tmp/out/{n}.txt","w",encoding="utf-8").write(x+"\n"); print(n,len(x))
