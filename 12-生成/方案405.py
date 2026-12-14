import sys, os; sys.path.insert(0, os.path.dirname(__file__))
from 拼提示词 import *
VC=fixed("视觉中心"); CAM=fixed("运镜"); QC=fixed("画质约束"); FAST=fixed("快节奏"); MIC=fixed("隐藏麦"); OPENST=fixed("敞开拉链状态")
R=action("CLAW 翻前襟"); L=action("CLAW 翻左边前襟（未验证 12-10，照 CLAW 翻前襟镜像）")
UNZIP=action("拉开外套"); CORD=action("拉帽绳").replace("[银色绳头 / 黑色调节扣]","黑色调节扣")
T=["0-2.5秒","2.5-5秒","5-7.5秒","7.5-10秒","10-12.5秒","12.5-15秒"]
HEAD="| 序号 | 时间 | 景别 | 机位/运镜 | 画面动作 | 展示的卖点 | 口播原文 |"
FACE="模特的脸一直在画面里，对着镜头说话"; TALK="模特眼睛看着镜头，张嘴对着镜头说话"
PROD="产品：黑色连帽外套：哑光面料，胸口一个白色小Logo，位置和参考图一样，前面一条挡风门襟盖住拉链，拉链只有一个拉链头，高立领，帽子两边各一个黑色调节扣，两侧腰部各一条竖着的细拉链口袋，长度到胯部；两片前襟翻开那一面是一整片黑色和深棕色竖条纹交替的短绒毛，毛长一到两厘米，又密又软，有一层柔和的丝光；镜头右边那片前襟翻开那一面有一条竖着的红色拉链暗袋。"
CON="约束："+QC+FAST+"拉开以后"+OPENST+"；全片只有模特一个人，长相不变；全片只有模特一个人在说话，所有台词都是模特说的；外套全程是黑色款，和参考图一样不变形；帽子全程戴着；红色暗袋在镜头右边那片前襟翻开那一面，拉链一直拉着；全片出现的字只有外套胸口的Logo。"
P,S="卡其色工装裤","棕色工装靴"; H="帽子戴着"; O="拉链敞开"; M="中景，头顶到大腿"
def row(n, shot, cam, act, sell, line=None): return f"| {n} | {T[n-1]} | {shot} | {cam} | {act} | {sell} | "+("{"+line+"}" if line else "无")+" |"
A="\n".join(["方案405-雪后滑雪小镇主街-黑色款毛里外套-15秒","参考图：@=模特；@=黑色款；@=前襟条纹短绒毛和红色暗袋",
 "场景：雪后晴朗的冬天上午，天空湛蓝，滑雪小镇的主街，两边是一排红色、黄色、蓝色的木头小店，屋檐挂着冰柱和彩色串灯，路边堆着白雪，远处是白色雪山，模特说话时呼出白气；阳光照在模特正面，画面明亮，颜色饱满。"+VC+CAM,
 f"模特：就是模特参考图里的这个男人，长相不变。模特上身穿一件宝蓝色素面加厚长袖圆领卫衣，宽松，卫衣面料厚实，肚子前面的布面平平整整，袖子到手腕；卫衣外面套着黑色款外套，拉链拉在下巴，帽子戴在头上；模特下身穿{P}，脚上穿{S}。",
 PROD,"道具：无。",
 f"声音：三十岁左右的美国男人，声音清亮有精神，音量适中，全片音量不变；{MIC}；美式英语口播，语速偏快；全片只有模特一个人在说话；无背景音乐。",
 "分镜脚本：",HEAD,
 row(1,M,"手持，轻轻晃",f"模特穿着{P}和{S}，外套拉链拉在下巴，{H}。{CORD}，帽子边收紧贴住脸；{FACE}。视觉中心是收紧的帽子边","帽子挡风","Hood up, pull the toggles, and the wind stays off your face"),
 row(2,M,"手持，轻轻晃",f"{H}。{UNZIP}；{FACE}。视觉中心是拉开的前襟","一拉到底","now unzip it and look at this lining"),
 row(3,"中景","手持靠近",f"{R}；{FACE}","暗袋","dense striped plush plus a red zip pocket for your cards"),
 row(4,M,"手持，轻轻晃",f"{L}；{FACE}","两边都是绒毛","the other side has the same soft thick plush"),
 row(5,"全身","手持，往后退两步拉远",f"{H}，{O}。模特往前迈一步站稳；{TALK}。视觉中心是外套的长度","到胯版型","with the hood on, your head and ears stay totally covered"),
 row(6,"全身","手持，轻轻晃",f"{H}，{O}。{TALK}，说完笑着点一下头的那一刻，视频结束。视觉中心是模特胸口的外套","下单","Real winter needs a real jacket, grab this one today."),
 CON])
os.makedirs("/tmp/out",exist_ok=True); open("/tmp/out/405.txt","w",encoding="utf-8").write(A+"\n"); print(len(A)); print(report())
