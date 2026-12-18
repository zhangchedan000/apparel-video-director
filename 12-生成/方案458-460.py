import re
import sys, os; sys.path.insert(0, os.path.dirname(__file__))
from 拼提示词 import *
TOP="画质：用相机拍摄的真实视频，4K高清画质，细节丰富；模特无美颜、无滤镜，脸部皮肤和衣服面料的纹理真实清晰。"
VC=fixed("视觉中心"); CAM=fixed("运镜"); QC=fixed("画质约束"); FAST=fixed("快节奏"); MIC=fixed("隐藏麦"); OPENST=fixed("敞开拉链状态")
R=action("CLAW 翻前襟"); L=action("CLAW 翻左边前襟（未验证 12-10，照 CLAW 翻前襟镜像）")
UNZIP=action("拉开外套"); HOOD=action("戴帽子"); UP=lambda to: action("拉上外套").replace("[胸口 / 下巴]", to)
ARMS="模特双臂一起举过头顶，手掌朝前，停一下再放下，外套下摆只往上提一点，卫衣一直盖住腰"
POCK=action("看外套侧袋"); SIDE=action("侧身看版型")
T=["0-2.5秒","2.5-5秒","5-7.5秒","7.5-10秒","10-12.5秒","12.5-15秒"]
HEAD="| 序号 | 时间 | 景别 | 机位/运镜 | 画面动作 | 展示的卖点 | 口播原文 |"
FACE="模特的脸一直在画面里，对着镜头说话"; TALK="模特眼睛看着镜头，张嘴对着镜头说话"
def PROD(c): return f"产品：{c}多口袋加绒马甲：哑光面料，立领，前面一条拉链，拉链只有一个拉链头，没有袖子，长度到胯部；镜头左边胸口一块刺绣标，下面一个竖拉链口袋，镜头右边胸口一个小拉链口袋，下摆两侧各一个斜拉链口袋，位置都和参考图一样；两片前襟翻过来的那一面是一整片深藏青色摇粒绒，又软又厚，立领翻过来的那一面也是摇粒绒，两片前襟翻过来那一面的下摆各有一个拉链内袋。"
def CON(k, op, hood, top): return "约束："+FAST+op+f"全片只有模特一个人，长相不变；全片只有模特一个人在说话，所有台词都是模特说的；马甲全程是{k}款，和参考图一样不变形；全片出现的字只有马甲胸口刺绣标上的字。"
def wear(top, k, zip_, P, S, hood): return f"模特：就是模特参考图里的这个男人，长相不变。模特上身穿一件{top}素面加厚长袖圆领卫衣，宽松，卫衣面料厚实，肚子前面的布面平平整整，袖子到手腕；卫衣外面套着{k}款马甲，{zip_}；模特下身穿{P}，脚上穿{S}。"
def voice(age, tone): return f"声音：{age}的美国男人，{tone}，音量适中，全片音量不变；{MIC}；美式英语口播，语速偏快；全片只有模特一个人在说话；无背景音乐。"
def row(n, shot, cam, act, sell, line=None): return f"| {n} | {T[n-1]} | {shot} | {cam} | {act} | {sell} | "+("{"+line+"}" if line else "无")+" |"
def build(title, ref, scene, w, c, k, v, rows, op, hood):
    top=re.search(r"穿一件(.+?)素面", w).group(1)
    return "\n".join([title, TOP, ref, "场景："+scene+VC+CAM, w, PROD(c), "道具：无。", v, "分镜脚本：", HEAD]+rows+[CON(k, op, hood, top)])
O="拉链敞开"; M="中景，头顶到大腿"


REF="参考图：@=模特；@=军绿色马甲正面，是这件马甲穿在外面的样子，军绿色立领，镜头左边胸口刺绣标和竖拉链口袋，镜头右边胸口小拉链口袋，下摆两侧斜拉链口袋，图右上角的火焰圆圈是图标；@=马甲前襟翻过来的那一面，是同一款马甲前襟敞开后前襟翻过来的那一面，深藏青色摇粒绒，下摆两边各一个拉链内袋"
OPENV=OPENST.replace("外套","马甲")
UNZIPV=UNZIP; UPV=lambda to: UP(to)
COUNT="模特用镜头左边那只手的食指依次点一下胸口两个小拉链口袋，再点一下下摆两侧的两个斜拉链口袋，口袋拉链都拉着"; unverified("数口袋")
SPREAD="模特双手抓住两片前襟的边缘往两边撑开，两片前襟翻过来的那一面整片深藏青色摇粒绒露出来，停一下再放回去"; unverified("撑开马甲看内里")
INPOCK="模特用镜头左边那只手捏住镜头左边那片前襟往外翻开一个手掌宽，露出下摆处的拉链内袋，内袋拉链拉着；然后把前襟放回去"; unverified("翻前襟看内袋")
PRESSF="模特用镜头右边那只手捏住镜头右边那片前襟往外翻开，另一只手四根手指按进摇粒绒里，松开后绒面鼓回来；然后把前襟放回去"; unverified("按摇粒绒")
TUCK="模特下巴往立领里缩一下，立领贴着下巴挡住脖子"; unverified("缩下巴看立领")
CHESTP="镜头左边胸口的刺绣标和下面的竖拉链口袋在画面中间，拉链拉着；模特的手不碰口袋"
R=action("翻前襟看绒（四色）").replace("米色绒","深藏青色摇粒绒"); L=action("翻左边前襟看绒（四色）（未验证 12-10，镜像）").replace("米色绒","深藏青色摇粒绒")
SIDEV="模特双手插进下摆两侧的斜口袋，往镜头左边侧过身给镜头看侧面，再转回正面"

