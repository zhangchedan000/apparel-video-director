import sys, os; sys.path.insert(0, os.path.dirname(__file__))
from 拼提示词 import *
VC=fixed("视觉中心"); CAM=fixed("运镜"); QC=fixed("画质约束"); FAST=fixed("快节奏"); MIC=fixed("隐藏麦"); OPENST=fixed("敞开拉链状态")
R=action("CLAW 翻前襟"); L=action("CLAW 翻左边前襟（未验证 12-10，照 CLAW 翻前襟镜像）")
UNZIP=action("拉开外套"); CORD=action("拉帽绳").replace("[银色绳头 / 黑色调节扣]","黑色调节扣")
T=["0-2.5秒","2.5-5秒","5-7.5秒","7.5-10秒","10-12.5秒","12.5-15秒"]
HEAD="| 序号 | 时间 | 景别 | 机位/运镜 | 画面动作 | 展示的卖点 | 口播原文 |"
FACE="模特的脸一直在画面里，对着镜头说话"; TALK="模特眼睛看着镜头，张嘴对着镜头说话"
PROD="产品：藏蓝色连帽外套：哑光面料，胸口一个白色小Logo，位置和参考图一样，前面一条挡风门襟盖住拉链，拉链只有一个拉链头，高立领，帽子两边各一个黑色调节扣，两侧腰部各一条竖着的细拉链口袋，长度到胯部；两片前襟翻开那一面是一整片黑色和深棕色竖条纹交替的短绒毛，毛长一到两厘米，又密又软，有一层柔和的丝光；镜头右边那片前襟翻开那一面有一条竖着的红色拉链暗袋。"
CON="约束："+QC+FAST+"拉开以后"+OPENST+"；全片只有模特一个人，长相不变；全片只有模特一个人在说话，所有台词都是模特说的；外套全程是蓝色款，和参考图一样不变形；帽子一直搭在背后；红色暗袋在镜头右边那片前襟翻开那一面，拉链一直拉着；全片出现的字只有外套胸口的Logo。"
P,S="军绿色工装裤","黑色雪地靴"; O="拉链敞开"; M="中景，头顶到大腿"; Z="拉链拉在下巴"
POCK=action("看外套侧袋"); SIDE=action("侧身看版型"); UNZIP=action("拉开外套")
def row(n, shot, cam, act, sell, line=None): return f"| {n} | {T[n-1]} | {shot} | {cam} | {act} | {sell} | "+("{"+line+"}" if line else "无")+" |"
A="\n".join(["方案408-家里车库工作间-蓝色款毛里外套-15秒","参考图：@=模特；@=蓝色款；@=前襟条纹短绒毛细节",
 "场景：冬天的白天，家里车库改成的工作间，白色墙面，灯光很亮，墙边一排红色工具柜，墙上挂着一把黄色雪铲和几条彩色绳子，卷帘门开着，门外是白雪和蓝天；屋里光线明亮，画面颜色饱满。"+VC+CAM,
 f"模特：就是模特参考图里的这个男人，长相不变。模特上身穿一件白色素面加厚长袖圆领卫衣，宽松，卫衣面料厚实，肚子前面的布面平平整整，袖子到手腕；卫衣外面套着蓝色款外套，{Z}，帽子搭在背后；模特下身穿{P}，脚上穿{S}。",
 PROD,"道具：无。",
 f"声音：四十岁左右的美国男人，声音温厚踏实，音量适中，全片音量不变；{MIC}；美式英语口播，语速偏快；全片只有模特一个人在说话；无背景音乐。",
 "分镜脚本：",HEAD,
 row(1,"全身","手持，轻轻晃",f"模特穿着{P}和{S}，外套{Z}。{SIDE}；{TALK}。视觉中心是外套侧面的版型","版型","This navy one looks sharp from every angle, take a look at the side"),
 row(2,"近景，腰部","手持，轻轻晃",f"{Z}。{POCK}。视觉中心是腰部拉链口袋","拉链侧袋"),
 row(3,M,"手持，往后退一步",f"{UNZIP}；{FACE}。视觉中心是拉开的前襟","一拉到底","unzip it all the way from the collar and look inside"),
 row(4,"中景","手持，轻轻晃",f"{R}；{FACE}","暗袋","striped plush on the right plus a red zip pocket for cash"),
 row(5,"中景","手持，轻轻晃",f"{L}；{FACE}","两边都是绒毛","the left side is just as thick and soft to the touch"),
 row(6,"全身","手持，往后退两步",f"{O}。{TALK}，说完笑着点一下头的那一刻，视频结束。视觉中心是模特胸口的外套","下单","Navy goes with jeans, khakis, anything, grab it below today."),
 CON])
os.makedirs("/tmp/out",exist_ok=True); open("/tmp/out/408.txt","w",encoding="utf-8").write(A+"\n"); print(len(A)); print(report())
