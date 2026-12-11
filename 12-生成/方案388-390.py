import sys, os; sys.path.insert(0, os.path.dirname(__file__))
from 拼提示词 import *
VC=fixed("视觉中心"); CAM=fixed("运镜"); QC=fixed("画质约束"); FAST=fixed("快节奏"); MIC=fixed("隐藏麦")
FLIP=action("翻裤脚"); PINCH=action("捏面料（裤子）"); POUR=action("倒水").replace("[镜头X边那条大腿 / 那边肩膀]","镜头左边那条大腿")
STOMP="模特原地用力跺两下脚，靴子边的雪被震起来，束脚口一直贴着靴口"
POCKET="镜头左边那条带NEW SPORT字的拉链口袋在画面中间，拉链拉着，NEW SPORT字样清楚；模特的手不碰口袋"
T=["0-2.5秒","2.5-5秒","5-7.5秒","7.5-10秒","10-12.5秒","12.5-15秒"]
HEAD="| 序号 | 时间 | 景别 | 机位/运镜 | 画面动作 | 展示的卖点 | 口播原文 |"
def prod(c): return f"产品：{c}加绒束脚运动裤：斜条压花面料，表面一道道斜着的短压纹，防泼水；裤腿宽松，裤脚是罗纹束脚口；裤脚翻开那一面是一整层米色短绒，又密又软；两侧胯前各一个斜开的拉链口袋，拉链布带上有NEW SPORT字样。"
def con(c): return "约束："+QC+FAST+f"全片只有模特一个人，长相不变；全片只有模特一个人在说话，所有台词都是模特说的；裤子全程是{c}款，和参考图一样不变形；两侧口袋的拉链一直拉着；全片出现的字只有口袋拉链布带上的NEW SPORT。"
def wear(top, coat, c, shoe): return f"模特：就是模特参考图里的这个男人，长相不变。模特上身穿一件{top}素面加厚长袖圆领卫衣，宽松，卫衣面料厚实，肚子前面的布面平平整整，袖子到手腕；卫衣外面套着{coat}；模特下身先穿黑色贴身薄秋裤，秋裤外面套着{c}款加绒运动裤，束脚口收在{shoe}口上面；脚上穿{shoe}。"
def voice(age, tone): return f"声音：{age}的美国男人，{tone}，音量适中，全片音量不变；{MIC}；美式英语口播，语速偏快，约1.3倍；全片只有模特一个人在说话；无背景音乐。"
def row(n, shot, cam, act, sell, line=None): return f"| {n} | {T[n-1]} | {shot} | {cam} | {act} | {sell} | "+("{"+line+"}" if line else "无")+" |"
def build(title, ref, scene, w, c, prop, v, rows): return "\n".join([title, ref, "场景："+scene+VC+CAM, w, prod(c), "道具："+prop, v, "分镜脚本：", HEAD]+rows+[con(c)])
SH="白色高帮雪地靴"
A=build("方案388-圣诞夜市街头-黑色款加绒运动裤-15秒","参考图：@=模特；@=黑色款；@=裤脚米色绒细节",
 "冬天的下午，天空湛蓝，一条步行街两边挂满暖黄色串灯，街中间立着一棵挂满红球的大圣诞树，地上铺着一层薄雪，模特说话时呼出白气；阳光照在模特正面，画面明亮，颜色饱满。",
 wear("白色","亮红色羽绒服，长度到腰，拉链拉到下巴","黑色",SH),"黑色","一个透明水杯：第5秒以前放在旁边的木头长椅上，第5秒模特拿起来，倒完水放回长椅。",voice("三十岁左右","声音轻快有活力"),[
 row(1,"全身","手持，轻轻晃",f"模特穿着黑色款加绒运动裤和{SH}。模特把镜头左边那条腿往前迈出一大步，弯膝成弓步，后腿伸直，停一下再收回站直，膝盖处的裤子自然弯折；模特眼睛看着镜头，张嘴对着镜头说话。视觉中心是弯着的膝盖","弹力好活动","Big step, deep stretch, and these pants never pull at the knee,"),
 row(2,"近景，膝盖到靴子","手持，往前走近",FLIP+"。视觉中心是翻开的米色绒","加绒"),
 row(3,"中景，头顶到膝盖","手持，往后退一步","模特直起身，从长椅上拿起透明杯。"+POUR+"；模特对着镜头说话。视觉中心是大腿上滚落的水珠","防泼水","there's thick cream fleece inside, and watch the water bead right off,"),
 row(4,"全身","手持，往后退两步拉远",f"模特往前走两步，{SH}踩在薄雪上，束脚口一直贴着靴口；模特眼睛看着镜头，张嘴对着镜头说话。视觉中心是束脚口","束脚贴靴","the cuffs stay snug over your boots every single step,"),
 row(5,"中景，头顶到膝盖","手持靠近","模特用手掌拍一下大腿外侧，笑着对着镜头说话。视觉中心是大腿上的斜条压纹","保暖","warm enough for long nights out at the holiday market,"),
 row(6,"全身","手持，轻轻晃","模特眼睛看着镜头，张嘴对着镜头说话，说完笑着点一下头的那一刻，视频结束。视觉中心是模特腿上的裤子","五色","five colors to pick from, the black pair is waiting for you below."),
])
SH2="黑色雪地靴"
B=build("方案389-滑雪场缆车站-蓝色款加绒运动裤-15秒","参考图：@=模特；@=蓝色款",
 "晴朗的冬天上午，天空湛蓝，雪山脚下的滑雪场，一节节红色缆车车厢沿着钢索往山上走，雪道边插着一排橙色小旗，地上是厚厚的白雪；阳光照在模特正面，画面明亮，颜色饱满。",
 wear("白色","明黄色滑雪夹克，拉链拉到下巴","蓝色",SH2),"蓝色","无。",voice("三十多岁","声音爽朗干脆"),[
 row(1,"中景，头顶到膝盖","手持，轻轻晃",f"模特穿着蓝色款加绒运动裤和{SH2}。{PINCH}；模特眼睛看着镜头，对着镜头说话。视觉中心是捏起的面料","斜条压纹","Feel that slanted texture, thick enough for a full day on the mountain,"),
 row(2,"全身","手持，往后退两步拉远",STOMP+"；模特眼睛看着镜头，张嘴对着镜头说话。视觉中心是束脚口和靴口","束脚口贴住靴口","stomp off the snow and the cuffs stay locked on your boots,"),
 row(3,"近景，膝盖到靴子","手持，往前走近","镜头左边那条裤腿的罗纹束脚口紧紧贴着靴口，上面沾着几片雪花；模特用镜头左边那只手轻轻拍两下，把雪花拍掉。视觉中心是束脚口","不进雪"),
 row(4,"中景，头顶到膝盖","手持，往后退一步","模特直起身，双手插进夹克口袋，眼睛看着镜头，对着镜头说话。视觉中心是大腿上的裤子","防泼水","no snow sneaking in at the ankle, even in deep powder,"),
 row(5,"全身","手持，轻轻晃",f"模特往镜头左边侧过身迈一步，给镜头看裤子侧面，再转回正面；模特眼睛看着镜头，张嘴对着镜头说话。视觉中心是裤子侧面的版型","收脚版型","the tapered fit looks clean from the lift line to the lodge,"),
 row(6,"中景，头顶到膝盖","手持靠近","模特笑着对着镜头说话，说完点一下头的那一刻，视频结束。视觉中心是模特腿上的裤子","下单","If you hate cold legs, grab the blue pair before your next trip."),
])
SH3="棕色工装靴"
C=build("方案390-冰湖冰球场-军绿色款加绒运动裤-15秒","参考图：@=模特；@=军绿色款",
 "晴朗的冬天下午，天空湛蓝，结冰的湖面上用红色挡板围出一块冰球场，场边靠着两根冰球杆，旁边一条木头长凳，四周是挂满白雪的深绿色松树，模特说话时呼出白气；阳光照在模特正面，画面明亮，颜色饱满。",
 wear("酒红色","宝蓝色羽绒服，拉链拉到下巴","军绿色",SH3),"军绿色","无。",voice("四十岁左右","声音温厚低沉"),[
 row(1,"全身","手持，从低处往上拍",f"模特穿着军绿色款加绒运动裤和{SH3}。模特抬起镜头左边那条腿踩上场边的木头长凳，膝盖弯起来，裤子跟着弯折，再把腿放回冰面；模特眼睛看着镜头，张嘴对着镜头说话。视觉中心是弯起的膝盖","好活动","Step up on the bench and these pants move right with you,"),
 row(2,"全身","手持，轻轻晃","模特原地小跑四步，两条腿轮流抬起，束脚口一直贴着靴口，再站稳；模特眼睛看着镜头，张嘴对着镜头说话。视觉中心是束脚口","束脚口贴住靴口","jog in place and the cuffs never slide off your boots,"),
 row(3,"近景，大腿","手持，往前走近",POCKET+"。视觉中心是这条拉链口袋","拉链口袋"),
 row(4,"中景，头顶到膝盖","手持，往后退一步","模特往双手手心哈一口白气，搓两下手，笑着对着镜头说话。视觉中心是大腿上的裤子","加绒","there's soft fleece inside for those freezing pond hockey days,"),
 row(5,"中景，头顶到膝盖","手持，轻轻晃","模特用两只手掌拍一下两边大腿，对着镜头说话。视觉中心是两侧的拉链口袋","口袋","and the zip pockets on both sides keep your phone safe on the ice,"),
 row(6,"全身","手持，往后退两步拉远","模特眼睛看着镜头，张嘴对着镜头说话，说完笑着点一下头的那一刻，视频结束。视觉中心是模特腿上的裤子","五色","Army green is one of five colors, find yours right below this video."),
])
os.makedirs("/tmp/out",exist_ok=True); open("/tmp/out/388-390.txt","w",encoding="utf-8").write(A+"\n\n\n"+B+"\n\n\n"+C+"\n"); print(len(A),len(B),len(C))
