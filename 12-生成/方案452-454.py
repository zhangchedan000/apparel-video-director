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
def REF(c): return f"参考图：@=模特；@={c}款，是这条加绒束脚运动裤穿在身上的正面样子，{c}斜条压纹面料，两侧胯前有带NEW SPORT字样的拉链口袋；@={c}款裤脚米色绒，是同一条裤子把裤脚翻开后看到的那一面，米色短绒"
HUGK="模特抬起镜头左边那条腿，双手抱住膝盖拉到胸前，停一下再放下站稳，膝盖处的裤子跟着弯折"; unverified("单腿抱膝")
SIT="模特坐到身后那摞轮胎上，膝盖弯起来，裤子跟着弯折，再站起来站稳"; unverified("坐下站起")
KICK="模特把镜头左边那条腿往前踢起来到腰的高度，裤腿跟着甩开，再放下站稳"; unverified("前踢")


BACKK="模特用镜头左边那只手抓住镜头左边那条腿的脚踝，把小腿往后勾到屁股后面，停一下再放下站稳，膝盖和大腿前面的裤子跟着绷开"; unverified("单腿后勾拉伸")
KNEEL="模特镜头右边那条腿的膝盖跪到地上，弯腰把镜头左边那只靴子的鞋带拉紧，再站起来站稳，膝盖处的裤子跟着弯折"; unverified("单膝跪地系鞋带")
LUNGE="模特往镜头左边跨一大步，弯下镜头左边那条腿的膝盖做侧弓步，镜头右边那条腿伸直，再收回来站稳"; unverified("侧弓步")
TURN="模特原地慢慢转一圈，给镜头看裤子的前面、侧面和后面，再转回正面站稳"; unverified("原地转一圈")

S="棕色工装靴"; ST="夹克拉链拉在胸口"
A=build("方案452-雪后自家车道-灰色款加绒运动裤-15秒",REF("灰色"),
 "冬天雪后的白天，自家门前的车道，雪刚铲完，两边堆着铲起来的雪，一把铁锹靠在车库门边，地上有轮胎压出的车辙；光线明亮，太阳从镜头右边斜着照过来。",
 wear("酒红色","卡其色工装夹克，长度到腰，拉链拉在胸口","灰色",S),"灰色","无。",voice("三十岁出头","声音干脆"),[
 row(1,"全身","手持，轻轻晃",f"模特穿着灰色款加绒运动裤和{S}，{ST}。{BACKK}；{TALK}。视觉中心是绷开的膝盖","弹力","Grab your ankle and stretch, the fabric moves with you with no pull at the knee"),
 row(2,"近景，膝盖到靴子","手持，往前走近",FLIP+"。视觉中心是翻开的米色绒","加绒"),
 row(3,M,"手持，往后退一步",f"{ST}。{PINCH}；{FACE}。视觉中心是捏起的面料","斜条压纹","that diagonal texture shrugs off snow while the cream fleece stays soft"),
 row(4,"全身","手持，往后退两步",f"{ST}。模特双手叉腰站稳；{TALK}。视觉中心是收紧的束脚口","束脚","ribbed cuffs keep the cold out while you shovel the driveway"),
 row(5,"全身","手持，轻轻晃",f"{ST}。{SIDEP}；{TALK}。视觉中心是裤子侧面的版型","版型","roomy up top, tapered at the ankle, clean"),
 row(6,M,"手持，往前走近",f"{ST}。{FACE}，说完笑着点一下头的那一刻，视频结束。视觉中心是模特腿上的裤子","下单","Gray goes with every jacket you own, tap the cart before it sells out."),
])

S="棕色工装靴"
B=build("方案453-五金店过道-黑色款加绒运动裤-15秒",REF("黑色"),
 "冬天的白天，一家五金店的过道，货架上挂着扳手和铁锹，地上靠着几袋融雪盐，地面有鞋底带进来的雪水印；店里灯光明亮，门口的光从镜头左边照进来。",
 wear("军绿色",None,"黑色",S),"黑色","无。",voice("四十岁左右","声音沉稳"),[
 row(1,"全身","手持，轻轻晃",f"模特穿着黑色款加绒运动裤和{S}。{KNEEL}；站起来后{TALK}。视觉中心是弯折的膝盖","弹力","Drop down on one knee to tie your boots and nothing pulls tight"),
 row(2,M,"手持，往前走近",f"模特用两只手掌拍一下两边大腿；{FACE}。视觉中心是两侧的拉链口袋","口袋","two zip pockets on the hips hold your keys and phone"),
 row(3,"全身","手持，往后退两步",f"{SIDEP}；{TALK}。视觉中心是裤子侧面的版型","版型","the leg stays roomy through the thigh and tapers at the ankle"),
 row(4,M,"手持，往前走近",f"{PINCH}；{FACE}。视觉中心是捏起的面料","斜条压纹","the shell is tough, and inside is thick cream fleece"),
 row(5,"近景，膝盖到靴子","手持，往前走近",FLIP+"。视觉中心是翻开的米色绒","加绒"),
 row(6,"全身","手持，往后退两步",f"{TALK}，说完笑着点一下头的那一刻，视频结束。视觉中心是模特腿上的裤子","下单","Black works on the job and on the weekend, so grab yours below."),
])

S="白色运动鞋"; ST="夹克拉链拉在胸口"
C=build("方案454-小镇面包店门口-棕色款加绒运动裤-15秒",REF("棕色"),
 "冬天的白天，小镇一家面包店门口，门边摆着户外桌椅，玻璃窗上贴着冬季菜单，路边停着车，地上有轮胎压出的雪印；光线明亮，太阳从镜头左边斜着照过来。",
 wear("黑色","墨绿色羽绒短夹克，长度到腰，拉链拉在胸口","棕色",S),"棕色","无。",voice("二十五岁左右","声音有活力"),[
 row(1,"全身","手持，轻轻晃",f"模特穿着棕色款加绒运动裤和{S}，{ST}。{LUNGE}；{TALK}。视觉中心是撑开的大腿内侧","弹力","Step out wide into a side lunge and there is still room in the thigh"),
 row(2,"全身","手持，往后退一步",f"{ST}。{TURN}，转回正面后{TALK}。视觉中心是转动中的裤子","前后版型","turn around and the seat fits clean with no saggy back"),
 row(3,M,"手持，往前走近",f"{ST}。{PINCH}；{FACE}。视觉中心是捏起的面料","斜条压纹","the brown texture looks rich and light snow brushes off"),
 row(4,"近景，膝盖到鞋","手持，往前走近",FLIP.replace("靴口","鞋口")+"。视觉中心是翻开的米色绒","加绒"),
 row(5,M,"手持，往后退一步",f"{ST}。模特用两只手掌拍一下两边大腿；{FACE}。视觉中心是两侧的拉链口袋","口袋","plus two zip pockets on the hips so your keys stay put"),
 row(6,"全身","手持，往后退两步",f"{ST}。{TALK}，说完笑着点一下头的那一刻，视频结束。视觉中心是模特腿上的裤子","下单","Brown keeps selling out every week, so get yours while it's here."),
])
os.makedirs("/tmp/out",exist_ok=True)
for n,x in zip(range(452,455),[A,B,C]): open(f"/tmp/out/{n}.txt","w",encoding="utf-8").write(x+"\n"); print(n,len(x))
open("/tmp/out/452-454.txt","w",encoding="utf-8").write("\n\n\n".join([A,B,C])+"\n")
