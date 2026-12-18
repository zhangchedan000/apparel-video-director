import sys, os; sys.path.insert(0, os.path.dirname(__file__))
from 拼提示词 import *
TOP="画质：用相机拍摄的真实视频，4K高清画质，细节丰富；模特无美颜、无滤镜，脸部皮肤和衣服面料的纹理真实清晰。"
VC=fixed("视觉中心"); CAM=fixed("运镜"); QC=fixed("画质约束"); FAST=fixed("快节奏"); MIC=fixed("隐藏麦"); OPENST=fixed("敞开拉链状态")
FLIP=action("翻裤脚"); PINCH=action("捏面料（裤子）")
POUR=lambda side: action("倒水").replace("[镜头X边那条大腿 / 那边肩膀]", side)
SQUAT="模特双手叉腰，蹲到大腿和地面平行，再站起来；膝盖处的裤子自然弯折"; unverified("深蹲")
STEP="模特从台阶下面一步跨上两级台阶，站稳，膝盖处的裤子自然弯折"; unverified("跨台阶")
JUMP="模特原地开合跳两下，双臂在头顶拍一下手，落地站稳，束脚口一直贴着鞋口"; unverified("开合跳（裤子）")
SIDEP="模特往镜头左边侧过身迈一步，给镜头看裤子侧面，再转回正面"
POCKET="镜头左边那条带NEW SPORT字的拉链口袋在画面中间，拉链拉着，NEW SPORT字样清楚；模特的手不碰口袋"
FACE="模特的脸一直在画面里，对着镜头说话"; TALK="模特眼睛看着镜头，张嘴对着镜头说话"
T=["0-2.5秒","2.5-5秒","5-7.5秒","7.5-10秒","10-12.5秒","12.5-15秒"]
HEAD="| 序号 | 时间 | 景别 | 机位/运镜 | 画面动作 | 展示的卖点 | 口播原文 |"
HOOD="模特上身穿一件{c}素面加厚长袖圆领卫衣，宽松，卫衣面料厚实，肚子前面的布面平平整整，袖子到手腕"
def prod(c): return f"产品：{c}加绒束脚运动裤：斜条压花面料，表面一道道斜着的短压纹，防泼水；裤腿宽松，裤脚是罗纹束脚口；裤脚翻开那一面是一整层米色短绒，又密又软；两侧胯前各一个斜开的拉链口袋，拉链布带上有NEW SPORT字样。"
def con(c, extra=""): return "约束："+FAST+extra+f"全片只有模特一个人，长相不变；全片只有模特一个人在说话，所有台词都是模特说的；裤子全程是{c}款，和参考图一样不变形；整条裤子只有两侧胯前这两个拉链口袋；两侧口袋的拉链一直拉着；全片出现的字只有口袋拉链布带上的NEW SPORT。"
def wear(top, coat, c, shoe):
    s="模特：就是模特参考图里的这个男人，长相不变。"+HOOD.format(c=top)
    if coat: s+="；卫衣外面套着"+coat
    return s+f"；模特下身先穿黑色贴身薄秋裤，秋裤外面套着{c}款加绒运动裤，束脚口收在{shoe}口上面；脚上穿{shoe}。"
def voice(age, tone): return f"声音：{age}的美国男人，{tone}，音量适中，全片音量不变；{MIC}；美式英语口播，语速偏快；全片只有模特一个人在说话；无背景音乐。"
def row(n, shot, cam, act, sell, line=None): return f"| {n} | {T[n-1]} | {shot} | {cam} | {act} | {sell} | "+("{"+line+"}" if line else "无")+" |"
def build(title, ref, scene, w, c, prop, v, rows, extra=""):
    return "\n".join([title, TOP, ref, "场景："+scene+VC+CAM, w, prod(c), "道具："+prop, v, "分镜脚本：", HEAD]+rows+[con(c, extra)])
M="中景，头顶到膝盖"
def REF(c): return f"参考图：@=模特；@={c}裤子正面；@=裤子内里绒面，严格按照参考图上衣服的细节生成"
HUGK="模特抬起镜头左边那条腿，双手抱住膝盖拉到胸前，停一下再放下站稳，膝盖处的裤子跟着弯折"; unverified("单腿抱膝")
SIT="模特坐到身后那摞轮胎上，膝盖弯起来，裤子跟着弯折，再站起来站稳"; unverified("坐下站起")
KICK="模特把镜头左边那条腿往前踢起来到腰的高度，裤腿跟着甩开，再放下站稳"; unverified("前踢")



WALKP="模特从远处朝镜头大步走过来四步，两条裤腿跟着前后摆动，再站定"; unverified("大步走过来（裤子）")
OVER="模特抬起镜头左边那条腿，膝盖抬到腰的高度，大步跨过路边一堆雪，另一条腿跟上，落地站稳"; unverified("跨雪堆")
STOMP="模特原地用力跺两下脚，靴子边的雪被震起来，束脚口一直贴着靴口"
PAT="模特用两只手掌拍一下两边大腿"

