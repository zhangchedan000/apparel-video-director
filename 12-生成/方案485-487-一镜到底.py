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




LIGHT="光线明亮，光从拍摄的人身后斜着照过来，照亮模特和衣服，画面里看不到太阳，没有光晕；不管镜头怎么动、从哪个角度拍，镜头都不对着太阳、灯和窗户，光一直照在模特和衣服上，画面里没有光晕。"
STRETCH="模特两只手的拇指食指捏住两边大腿外侧的裤子往外一拉，松手后面料马上弹回贴好"; unverified("拉大腿面料看弹力")
FLIPR=FLIP.replace("镜头左边那条裤腿","镜头右边那条裤腿")
PAT="模特用两只手掌拍一下两边大腿"

S="棕色工装靴"; ST="夹克拉链拉在胸口"
A=build("方案485-加油站便利店门口长椅-灰色款加绒运动裤-15秒",REF("灰色"),
 "冬天晴朗的白天，加油站便利店门口，门边一张红色长椅，窗户上贴着热咖啡的海报，地上有雪水和脚印；"+LIGHT,
 wear("墨绿色","黑色羽绒短夹克，长度到腰，拉链拉在胸口","灰色",S),"灰色","透明塑料杯，一开始在模特镜头右边那只手里，倒完水放在长椅上，之后不再拿起来。",voice("四十岁左右","声音爽朗"),[
 row(1,M,"手持，轻轻晃",f"模特穿着灰色款加绒运动裤和{S}，{ST}。{POUR('镜头左边那条大腿')}；{FACE}。视觉中心是大腿上的水珠","防泼水","Pour water right on them and watch it roll straight off these pants"),
 row(2,"近景，膝盖到靴子","手持，往前走近",FLIP+"。视觉中心是翻开的米色绒","加绒"),
 row(3,M,"手持，往后退一步",f"{ST}。{PINCH}；{FACE}。视觉中心是捏起的面料","斜条压纹","inside is soft cream fleece and the outside has this tough diagonal texture"),
 row(4,M,"手持，轻轻晃",f"{ST}。{PAT}；{FACE}。视觉中心是两侧的拉链口袋","拉链口袋","two zip pockets on the hips keep your stuff safe"),
 row(5,"全身","手持，往后退两步",f"{ST}。{SIDEP}；{TALK}。视觉中心是裤子侧面的版型","版型","relaxed up top and tapered right at the ankle"),
 row(6,"全身","手持，轻轻晃",f"{ST}。{TALK}，说完笑着点一下头的那一刻，视频结束。视觉中心是模特腿上的裤子","下单","Gray goes with everything, tap the cart and grab a pair today."),
])

S="白色运动鞋"
C=build("方案487-冬季农贸市场-军绿色款加绒运动裤-15秒",REF("军绿色"),
 "冬天晴朗的白天，户外农贸市场，木箱里堆着橙色南瓜和红苹果，插着手写的价格牌，摊位上挂着一串彩灯，地上有落叶和脚印；"+LIGHT,
 wear("芥末黄色",None,"军绿色",S),"军绿色","透明塑料杯，在倒水那一段开始时在模特镜头右边那只手里，倒完放在旁边的木箱上，之后不再拿起来。",voice("三十岁左右","声音轻快"),[
 row(1,M,"手持，轻轻晃",f"模特穿着军绿色款加绒运动裤和{S}。{STRETCH}；{FACE}。视觉中心是被拉开的大腿面料","弹力","Grab the fabric and pull, these stretch and snap right back"),
 row(2,"近景，膝盖到鞋","手持，往前走近",FLIP.replace("靴口","鞋口")+"。视觉中心是翻开的米色绒","加绒"),
 row(3,M,"手持，往后退一步",f"{PINCH}；{FACE}。视觉中心是捏起的面料","斜条压纹","inside it is all soft cream fleece and the outside has a tough diagonal texture"),
 row(4,M,"手持，轻轻晃",f"{POUR('镜头左边那条大腿')}；{FACE}。视觉中心是大腿上的水珠","防泼水","pour some water on them and it just beads up and rolls off"),
 row(5,M,"手持，轻轻晃",f"{PAT}；{FACE}。视觉中心是两侧的拉链口袋","拉链口袋","plus zip pockets on both hips to keep your phone safe"),
 row(6,"全身","手持，往后退两步",f"{TALK}，说完笑着点一下头的那一刻，视频结束。视觉中心是模特腿上的裤子","下单","Army green looks great all winter, so grab yours below."),
])
import os
open("/tmp/out/485.txt","w",encoding="utf-8").write(A+"\n"); open("/tmp/out/487.txt","w",encoding="utf-8").write(C+"\n"); print(len(A),len(C))