P,S="卡其色工装裤","棕色工装靴"
A=build("方案458-湖边木码头-军绿色多口袋加绒马甲-15秒",REF,
 "冬天的白天，湖边的木码头，栏杆上靠着两根钓竿，木板上放着一个钓具箱，湖面结了一层薄冰，木板上有脚印；光线明亮，太阳从镜头左边斜着照过来。",
 wear("黑色","军绿色",OPENV,P,S,""),"军绿色","军绿色",voice("四十岁左右","声音沉稳"),[
 row(1,M,"手持，轻轻晃",f"模特穿着{P}和{S}，马甲{O}。{COUNT}；{FACE}。视觉中心是马甲上的口袋","多口袋","One, two, three, four, plenty of zip pockets on the front"),
 row(2,"中景","手持，往前走近",f"{O}。{R}；{FACE}","加绒","flip the right side, thick soft fleece all the way down"),
 row(3,"中景","手持，轻轻晃",f"{O}。{L}；{FACE}","内袋","the left side too, with zip pockets inside for your phone"),
 row(4,M,"手持，往后退一步",f"{UP('下巴')}；{FACE}。视觉中心是立起来的立领","立领","zip it to the chin and the fleece collar blocks the wind"),
 row(5,"近景，领口","手持，往前走近","拉链拉在下巴。立领立起来贴着下巴，立领翻过来那一面的摇粒绒露出一点。视觉中心是立领","立领加绒"),
 row(6,"全身","手持，往后退两步",f"拉链拉在下巴。{TALK}，说完笑着点一下头的那一刻，视频结束。视觉中心是模特身上的马甲","下单","Perfect for fishing, hunting or just everyday, grab one in my shop."),
], "拉上以前"+OPENV+"；", "")

P,S="深蓝色直筒牛仔裤","黑色徒步靴"
B=build("方案459-农贸市场摊位旁-军绿色多口袋加绒马甲-15秒",REF,
 "冬天的白天，户外农贸市场的摊位旁，木箱里摆着橙色南瓜和红苹果，插着手写的价格牌，地上有落叶和脚印；光线明亮，太阳从镜头右边斜着照过来。",
 wear("酒红色","军绿色",OPENV,P,S,""),"军绿色","军绿色",voice("三十岁左右","声音爽快"),[
 row(1,M,"手持，轻轻晃",f"模特穿着{P}和{S}，马甲{O}。{SPREAD}；{FACE}。视觉中心是撑开的前襟","加绒内里","Open this vest up and it's fully lined with thick soft fleece"),
 row(2,"中景","手持，往前走近",f"{O}。{R}；{FACE}","摇粒绒","feel the right side, so soft and warm against your hoodie"),
 row(3,"中景","手持，轻轻晃",f"{O}。{L}；{FACE}","内袋","and the left side has the same fleece plus a zip pocket inside"),
 row(4,"全身","手持，往后退两步",f"{O}。{SIDEV}；{TALK}。视觉中心是马甲侧面的版型","版型","it sits right at the hip and layers over anything"),
 row(5,"近景，胸口","手持，往前走近",f"{O}。{CHESTP}。视觉中心是胸口的刺绣标和口袋","胸口口袋"),
 row(6,M,"手持，往后退一步",f"{O}。{FACE}，说完笑着点一下头的那一刻，视频结束。视觉中心是模特身上的马甲","下单","Army green goes with everything, so tap the cart and get yours."),
], "", "")

P,S="黑色工装裤","棕色马丁靴"; Z="拉链拉在下巴"
C=build("方案460-户外用品店货架间-军绿色多口袋加绒马甲-15秒",REF,
 "冬天的白天，一家户外用品店的货架间，墙上挂着一排背包和登山杖，货架上码着保温杯，地上有鞋底带进来的雪水印；店里灯光明亮，门口的光从镜头左边照进来。",
 wear("芥末黄色","军绿色",Z,P,S,""),"军绿色","军绿色",voice("二十多岁","声音轻快"),[
 row(1,M,"手持，轻轻晃",f"模特穿着{P}和{S}，马甲{Z}。{TUCK}；{FACE}。视觉中心是立领","立领","Zip it all the way up and the tall collar keeps your neck warm"),
 row(2,"全身","手持，往后退两步",f"{Z}。{SIDEV}；{TALK}。视觉中心是马甲侧面的版型","版型","the cut sits right at the hip and never feels bulky"),
 row(3,M,"手持，往前走近",f"{UNZIP}；{FACE}。视觉中心是拉开的前襟","一拉到底","unzip it and check out the inside"),
 row(4,"中景","手持，轻轻晃",f"{O}。{R}；{FACE}","加绒","thick soft fleece on the right side"),
 row(5,"中景","手持，轻轻晃",f"{O}。{L}；{FACE}","内袋","and the left, with zip pockets inside too"),
 row(6,"全身","手持，往后退两步",f"{O}。{TALK}，说完笑着点一下头的那一刻，视频结束。视觉中心是模特身上的马甲","下单","This one sells out fast every winter, so grab it before it's gone."),
], "拉开以后"+OPENV+"；", "")
os.makedirs("/tmp/out",exist_ok=True)
for n,x in zip(range(458,461),[A,B,C]): open(f"/tmp/out/{n}.txt","w",encoding="utf-8").write(x+"\n"); print(n,len(x))
open("/tmp/out/458-460.txt","w",encoding="utf-8").write("\n\n\n".join([A,B,C])+"\n")
