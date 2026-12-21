# 照 458 爆款脚本，只换场景（用户 12-21 12:38）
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
def PROD(c): return f"产品：{c}多口袋加绒马甲：哑光面料，立领，前面一条拉链，拉链只有一个拉链头，没有袖子，长度到胯部；镜头左边胸口一块刺绣标，下面一个竖拉链口袋，镜头右边胸口一个小拉链口袋，下摆两侧各一个斜拉链口袋，位置都和参考图一样；两片前襟翻过来的那一面是一整片军绿色摇粒绒，又软又厚，立领翻过来的那一面也是摇粒绒，两片前襟翻过来那一面的下摆各有一个拉链内袋。"
def CON(k, op, hood, top): return "约束："+FAST+op+f"全片只有模特一个人，长相不变；全片只有模特一个人在说话，所有台词都是模特说的；马甲全程是{k}款，和参考图一样不变形；全片出现的字只有马甲胸口刺绣标上的字。"
def wear(top, k, zip_, P, S, hood): return f"模特：就是模特参考图里的这个男人，长相不变。模特上身穿一件{top}素面加厚长袖圆领卫衣，宽松，卫衣面料厚实，肚子前面的布面平平整整，袖子到手腕；卫衣外面套着{k}款马甲，{zip_}；模特下身穿{P}，脚上穿{S}。"
def voice(age, tone): return f"声音：{age}的美国男人，{tone}，音量适中，全片音量不变；{MIC}；美式英语口播，语速偏快；全片只有模特一个人在说话；无背景音乐。"
def row(n, shot, cam, act, sell, line=None): return f"| {n} | {T[n-1]} | {shot} | {cam} | {act} | {sell} | "+("{"+line+"}" if line else "无")+" |"
def build(title, ref, scene, w, c, k, v, rows, op, hood):
    top=re.search(r"穿一件(.+?)素面", w).group(1)
    return "\n".join([title, TOP, ref, "场景："+scene+VC+CAM, w, PROD(c), "道具：无。", v, "分镜脚本：", HEAD]+rows+[CON(k, op, hood, top)])
O="拉链敞开"; M="中景，头顶到大腿"


REF="参考图：@=模特；@=军绿色马甲正面；@=马甲内里，严格按照参考图上衣服的细节生成"
OPENV=OPENST.replace("外套","马甲")
UNZIPV=UNZIP; UPV=lambda to: UP(to)
COUNT="模特用镜头左边那只手的食指依次点一下胸口两个小拉链口袋，再点一下下摆两侧的两个斜拉链口袋，口袋拉链都拉着"; unverified("数口袋")
SPREAD="模特双手抓住两片前襟的边缘往两边撑开，两片前襟翻过来的那一面整片军绿色摇粒绒露出来，停一下再放回去"; unverified("撑开马甲看内里")
INPOCK="模特用镜头左边那只手捏住镜头左边那片前襟往外翻开一个手掌宽，露出下摆处的拉链内袋，内袋拉链拉着；然后把前襟放回去"; unverified("翻前襟看内袋")
PRESSF="模特用镜头右边那只手捏住镜头右边那片前襟往外翻开，另一只手四根手指按进摇粒绒里，松开后绒面鼓回来；然后把前襟放回去"; unverified("按摇粒绒")
TUCK="模特下巴往立领里缩一下，立领贴着下巴挡住脖子"; unverified("缩下巴看立领")
CHESTP="镜头左边胸口的刺绣标和下面的竖拉链口袋在画面中间，拉链拉着；模特的手不碰口袋"
R=action("翻前襟看绒（四色）").replace("米色绒","军绿色摇粒绒"); L=action("翻左边前襟看绒（四色）（未验证 12-10，镜像）").replace("米色绒","军绿色摇粒绒")
SIDEV="模特双手插进下摆两侧的斜口袋，往镜头左边侧过身给镜头看侧面，再转回正面"

