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


def REF(k, c): return f"参考图：@=模特；@={k}款，是这件连帽外套拉链拉上时的正面样子，{c}哑光面料，胸口一个白色小Logo，高立领；@={k}款前襟短绒毛和红色暗袋，是同一件外套把前襟翻开后看到的那一面，黑色和深棕色竖条纹短绒毛，镜头右边那片有一条红色拉链暗袋"
STRETCH="模特两只手十指交叉，手臂往头顶伸直，身体往镜头左边侧弯一下，再回正放下，外套下摆只往上提一点，卫衣一直盖住腰"; unverified("伸懒腰侧弯")
WOOD="模特双手从皮卡后斗里抱起一捆木柴，抬到胸前，再放回后斗里，两只手空出来"; unverified("搬木柴")
REACH="模特镜头左边那只手从头顶绕过去，摸到镜头右边肩膀后面，停一下放下，再换镜头右边那只手做一次"; unverified("单臂绕肩")
FOLD="模特双手抱在胸前，手臂放在外套前襟外面"

P,S="深灰色直筒牛仔裤","黑色马丁靴"; Z="拉链拉在胸口"
A=build("方案455-户外溜冰场边-黑色款毛里外套-15秒",REF("黑色","黑色"),
 "冬天的白天，小镇的户外溜冰场边，围栏后面有几个人在滑冰，长椅上放着一双冰鞋，地上有刮起来的冰屑和脚印；光线明亮，太阳从镜头左边斜着照过来。",
 wear("酒红色","黑色",Z,P,S,"搭在背后"),"黑色","黑色",voice("三十岁左右","声音爽快"),[
 row(1,M,"手持，轻轻晃",f"模特穿着{P}和{S}，外套{Z}。{STRETCH}；{FACE}。视觉中心是伸直的手臂和肩膀","肩膀不紧","Stretch all the way up and lean over, the shoulders never feel tight"),
 row(2,M,"手持，轻轻晃",f"{UNZIP}；{FACE}。视觉中心是拉开的前襟","一拉到底","unzip it and look at what's inside this jacket"),
 row(3,"中景","手持，往前走近",f"{R}；{FACE}","暗袋","the right side has striped plush and a red zip pocket"),
 row(4,"中景","手持，轻轻晃",f"{L}；{FACE}","两边都是绒毛","and the left side has the same dense short plush"),
 row(5,"近景，胸口","手持，往前走近",f"{O}。胸口的白色Logo和高立领清楚。视觉中心是胸口的Logo","Logo"),
 row(6,"全身","手持，往后退两步",f"{O}。{FOLD}，{TALK}，说完笑着点一下头的那一刻，视频结束。视觉中心是模特胸口的外套","下单","Black matches everything you own, so tap the cart and grab one now."),
], "拉开以后"+OPENST+"；", "帽子一直搭在背后")

P,S="卡其色工装裤","棕色工装靴"; Z="拉链拉在胸口"
B=build("方案456-自家后院皮卡旁-蓝色款毛里外套-15秒",REF("蓝色","藏蓝色"),
 "冬天的白天，自家后院，一辆旧皮卡停在雪地上，后斗里码着木柴，院子里有脚印和车辙；光线明亮，太阳从镜头右边斜着照过来。",
 wear("灰绿色","蓝色",OPENST,P,S,"搭在背后"),"藏蓝色","蓝色",voice("三十五岁左右","声音踏实"),[
 row(1,M,"手持，轻轻晃",f"模特穿着{P}和{S}，外套{O}。{WOOD}；{FACE}。视觉中心是抬起的手臂和肩膀","肩膀灵活","Lift the firewood and the back never pulls tight"),
 row(2,"中景","手持，往前走近",f"{R}；{FACE}","暗袋","flip the right side, short striped plush and a red zip pocket"),
 row(3,"中景","手持，轻轻晃",f"{L}；{FACE}","两边都是绒毛","the left side is lined the same, soft and warm"),
 row(4,"全身","手持，往后退两步",f"{O}。{SIDE}；{TALK}。视觉中心是外套侧面的版型","版型","it hits right at the hip with a clean straight cut"),
 row(5,M,"手持，往前走近",f"{UP('胸口')}；{FACE}。视觉中心是拉上的门襟","挡风门襟","zip it up and the storm flap covers the zipper"),
 row(6,"全身","手持，往后退两步",f"{Z}。{TALK}，说完笑着点一下头的那一刻，视频结束。视觉中心是模特胸口的外套","下单","Navy looks sharp on everybody, get yours today."),
], "拉上以前"+OPENST+"；", "帽子一直搭在背后")

P,S="黑色工装裤","棕色徒步靴"; Z="拉链拉在下巴"; H="帽子戴着"
C=build("方案457-圣诞树售卖场-黑色款毛里外套-15秒",REF("黑色","黑色"),
 "冬天的白天，路边的圣诞树售卖场，一排排用网捆好的圣诞树靠在木架上，挂着手写的价格牌，地上有掉落的松针和脚印；光线明亮，太阳从镜头左边斜着照过来。",
 wear("藏蓝色","黑色",OPENST,P,S,"搭在背后"),"黑色","黑色",voice("二十多岁","声音轻快"),[
 row(1,M,"手持，轻轻晃",f"模特穿着{P}和{S}，外套{O}，帽子搭在背后。{REACH}；{FACE}。视觉中心是绕过头顶的手臂","后背不绷","Reach over to the other shoulder and the back stretches right with you"),
 row(2,"中景","手持，往前走近",f"{L}；{FACE}","短绒毛","the left side is full of thick striped plush"),
 row(3,"中景","手持，轻轻晃",f"{R}；{FACE}","暗袋","the right side adds a red zip pocket for your wallet"),
 row(4,M,"手持，轻轻晃",f"{UP('下巴')}；{FACE}。视觉中心是立起来的高领","高立领","zip it to the chin and the tall collar blocks the wind"),
 row(5,"近景，领口","手持，往前走近",f"{Z}，帽子搭在背后。高立领立起来贴着下巴，挡风门襟盖住拉链。视觉中心是高立领","挡风门襟"),
 row(6,"全身","手持，往后退两步",f"{Z}，帽子搭在背后。模特双手插进两侧腰部口袋，{TALK}，说完笑着点一下头的那一刻，视频结束。视觉中心是模特胸口的外套","下单","Black goes with every tree lot run this winter, grab yours below."),
], "拉上以前"+OPENST+"；", "帽子一直搭在背后")
os.makedirs("/tmp/out",exist_ok=True)
for n,x in zip(range(455,458),[A,B,C]): open(f"/tmp/out/{n}.txt","w",encoding="utf-8").write(x+"\n"); print(n,len(x))
open("/tmp/out/455-457.txt","w",encoding="utf-8").write("\n\n\n".join([A,B,C])+"\n")
