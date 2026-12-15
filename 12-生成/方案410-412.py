import sys, os; sys.path.insert(0, os.path.dirname(__file__))
from 拼提示词 import *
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
def con(c, extra=""): return "约束："+QC+FAST+extra+f"全片只有模特一个人，长相不变；全片只有模特一个人在说话，所有台词都是模特说的；裤子全程是{c}款，和参考图一样不变形；整条裤子只有两侧胯前这两个拉链口袋；两侧口袋的拉链一直拉着；全片出现的字只有口袋拉链布带上的NEW SPORT。"
def wear(top, coat, c, shoe):
    s="模特：就是模特参考图里的这个男人，长相不变。"+HOOD.format(c=top)
    if coat: s+="；卫衣外面套着"+coat
    return s+f"；模特下身先穿黑色贴身薄秋裤，秋裤外面套着{c}款加绒运动裤，束脚口收在{shoe}口上面；脚上穿{shoe}。"
def voice(age, tone): return f"声音：{age}的美国男人，{tone}，音量适中，全片音量不变；{MIC}；美式英语口播，语速偏快；全片只有模特一个人在说话；无背景音乐。"
def row(n, shot, cam, act, sell, line=None): return f"| {n} | {T[n-1]} | {shot} | {cam} | {act} | {sell} | "+("{"+line+"}" if line else "无")+" |"
def build(title, ref, scene, w, c, prop, v, rows, extra=""):
    return "\n".join([title, ref, "场景："+scene+VC+CAM, w, prod(c), "道具："+prop, v, "分镜脚本：", HEAD]+rows+[con(c, extra)])
M="中景，头顶到膝盖"

S="棕色工装靴"; ST="马甲拉链拉在胸口"
A=build("方案410-超市冬季货架-灰色款加绒运动裤-15秒","参考图：@=模特；@=灰色款；@=裤脚翻开米色绒",
 "冬天的超市里，冬季专区的货架上挂满红色、绿色、黄色的毛线帽和手套，旁边一排红色购物车，头顶挂着雪花和彩色促销吊旗；超市灯光明亮，画面颜色饱满。",
 wear("白色","墨绿色羽绒马甲，长度到腰，拉链拉在胸口","灰色",S),"灰色","一个透明水杯，放在镜头右边那辆红色购物车的扶手边上，第5秒模特拿起来，倒完水放回去。",voice("三十岁左右","声音干脆有劲"),[
 row(1,"全身","手持，轻轻晃",f"模特穿着灰色款加绒运动裤和{S}，{ST}。{SQUAT}；{TALK}。视觉中心是弯折的膝盖","弹力","Squat all the way down, these fleece pants move right with you"),
 row(2,"近景，膝盖到靴子","手持，往前走近",FLIP+"。视觉中心是翻开的米色绒","加绒"),
 row(3,M,"手持，往后退一步",f"{ST}。模特从购物车上拿起透明杯，{POUR('镜头左边那条大腿')}；{FACE}。视觉中心是滚落的水珠","防泼水","pour water on the leg and watch it bead up and roll off"),
 row(4,"全身","手持，往后退两步",f"{ST}。模特往前走两步站稳；{TALK}。视觉中心是大腿上的斜条压纹","斜条压纹","the textured fabric looks sharp and keeps the cold air out"),
 row(5,M,"手持，轻轻晃",f"{ST}。模特双手垂在身体两边；{FACE}。视觉中心是束脚口","束脚贴靴","the ribbed cuffs stay snug over your boots all day long"),
 row(6,"全身","手持，轻轻晃",f"{ST}。{TALK}，说完笑着点一下头的那一刻，视频结束。视觉中心是模特腿上的裤子","下单","Gray is the easiest color to wear, add it to your cart now."),
])