P,S="卡其色工装裤","棕色工装靴"
OUT=[]
OUT.append(build("方案482-森林营地篝火旁-军绿色多口袋加绒马甲-15秒",REF,
 "冬天清晨，松树林里的营地，地上一圈石头围着的篝火冒着细烟，旁边一顶橙色帐篷和一把红色折叠椅，雪地上有靴印；光线明亮，清晨的暖色阳光从镜头左边穿过树林斜着照过来。",
 wear("黑色","军绿色",OPENV,P,S,""),"军绿色","军绿色",voice("四十岁左右","声音沉稳"),[
 row(1,M,"手持，轻轻晃",f"模特穿着{P}和{S}，马甲{O}。{COUNT}；{FACE}。视觉中心是马甲上的口袋","多口袋","Count them, one, two, three, four zip pockets right on the front"),
 row(2,"中景","手持，往前走近",f"{O}。{R}；{FACE}","加绒","flip it open, thick soft fleece all the way down"),
 row(3,"中景","手持，轻轻晃",f"{O}。{L}；{FACE}","内袋","same on the left, plus zip pockets inside for your phone"),
 row(4,M,"手持，往后退一步",f"{UP('下巴')}；{FACE}。视觉中心是立起来的立领","立领","zip it to the chin and the fleece collar keeps the cold out"),
 row(5,"近景，领口","手持，往前走近","拉链拉在下巴。立领立起来贴着下巴，立领翻过来那一面的摇粒绒露出一点。视觉中心是立领","立领加绒"),
 row(6,"全身","手持，往后退两步",f"拉链拉在下巴。{TALK}，说完笑着点一下头的那一刻，视频结束。视觉中心是模特身上的马甲","下单","Made for camping, hunting or just everyday, grab one in my shop."),
], "拉上以前"+OPENV+"；", ""))
OUT.append(build("方案483-河边小船码头-军绿色多口袋加绒马甲-15秒",REF,
 "冬天清晨，河边的小船码头，一条绿色铝皮小船系在木桩上，码头上放着一个红色钓具箱和一卷绳子，河面有薄冰，木板上有靴印；光线明亮，清晨的暖色阳光从镜头右边斜着照过来。",
 wear("黑色","军绿色",OPENV,P,S,""),"军绿色","军绿色",voice("四十岁左右","声音沉稳"),[
 row(1,M,"手持，轻轻晃",f"模特穿着{P}和{S}，马甲{O}。{COUNT}；{FACE}。视觉中心是马甲上的口袋","多口袋","One, two, three, four, look at all these zip pockets up front"),
 row(2,"中景","手持，往前走近",f"{O}。{R}；{FACE}","加绒","open the right side, thick soft fleece from top to bottom"),
 row(3,"中景","手持，轻轻晃",f"{O}。{L}；{FACE}","内袋","the left side matches, with zip pockets inside for your stuff"),
 row(4,M,"手持，往后退一步",f"{UP('下巴')}；{FACE}。视觉中心是立起来的立领","立领","zip it all the way up and the fleece collar blocks the wind"),
 row(5,"近景，领口","手持，往前走近","拉链拉在下巴。立领立起来贴着下巴，立领翻过来那一面的摇粒绒露出一点。视觉中心是立领","立领加绒"),
 row(6,"全身","手持，往后退两步",f"拉链拉在下巴。{TALK}，说完笑着点一下头的那一刻，视频结束。视觉中心是模特身上的马甲","下单","Great for the boat, the woods or every day, grab one in my shop."),
], "拉上以前"+OPENV+"；", ""))
OUT.append(build("方案484-打猎小屋门廊-军绿色多口袋加绒马甲-15秒",REF,
 "冬天清晨，林子里的木头小屋门廊，门边挂着一件橙色打猎背心，墙上靠着一把雪铲，门廊栏杆上积着雪，木地板上有靴印；光线明亮，清晨的暖色阳光从镜头左边斜着照过来。",
 wear("黑色","军绿色",OPENV,P,S,""),"军绿色","军绿色",voice("四十岁左右","声音沉稳"),[
 row(1,M,"手持，轻轻晃",f"模特穿着{P}和{S}，马甲{O}。{COUNT}；{FACE}。视觉中心是马甲上的口袋","多口袋","One, two, three, four, you get zip pockets everywhere on the front"),
 row(2,"中景","手持，往前走近",f"{O}。{R}；{FACE}","加绒","flip the right side and it's thick soft fleece all the way down"),
 row(3,"中景","手持，轻轻晃",f"{O}。{L}；{FACE}","内袋","the left side too, with zip pockets inside for your phone"),
 row(4,M,"手持，往后退一步",f"{UP('下巴')}；{FACE}。视觉中心是立起来的立领","立领","zip it to the chin and that fleece collar keeps your neck warm"),
 row(5,"近景，领口","手持，往前走近","拉链拉在下巴。立领立起来贴着下巴，立领翻过来那一面的摇粒绒露出一点。视觉中心是立领","立领加绒"),
 row(6,"全身","手持，往后退两步",f"拉链拉在下巴。{TALK}，说完笑着点一下头的那一刻，视频结束。视觉中心是模特身上的马甲","下单","Built for hunting season and every day, grab one in my shop."),
], "拉上以前"+OPENV+"；", ""))
import os
for n,x in zip(range(482,485),OUT): open(f"/tmp/out/{n}.txt","w",encoding="utf-8").write(x+"\n"); print(n,len(x))
open("/tmp/out/482-484.txt","w",encoding="utf-8").write("\n\n\n".join(OUT)+"\n")