S="黑色运动鞋"; ST="夹克拉链拉在胸口"
A=build("方案470-火车站站台-蓝色款加绒运动裤-15秒",REF("蓝色"),
 "冬天的白天，小镇火车站的站台，站台边一条黄色警示线，长椅旁边立着列车时刻表，地上有化开的雪水和脚印；光线明亮，太阳从镜头左边斜着照过来。",
 wear("白色","黑色羽绒短夹克，长度到腰，拉链拉在胸口","蓝色",S),"蓝色","无。",voice("三十岁左右","声音爽快"),[
 row(1,"全身","手持，往后退两步",f"模特穿着蓝色款加绒运动裤和{S}，{ST}。{WALKP}；{TALK}。视觉中心是摆动的裤腿","版型","Walk in these and the legs move easy with a clean tapered look"),
 row(2,"近景，膝盖到鞋","手持，往前走近",FLIP.replace("靴口","鞋口")+"。视觉中心是翻开的米色绒","加绒"),
 row(3,M,"手持，往后退一步",f"{ST}。{PINCH}；{FACE}。视觉中心是捏起的面料","斜条压纹","feel that diagonal texture outside and the cream fleece inside"),
 row(4,"全身","手持，轻轻晃",f"{ST}。模特双手叉腰站稳；{TALK}。视觉中心是收紧的束脚口","束脚","ribbed cuffs keep the cold off your ankles on the platform"),
 row(5,M,"手持，往前走近",f"{ST}。{PAT}；{FACE}。视觉中心是两侧的拉链口袋","口袋","two zip pockets on the hips keep your ticket and phone safe"),
 row(6,"全身","手持，往后退两步",f"{ST}。{TALK}，说完笑着点一下头的那一刻，视频结束。视觉中心是模特腿上的裤子","下单","Blue goes with everything in your closet, tap the cart today."),
])

S="棕色工装靴"; ST="外套扣子全部解开，前襟敞开"
B=build("方案471-雪后公园步道-军绿色款加绒运动裤-15秒",REF("军绿色"),
 "冬天雪后的白天，公园里的步道，两边是铲开的雪堆，路边立着一块木头指示牌，远处有人牵着狗走过；光线明亮，太阳从镜头右边斜着照过来。",
 wear("芥末黄色","黑色抓绒衬衫外套，长度到腰，扣子全部解开，前襟敞开","军绿色",S),"军绿色","无。",voice("三十五岁左右","声音踏实"),[
 row(1,"全身","手持，轻轻晃",f"模特穿着军绿色款加绒运动裤和{S}，{ST}。{OVER}；{TALK}。视觉中心是抬高的膝盖","弹力","Step right over the snow and the knees never feel tight"),
 row(2,"全身","手持，轻轻晃",f"{ST}。{SIDEP}；{TALK}。视觉中心是裤子侧面的版型","收脚版型","from the side it's relaxed up top and tapered at the ankle"),
 row(3,"近景，膝盖到靴子","手持，往前走近",FLIP+"。视觉中心是翻开的米色绒","加绒"),
 row(4,M,"手持，往后退一步",f"{ST}。{PAT}；{FACE}。视觉中心是大腿上的斜条压纹","加绒保暖","a full layer of cream fleece keeps your legs warm all day"),
 row(5,M,"手持，往前走近",f"{ST}。模特用镜头左边那只手的食指点一下大腿上带NEW SPORT字的拉链口袋，拉链拉着；{FACE}。视觉中心是这条拉链口袋","拉链口袋","zip pockets on both hips hold your keys"),
 row(6,"全身","手持，往后退两步",f"{ST}。{TALK}，说完笑着点一下头的那一刻，视频结束。视觉中心是模特腿上的裤子","下单","Army green is made for winter trails, grab a pair before it's gone."),
])

S="棕色工装靴"
C=build("方案472-狗狗公园门口-黑色款加绒运动裤-15秒",REF("黑色"),
 "冬天雪后的白天，社区狗狗公园门口，铁丝网围栏，门上挂着一块写着园区规则的木牌，雪地上有一串串狗爪印和脚印；光线明亮，太阳从镜头左边斜着照过来。",
 wear("酒红色",None,"黑色",S),"黑色","无。",voice("四十岁左右","声音沉稳"),[
 row(1,"全身","手持，轻轻晃",f"模特穿着黑色款加绒运动裤和{S}。{STOMP}；{TALK}。视觉中心是贴住靴口的束脚口","束脚","Stomp off the snow and the cuffs stay sealed tight on your boots"),
 row(2,M,"手持，往前走近",f"{PINCH}；{FACE}。视觉中心是捏起的面料","斜条压纹","that diagonal texture shrugs off snow and slush"),
 row(3,"近景，膝盖到靴子","手持，往前走近",FLIP+"。视觉中心是翻开的米色绒","加绒"),
 row(4,M,"手持，往后退一步",f"{PAT}；{FACE}。视觉中心是两侧的拉链口袋","口袋","plus two zip pockets on the hips for your keys and phone"),
 row(5,"全身","手持，往后退两步",f"{SIDEP}；{TALK}。视觉中心是裤子侧面的版型","版型","relaxed through the thigh and tapered right at the ankle for a clean look"),
 row(6,"全身","手持，轻轻晃",f"{TALK}，说完笑着点一下头的那一刻，视频结束。视觉中心是模特腿上的裤子","下单","Black works for every winter walk, so grab yours in my shop."),
])
os.makedirs("/tmp/out",exist_ok=True)
for n,x in zip(range(470,473),[A,B,C]): open(f"/tmp/out/{n}.txt","w",encoding="utf-8").write(x+"\n"); print(n,len(x))
open("/tmp/out/470-472.txt","w",encoding="utf-8").write("\n\n\n".join([A,B,C])+"\n")