S="白色高帮运动鞋"; ST="冲锋衣拉链敞开"; ON="模特站在台阶上"
B=build("方案411-城市广场彩色台阶-蓝色款加绒运动裤-15秒","参考图：@=模特；@=蓝色款",
 "雪后晴朗的冬天下午，天空湛蓝，城市广场上一段宽宽的台阶，每一级台阶刷成不同的颜色，红、黄、绿、蓝一级一级往上，台阶两边是挂着彩灯的松树，台阶边上堆着白雪，模特说话时呼出白气；阳光照在模特正面，画面明亮，颜色饱满。",
 wear("白色","橙色冲锋衣，长度到腰，"+OPENST,"蓝色",S),"蓝色","无。",voice("二十多岁","声音明快，带点笑意"),[
 row(1,"全身","手持，轻轻晃",f"模特穿着蓝色款加绒运动裤和{S}，{ST}。{STEP}；{TALK}。视觉中心是弯折的膝盖","弹力","Two steps at a time and these pants never pull or pinch"),
 row(2,M,"手持，往前走近",f"{ON}，{ST}。{PINCH}；{FACE}。视觉中心是捏起的面料","斜条压纹","feel the diagonal texture, thick on the outside, soft inside"),
 row(3,"近景，大腿","手持，轻轻晃",f"{ON}。{POCKET}。视觉中心是这条拉链口袋","拉链口袋"),
 row(4,"全身","手持，往后退两步",f"{ON}，{ST}。{SIDEP}；{TALK}。视觉中心是裤子侧面的版型","收脚版型","the tapered leg looks clean from the side and the knee stays smooth"),
 row(5,M,"手持，轻轻晃",f"{ON}，{ST}。模特用两只手掌拍一下两边大腿；{FACE}。视觉中心是两侧的拉链口袋","口袋","zip pockets on both sides keep your phone and keys safe"),
 row(6,"全身","手持，轻轻晃",f"{ON}，{ST}。{TALK}，说完笑着点一下头的那一刻，视频结束。视觉中心是模特腿上的裤子","下单","Blue stands out in the snow, pick it up below."),
], extra="模特跨上台阶以后一直站在台阶上；")

S="白色运动鞋"
C=build("方案412-家里暖色厨房-军绿色款加绒运动裤-15秒","参考图：@=模特；@=军绿色款；@=米色绒裤脚细节",
 "冬天的早上，家里明亮温暖的厨房，奶白色橱柜，灶台上一个红色水壶，窗台上摆着小圣诞树和红色蜡烛，窗外正在下雪；屋里暖黄色灯光加上窗外的亮光，画面明亮，颜色饱满。",
 wear("酒红色",None,"军绿色",S),"军绿色","一个透明水杯，第0秒就在模特镜头右边那只手里，倒完水放到灶台上。",voice("三十五岁左右","声音松弛自然"),[
 row(1,M,"手持，轻轻晃",f"模特穿着军绿色款加绒运动裤和{S}，镜头右边那只手拿着透明杯。{POUR('镜头左边那条大腿')}；{FACE}。视觉中心是滚落的水珠","防泼水","Splash some water on the leg and it just rolls right off"),
 row(2,"近景，膝盖到鞋","手持，往前走近",FLIP.replace("靴口","鞋口")+"。视觉中心是翻开的米色绒","加绒"),
 row(3,"全身","手持，往后退两步",f"{JUMP}；{TALK}。视觉中心是裤腰和裤腿","裤腰不掉","jumping jacks and the waistband stays right where it should"),
 row(4,M,"手持，往前走近",f"模特用两只手掌拍一下两边大腿；{FACE}。视觉中心是大腿上的斜条压纹","加绒保暖","thick cream fleece inside keeps your legs warm on cold mornings"),
 row(5,"全身","手持，轻轻晃",f"模特往前走两步站稳；{TALK}。视觉中心是收紧的束脚口","版型","loose through the thigh and tapered at the ankle for a clean fit"),
 row(6,M,"手持，轻轻晃",f"{FACE}，说完笑着点一下头的那一刻，视频结束。视觉中心是模特腿上的裤子","下单","Army green goes with almost everything in your closet, grab yours below."),
])
os.makedirs("/tmp/out",exist_ok=True)
for n,x in zip(range(410,413),[A,B,C]): open(f"/tmp/out/{n}.txt","w",encoding="utf-8").write(x+"\n"); print(n,len(x))
open("/tmp/out/410-412.txt","w",encoding="utf-8").write("\n\n\n".join([A,B,C])+"\n")
print(report())
