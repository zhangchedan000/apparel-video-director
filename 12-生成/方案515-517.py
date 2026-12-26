# 五色加绒运动裤：515/517 照3k分段硬切+多色结尾，516 照458一镜到底（用户 12-23 发）
import sys, os; sys.path.insert(0, os.path.dirname(__file__))
from 拼提示词 import *
MIC=fixed("隐藏麦"); FAST=fixed("快节奏"); CAM=fixed("运镜")
VC=fixed("视觉中心").replace("；画面下面四分之一拍到的只是腿、靴子或地面","")
FACE="模特的脸一直在画面里，对着镜头说话"; TALK="模特眼睛看着镜头，张嘴对着镜头说话"
TOP="画质：用相机拍摄的真实视频，4K高清画质，细节丰富；模特无美颜、无滤镜，脸部皮肤和衣服面料的纹理真实清晰。"
LIGHT="光线明亮，光从拍摄的人身后斜着照过来，照亮模特和衣服；不管镜头怎么动、从哪个角度拍，镜头都不对着太阳、灯和窗户，光一直照在模特和衣服上，画面里没有光晕。"
CUT="镜头：全片分段硬切，每个镜头机位固定、平视，不推不拉，像真人拿着相机拍的，带一点自然的手持感；每个镜头只展示一件事；"+VC
F="米色短绒"; FLIP=action("翻裤脚").replace("米色绒",F); PINCH=action("捏面料（裤子）")
SIDE="模特往镜头左边侧过身，再转回正面"; M="中景，头顶到膝盖"
T=["0-2.5秒","2.5-5秒","5-7.5秒","7.5-10秒","10-12.5秒","12.5-15秒"]
def v(x): return "{"+x+"}" if x else "无"
def row(n,shot,cam,act,sell,vo): return f"| {n} | {T[n-1]} | {shot} | {cam} | {act} | {sell} | {v(vo)} |"
def hrow(n,t,sc,shot,act,sell,vo): return f"| {n} | {t} | {sc} | {shot} | {act} | {sell} | {v(vo)} |"
def build(t,c,refs,scene,name,voice,rows,top,shoe,mouth,hold=None):
    hard=hold is not None
    head=[t,TOP,"参考图：@=模特；"+refs+"；@=裤子内里，严格按照参考图上衣服的细节生成"]+(scene if hard else ["场景："+scene+LIGHT+VC+CAM])
    v2="，特写镜头里看不到脸，口播接着说不停" if hard else ""
    cols="| 序号 | 时间 | 场景 | 景别 | 画面动作 | 展示的卖点 | 口播原文 |" if hard else "| 序号 | 时间 | 景别 | 机位/运镜 | 画面动作 | 展示的卖点 | 口播原文 |"
    pace="模特动作流畅利落，没有慢动作，一个镜头做完马上硬切下一个；口播从第一个字到最后一个字连着说，中间没有停顿；" if hard else FAST
    tail=f"{hold}款只在模特手里的衣架上；" if hard else ""
    return "\n".join(head+[
    f"模特：就是模特参考图里的这个男人，长相不变。模特上身穿一件宽松的{top}长袖圆领卫衣；下身先穿黑色贴身薄秋裤，外面穿{c}款加绒束脚运动长裤，裤腿盖到脚踝，束脚口收在{mouth}上面，脚上穿{shoe}。",
    f"产品：{name}：斜条压花面料，表面一道道斜着的短压纹，防泼水；裤腿宽松，裤脚是罗纹束脚口；裤脚翻开那一面是一整层{F}，又密又软；两侧胯前各一个斜开的拉链口袋，拉链布带上有NEW SPORT字样。",
    "道具：无。",
    f"声音：{voice}，音量适中，全片音量不变；{MIC}；美式英语口播，语速偏快，约1.3倍语速{v2}；全片只有模特一个人在说话；无背景音乐。",
    "分镜脚本：",cols]+rows+[
    "约束：整体动作节奏是正常速度的1.1到1.2倍，"+pace+f"全片只有模特一个人，长相不变；全片只有模特一个人在说话，所有台词都是模特说的；模特腿上的裤子全程是{c}长裤，和参考图一样不变形；整条裤子只有两侧胯前这两个拉链口袋，拉链一直拉着；{tail}全片出现的字只有口袋拉链布带上的NEW SPORT。"])
