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
def PROD(c): return f"产品：{c}连帽外套：哑光面料，胸口一个白色小Logo，位置和参考图一样，前面一条挡风门襟盖住拉链，拉链只有一个拉链头，高立领，帽子两边各一个黑色调节扣，两侧腰部各一条竖着的细拉链口袋，长度到胯部；两片前襟翻开那一面是一整片黑色和深棕色竖条纹交替的短绒毛，毛长一到两厘米，又密又软，有一层柔和的丝光；镜头右边那片前襟翻开那一面有一条竖着的红色拉链暗袋；后背那一面是米色小菱形暗纹布，下沿一条红白条纹织带。"
def CON(k, op, hood, top): return "约束："+FAST+op+f"全片只有模特一个人，长相不变；全片只有模特一个人在说话，所有台词都是模特说的；外套全程是{k}款，和参考图一样不变形；{hood}；红色暗袋在镜头右边那片前襟翻开那一面，拉链一直拉着；全片出现的字只有外套胸口的Logo。"
def wear(top, k, zip_, P, S, hood): return f"模特：就是模特参考图里的这个男人，长相不变。模特上身穿一件{top}素面加厚长袖圆领卫衣，宽松，卫衣面料厚实，肚子前面的布面平平整整，袖子到手腕；卫衣外面套着{k}款外套，{zip_}，帽子{hood}；模特下身穿{P}，脚上穿{S}。"
def voice(age, tone): return f"声音：{age}的美国男人，{tone}，音量适中，全片音量不变；{MIC}；美式英语口播，语速偏快；全片只有模特一个人在说话；无背景音乐。"
def row(n, shot, cam, act, sell, line=None): return f"| {n} | {T[n-1]} | {shot} | {cam} | {act} | {sell} | "+("{"+line+"}" if line else "无")+" |"
def build(title, ref, scene, w, c, k, v, rows, op, hood, prop="无。"):
    top=re.search(r"穿一件(.+?)素面", w).group(1)
    return "\n".join([title, TOP, ref, "场景："+scene+VC+CAM, w, PROD(c), "道具："+prop, v, "分镜脚本：", HEAD]+rows+[CON(k, op, hood, top)])
O="拉链敞开"; M="中景，头顶到大腿"


def REF(k): return f"参考图：@=模特；@={k}外套正面；@=外套内里，严格按照参考图上衣服的细节生成"
HEADO="模特两只手十指交叉放在脑后，两个手肘往两边打开，停一下再放下，外套下摆只往上提一点，卫衣一直盖住腰"; unverified("抱头打开手肘")
CROSS="模特镜头左边那只手臂横拉过胸前，镜头右边那只手按住它的手肘往里拉一下，再换另一边做一次"; unverified("手臂横拉过胸前")
ROWING="模特两只手往前伸直握拳，再一起往后拉到腰两边，手肘往后收，像划船一样，做两下"; unverified("划船")
Z="拉链拉在胸口"

P,S="卡其色工装裤","棕色工装靴"
A=build("方案467-雪后高尔夫练习场打位-蓝色款毛里外套-15秒",REF("蓝色"),
 "冬天雪后的白天，高尔夫练习场的打位，旁边放着一筐白色练习球和一个球杆袋，前面的草坪上盖着一层薄雪，远处插着一根小旗；光线明亮，太阳从镜头左边斜着照过来。",
 wear("酒红色","蓝色",Z,P,S,"搭在背后"),"藏蓝色","蓝色",voice("三十多岁","声音爽快"),[
 row(1,M,"手持，轻轻晃",f"模特穿着{P}和{S}，外套{Z}。{HEADO}；{FACE}。视觉中心是打开的手肘和肩膀","肩膀不紧","Hands behind your head, elbows wide, and the shoulders never feel tight"),
 row(2,M,"手持，轻轻晃",f"{UNZIP}；{FACE}。视觉中心是拉开的前襟","一拉到底","unzip it all the way down and look at what's inside"),
 row(3,"中景","手持，往前走近",f"{R}；{FACE}","暗袋","the right side has striped plush and a red zip pocket"),
 row(4,"中景","手持，轻轻晃",f"{L}；{FACE}","两边都是绒毛","the left side has the same short dense plush"),
 row(5,"近景，胸口","手持，往前走近",f"{O}。胸口的白色Logo和高立领清楚。视觉中心是胸口的Logo","Logo"),
 row(6,"全身","手持，往后退两步",f"{O}。{TALK}，说完笑着点一下头的那一刻，视频结束。视觉中心是模特胸口的外套","下单","This navy jacket is made for cold days out, grab yours in my shop."),
], "拉开以后"+OPENST+"；", "帽子一直搭在背后")

