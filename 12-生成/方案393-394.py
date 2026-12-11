import sys, os; sys.path.insert(0, os.path.dirname(__file__))
from 拼提示词 import *
VC=fixed("视觉中心"); CAM=fixed("运镜"); QC=fixed("画质约束"); FAST=fixed("快节奏"); MIC=fixed("隐藏麦"); OPENST=fixed("敞开拉链状态")
R=action("CLAW 翻前襟"); L=action("CLAW 翻左边前襟（未验证 12-10，照 CLAW 翻前襟镜像）")
UNZIP=action("拉开外套"); UP=lambda to: action("拉上外套").replace("[胸口 / 下巴]", to)
ARMS="模特双臂一起举过头顶，手掌朝前，停一下再放下，外套下摆只往上提一点，卫衣一直盖住腰"
TWIST="模特双手插进外套两侧口袋，上身往镜头左边转四十五度，再往镜头右边转四十五度，回到正面"
T=["0-2.5秒","2.5-5秒","5-7.5秒","7.5-10秒","10-12.5秒","12.5-15秒"]
HEAD="| 序号 | 时间 | 景别 | 机位/运镜 | 画面动作 | 展示的卖点 | 口播原文 |"
PROD="产品：黑色连帽外套：哑光面料，胸口镜头右边一个白色小Logo，前面一条挡风门襟盖住拉链，拉链只有一个拉链头，高立领，两侧腰部各一条竖着的细拉链口袋，长度到胯部；两片前襟翻开那一面是一整片黑色和深棕色竖条纹交替的长毛，又密又厚，有柔和的光泽；镜头右边那片前襟翻开那一面有一条竖着的红色拉链暗袋。"
CON="约束："+QC+FAST+"全片只有模特一个人，长相不变；全片只有模特一个人在说话，所有台词都是模特说的；外套全程是黑色款，和参考图一样不变形；红色暗袋在镜头右边那片前襟翻开那一面，拉链一直拉着；全片出现的字只有外套胸口的Logo。"
REF="参考图：@=模特；@=黑色款；@=前襟条纹长毛细节"
def wear(top, jacket, pants, shoe): return f"模特：就是模特参考图里的这个男人，长相不变。模特上身穿一件{top}素面加厚长袖圆领卫衣，宽松，卫衣面料厚实，肚子前面的布面平平整整，袖子到手腕；卫衣外面套着{jacket}；模特下身穿{pants}，脚上穿{shoe}。"
def voice(age, tone): return f"声音：{age}的美国男人，{tone}，音量适中，全片音量不变；{MIC}；美式英语口播，语速偏快，约1.3倍；全片只有模特一个人在说话；无背景音乐。"
def row(n, shot, cam, act, sell, line=None): return f"| {n} | {T[n-1]} | {shot} | {cam} | {act} | {sell} | "+("{"+line+"}" if line else "无")+" |"
def build(title, scene, w, v, rows): return "\n".join([title, REF, "场景："+scene+VC+CAM, w, PROD, "道具：无。", v, "分镜脚本：", HEAD]+rows+[CON])
P1,S1="浅蓝色直筒牛仔裤","白色运动鞋"
A=build("方案393-超市冬季货架-黑色款毛里外套-15秒",
 "冬天的超市里，一排冬季货架摆满红色包装的热可可和暖手宝，旁边堆着一摞红色购物篮，门口玻璃外是白雪；超市灯光明亮，画面颜色饱满。",
 wear("墨绿色","黑色款外套，"+OPENST+"，帽子搭在背后",P1,S1), voice("三十多岁","声音轻松自然"),[
 row(1,"中景","手持，轻轻晃",f"模特穿着{P1}和{S1}，外套拉链敞开。{ARMS}；模特眼睛看着镜头，对着镜头说话。视觉中心是抬起的肩膀和袖子","活动不卡","Arms up, and this jacket moves like nothing's there,"),
 row(2,"中景","手持靠近",f"{R}；模特笑着对着镜头说话。视觉中心是长毛","长毛暗袋","flip it open, long striped fur and a hidden red pocket,"),
 row(3,"中景","手持，轻轻晃",f"{L}；模特挑一下眉，对着镜头说话。视觉中心是长毛","两边都是长毛","the other side is just as thick and warm,"),
 row(4,"中景","手持，往后退一步",f"{UP('下巴')}；高立领立起来贴住下巴，模特下巴往领子里一缩，对着镜头说话。视觉中心是立起来的高领","高领挡风","zip it to the chin and that tall collar blocks the cold,"),
 row(5,"全身","手持，往后退两步拉远","拉链在下巴。模特往前迈一步，眼睛看着镜头，张嘴对着镜头说话。视觉中心是外套的长度","到胯不臃肿","it sits right at the hip, so it never feels bulky,"),
 row(6,"中景","手持靠近","拉链在下巴。模特笑着对着镜头说话，说完点一下头的那一刻，视频结束。视觉中心是模特胸口的外套","下单","Warm without the bulk, this one's in my shop below."),
])
P2,S2="深灰蓝色工装裤","棕色工装靴"
B=build("方案394-家里玄关-黑色款毛里外套-15秒",
 "冬天的白天，家里明亮的玄关，白色墙上挂着几条红色和黄色的针织围巾，墙边靠着一副红色雪橇，旁边的窗外正在下雪；屋里光线明亮，画面颜色饱满。",
 wear("芥末黄色","黑色款外套，拉链一开始拉在下巴，帽子搭在背后",P2,S2), voice("四十岁左右","声音沉稳有磁性"),[
 row(1,"中景","手持，轻轻晃",f"模特穿着{P2}和{S2}，拉链拉在下巴。{UNZIP}，整条前拉链只有一个拉链头，停在下摆底端；模特眼睛看着镜头，对着镜头说话。视觉中心是拉开的前襟","一拉到底","Unzip it all the way down and look what's waiting inside,"),
 row(2,"中景","手持靠近",f"{R}；模特笑着对着镜头说话。视觉中心是长毛","长毛暗袋","striped long fur, plus a red zip pocket for your cards,"),
 row(3,"中景","手持，轻轻晃",f"{L}；模特挑一下眉，对着镜头说话。视觉中心是长毛","两边都是长毛","and this side is pure fur, soft and seriously warm,"),
 row(4,"全身","手持，往后退两步拉远",f"{TWIST}；模特眼睛看着镜头，张嘴对着镜头说话。视觉中心是转动的上身","不紧绷","hands in the pockets, twist around, nothing feels tight,"),
 row(5,"全身","手持，轻轻晃","模特往前迈一步，眼睛看着镜头，张嘴对着镜头说话。视觉中心是外套的长度","版型","the matte shell keeps the whole look clean and simple,"),
 row(6,"中景","手持靠近","模特笑着对着镜头说话，说完点一下头的那一刻，视频结束。视觉中心是模特胸口的外套","下单","Black goes with every winter outfit, so tap below and grab one."),
])
os.makedirs("/tmp/out",exist_ok=True); open("/tmp/out/393-394.txt","w",encoding="utf-8").write(A+"\n\n\n"+B+"\n"); print(len(A),len(B))