NAME="加绒束脚运动裤，{}和{}两条款式完全一样"
TEX="视觉中心是斜条压纹。"+PINCH
POCK="视觉中心是拉链口袋。镜头左边胯前那条带NEW SPORT字的拉链口袋在画面中间，拉链拉着，NEW SPORT字样清楚；模特的手不碰口袋"
def CUFF(m): return f"模特用拇指食指捏住镜头左边那条裤腿的罗纹束脚口，往外拉开一指宽，松手后弹回去贴住脚踝，收在{m}上面"
unverified("束脚口拉开弹回（486 用过）"); unverified("坐着手按翻开的裤脚（492 用过）"); unverified("拍大腿上的雪（原表 拍雪 换成镜头方向）")
def HOLD(h): return f"模特双手举着衣架上的{h}款裤子放在胸前，正面朝着镜头；{TALK}。视觉中心是手里的{h}款"
def CTA(h): return f"模特双手举着衣架上的{h}款裤子放在胸前，正面朝着镜头；{TALK}，说完笑着点一下头，视频结束。视觉中心是手里的{h}款"
FULL=f"模特站直，{SIDE}；{TALK}。视觉中心是模特腿上的裤子"
A=build("方案515-滑雪圈乐园-按绒特写开头-蓝色加绒运动裤-15秒","蓝色","@=蓝色裤子正面；@=灰色裤子正面",[
 "场景一：冬天晴朗的白天，滑雪圈乐园的山脚下，雪地上堆着几个红、黄、蓝色的大雪圈，旁边一道橙色围栏，雪地上有滑道印和脚印；"+LIGHT,
 "场景二：乐园的租借木屋外墙前，木板墙上挂满红、黄、绿色的雪圈；光同样从拍摄的人身后照过来。",CUT],NAME.format("蓝色","灰色"),"四十岁左右的美国男人，声音爽朗",[
 hrow(1,"0-2秒","场景一","特写，小腿到靴子",f"视觉中心是翻开的{F}。模特穿着蓝色长裤和雪地靴，坐在红色雪圈上，镜头左边那条裤腿的裤脚已经翻开到小腿中间，{F}朝着镜头；模特一只手手掌平平地按进{F}里，按下去陷进去，松手又鼓回来","加绒","Check this out, these pants are all fleece inside"),
 hrow(2,"2-4秒","场景二",M,HOLD("灰色"),"多色","they also come in this clean gray"),
 hrow(3,"4-5.5秒","场景一","特写，大腿",TEX,"斜条压纹","tough diagonal texture outside"),
 hrow(4,"5.5-7秒","场景一","特写，胯前",POCK,"拉链口袋","zip pockets on both hips"),
 hrow(5,"7-9秒","场景一","特写，脚踝","视觉中心是束脚口。"+CUFF("靴口"),"束脚","and snug cuffs, so the snow stays out"),
 hrow(6,"9-12秒","场景一","全身",FULL,"上身效果","I can stand out here with the kids all afternoon and stay warm"),
 hrow(7,"12-15秒","场景二",M,CTA("灰色"),"多色下单","Five colors to pick from, tap below and grab a pair."),
],"酒红色","棕色雪地靴","靴口",hold="灰色")
B=build("方案516-蓝色木屋车道-拍雪开头-黑色加绒运动裤-15秒","黑色","@=黑色裤子正面","冬天晴朗的白天，一座蓝色木屋门前的车道，路边堆着铲好的雪，雪堆上插着一把黄色雪铲，旁边立着一个红色信箱，地上有车辙和脚印；","黑色加绒束脚运动裤","五十岁左右的美国男人，声音低沉有劲",[
 row(1,M,"手持，轻轻晃",f"模特穿着黑色长裤和靴子站着，镜头左边那条大腿前面沾着一片白雪；模特用镜头左边那只手的手掌在这片雪上从上往下拍两下，拍完以后雪全部掉下去，面料还是干的；{FACE}。视觉中心是大腿上的雪","防泼水","Snow on your pants? Two quick pats and it's gone, still dry"),
 row(2,"近景，膝盖到靴子","手持，往前走近",f"{FLIP}。视觉中心是翻开的{F}","加绒",None),
 row(3,M,"手持，往后退一步",f"{PINCH}；{FACE}。视觉中心是捏起的面料","斜条压纹","soft thick fleece inside, and a tough textured fabric on the outside"),
 row(4,M,"手持，轻轻晃",f"模特用食指依次点一下两侧胯前的两个拉链口袋，口袋拉链都拉着；{FACE}。视觉中心是拉链口袋","拉链口袋","zip pockets here and here, so your keys won't fall out"),
 row(5,"全身","手持，往后退两步",FULL,"版型","roomy up top for moving around, and snug at the ankle"),
 row(6,"全身","手持，轻轻晃",f"{TALK}，说完笑着点一下头的那一刻，视频结束。视觉中心是模特腿上的裤子","下单","Shoveling snow or walking the dog, wear these, link's below."),
],"墨绿色","棕色工装靴","靴口")
C=build("方案517-自行车店-束脚回弹开头-军绿色加绒运动裤-15秒","军绿色","@=军绿色裤子正面；@=棕色裤子正面",[
 "场景一：冬天晴朗的白天，自行车店门口，橙色砖墙边停着红、绿、黄色的三辆自行车，人行道上有残雪和车轮印；"+LIGHT,
 "场景二：自行车店里面，白色墙上挂着一排红、黄、蓝色的车架，旁边一张蓝色工作台；店里明亮均匀，光同样从拍摄的人身后照过来。",CUT],NAME.format("军绿色","棕色"),"三十五岁左右的美国男人，声音爽快有劲",[
 hrow(1,"0-2秒","场景一","特写，脚踝","视觉中心是束脚口。模特穿着军绿色长裤和白色运动鞋。"+CUFF("鞋口"),"束脚挡风","See how these cuffs snap back? No cold air gets in"),
 hrow(2,"2-4秒","场景二",M,HOLD("棕色"),"多色","they come in this brown too"),
 hrow(3,"4-7秒","场景一","近景，膝盖到鞋",f"视觉中心是翻开的{F}。"+FLIP.replace("靴口","鞋口"),"加绒","roll the leg up and it's soft cream fleece all the way through"),
 hrow(4,"7-8.5秒","场景一","特写，大腿",TEX,"斜条压纹","tough textured fabric outside"),
 hrow(5,"8.5-10秒","场景一","特写，胯前",POCK,"拉链口袋","zip pockets for your phone"),
 hrow(6,"10-12秒","场景一","全身",FULL,"上身效果","roomy enough to ride in all winter"),
 hrow(7,"12-15秒","场景二",M,CTA("棕色"),"多色下单","Five colors, one warm pair of pants, go pick yours right here."),
],"藏蓝色","白色运动鞋","鞋口",hold="棕色")
os.makedirs("/tmp/out",exist_ok=True)
for n,x in ((515,A),(516,B),(517,C)): open(f"/tmp/out/{n}.txt","w",encoding="utf-8").write(lock_wear(x)+"\n"); print(n,len(x))