P,S="深灰色直筒牛仔裤","黑色马丁靴"; Z="拉链拉在下巴"
B=build("方案468-电影院门口售票窗旁-黑色款毛里外套-15秒",REF("黑色"),
 "冬天的白天，小镇电影院门口的售票窗旁，墙上挂着灯箱片名框，玻璃窗后面是售票台，地上撒着融雪盐，有几个脚印；光线明亮，太阳从镜头右边斜着照过来。",
 wear("墨绿色","黑色",OPENST,P,S,"搭在背后"),"黑色","黑色",voice("二十多岁","声音轻快"),[
 row(1,M,"手持，轻轻晃",f"模特穿着{P}和{S}，外套{O}。{CROSS}；{FACE}。视觉中心是拉伸的肩膀","肩膀灵活","Pull your arm across and the shoulder moves freely"),
 row(2,"中景","手持，往前走近",f"{R}；{FACE}","暗袋","flip the right side, striped plush and a red pocket"),
 row(3,"中景","手持，轻轻晃",f"{L}；{FACE}","两边都是绒毛","and the left side is lined the same, soft and warm"),
 row(4,"全身","手持，往后退两步",f"{O}。{SIDE}；{TALK}。视觉中心是外套侧面的版型","版型","it hits right at the hip, clean cut"),
 row(5,M,"手持，往前走近",f"{UP('下巴')}；{FACE}。视觉中心是立起来的高领","高立领","zip it to the chin and the tall collar blocks the wind"),
 row(6,"全身","手持，往后退两步",f"{Z}。{TALK}，说完笑着点一下头的那一刻，视频结束。视觉中心是模特胸口的外套","下单","Black goes with everything you own, tap the cart and grab one."),
], "拉上以前"+OPENST+"；", "帽子一直搭在背后")

P,S="黑色工装裤","棕色徒步靴"; H="帽子戴着"
C=build("方案469-冬季房车营地-蓝色款毛里外套-15秒",REF("蓝色"),
 "冬天的白天，一处房车营地，一辆白色房车停在雪地上，门口放着两把折叠椅，地上有车轮印和脚印；光线明亮，太阳从镜头左边斜着照过来。",
 wear("芥末黄色","蓝色",OPENST,P,S,"一开始搭在背后"),"藏蓝色","蓝色",voice("三十五岁左右","声音踏实"),[
 row(1,M,"手持，轻轻晃",f"模特穿着{P}和{S}，外套{O}，帽子搭在背后。{ROWING}；{FACE}。视觉中心是往后收的手肘和肩膀","后背不绷","Pull back like you're rowing and the back never feels tight"),
 row(2,"中景","手持，往前走近",f"{L}；{FACE}","短绒毛","the left side is full of thick striped plush"),
 row(3,"中景","手持，轻轻晃",f"{R}；{FACE}","暗袋","the right side adds a red zip pocket for your wallet"),
 row(4,"近景，腰部","手持，往前走近",f"{O}，帽子搭在背后。{POCK}。视觉中心是腰部拉链口袋","拉链侧袋"),
 row(5,M,"手持，往后退一步",f"{O}。{HOOD}；{FACE}。视觉中心是戴好的帽子","帽子","hood up and the toggles keep it snug when the wind picks up"),
 row(6,"全身","手持，往后退两步",f"{H}，{O}。{TALK}，说完笑着点一下头的那一刻，视频结束。视觉中心是模特胸口的外套","下单","Navy is easy to wear every day, so get yours before it sells out."),
], "", "帽子戴上以后一直戴着")
os.makedirs("/tmp/out",exist_ok=True)
for n,x in zip(range(467,470),[A,B,C]): open(f"/tmp/out/{n}.txt","w",encoding="utf-8").write(x+"\n"); print(n,len(x))
open("/tmp/out/467-469.txt","w",encoding="utf-8").write("\n\n\n".join([A,B,C])+"\n")
