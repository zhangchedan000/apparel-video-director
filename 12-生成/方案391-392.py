import sys, os; sys.path.insert(0, os.path.dirname(__file__))
from 拼提示词 import *
VC=fixed("视觉中心"); CAM=fixed("运镜"); QC=fixed("画质约束"); FAST=fixed("快节奏"); MIC=fixed("隐藏麦"); OPEN=fixed("敞开拉链状态")
R=action("翻前襟看绒（四色）"); L=action("翻左边前襟看绒（四色）（未验证 12-10，镜像）")
UP=lambda to: action("拉上外套").replace("[胸口 / 下巴]", to)
HOOD=action("戴帽子"); CORD=action("拉帽绳").replace("[银色绳头 / 黑色调节扣]","银色绳头")
ARMS="模特双臂一起举过头顶，手掌朝前，停一下再放下，外套下摆只往上提一点，卫衣一直盖住腰"
TWIST="模特双手叉腰，上身往镜头左边转四十五度，再往镜头右边转四十五度，回到正面"
T=["0-2.5秒","2.5-5秒","5-7.5秒","7.5-10秒","10-12.5秒","12.5-15秒"]
HEAD="| 序号 | 时间 | 景别 | 机位/运镜 | 画面动作 | 展示的卖点 | 口播原文 |"
def prod(c): return f"产品：{c}连帽外套：斜条压纹面料，防风防泼水；帽子连在衣服上，脸两边各一根黑色帽绳，绳头是银色金属；前面一条拉链，拉链只有一个拉链头；两侧腰部各一个拉链口袋；袖口和下摆是罗纹收口；长度到胯部；两片前襟翻开那一面是一整片平整的米色短绒，从领口到下摆连成一片，又密又软。"
def con(c): return "约束："+QC+FAST+f"全片只有模特一个人，长相不变；全片只有模特一个人在说话，所有台词都是模特说的；外套全程是{c}款，和参考图一样不变形；两片前襟翻开那一面，从领口到下摆全部都是米色绒面。"
def wear(top, c, pants, shoe, hood): return f"模特：就是模特参考图里的这个男人，长相不变。模特上身穿一件{top}素面加厚长袖圆领卫衣，宽松，卫衣面料厚实，肚子前面的布面平平整整，袖子到手腕；卫衣外面套着{c}款外套，{OPEN}，帽子{hood}；模特下身穿{pants}，脚上穿{shoe}。"
def voice(age, tone): return f"声音：{age}的美国男人，{tone}，音量适中，全片音量不变；{MIC}；美式英语口播，语速偏快，约1.3倍；全片只有模特一个人在说话；无背景音乐。"
def row(n, shot, cam, act, sell, line=None): return f"| {n} | {T[n-1]} | {shot} | {cam} | {act} | {sell} | "+("{"+line+"}" if line else "无")+" |"
def build(title, ref, scene, w, c, v, rows): return "\n".join([title, ref, "场景："+scene+VC+CAM, w, prod(c), "道具：无。", v, "分镜脚本：", HEAD]+rows+[con(c)])
P1,S1="黑色直筒工装裤","驼色雪地靴"
A=build("方案391-家里壁炉客厅-棕色款连帽加绒外套-15秒","参考图：@=模特；@=棕色款；@=米色绒内里细节",
 "冬天的白天，温暖明亮的客厅，红砖壁炉里生着火，旁边一棵挂满红球和金色彩灯的圣诞树，落地窗外正在下雪，窗外是白色的院子；屋里光线明亮，画面颜色饱满。",
 wear("白色","棕色",P1,S1,"搭在背后"),"棕色",voice("三十多岁","声音温暖放松"),[
 row(1,"中景，头顶到大腿","手持，轻轻晃",f"模特穿着{P1}和{S1}，外套拉链敞开。{ARMS}；模特眼睛看着镜头，对着镜头说话。视觉中心是抬起的肩膀和袖子","活动不卡","Arms up, full stretch, and the shoulders never feel tight,"),
 row(2,"中景，头顶到大腿","手持靠近",f"{R}；模特笑着对着镜头说话。视觉中心是米色绒","米色加绒","flip it open, soft cream fleece from collar to hem,"),
 row(3,"中景，头顶到大腿","手持，轻轻晃",f"{L}；模特挑一下眉，对着镜头说话。视觉中心是米色绒","两边都是绒","other side too, cozy enough to wear inside,"),
 row(4,"中景，头顶到大腿","手持，往后退一步",f"{UP('胸口')}；模特点一下头，对着镜头说话。视觉中心是拉好的外套前片","拉上利落","zip it to the chest and you're ready to head out,"),
 row(5,"全身","手持，往后退两步拉远","拉链在胸口。模特双手插进外套两侧口袋，眼睛看着镜头，张嘴对着镜头说话。视觉中心是外套的长度","到胯不臃肿","it stops right at the hip and feels light all day,"),
 row(6,"全身","手持，轻轻晃","拉链在胸口。模特眼睛看着镜头，张嘴对着镜头说话，说完笑着点一下头的那一刻，视频结束。视觉中心是模特胸口的外套","下单","brown is my pick this year, grab yours from the shop tab."),
])
P2,S2="卡其色工装裤","黑色运动鞋"
B=build("方案392-户外用品卖场-蓝色款连帽加绒外套-15秒","参考图：@=模特；@=蓝色款；@=米色绒内里细节",
 "冬天的户外用品店里，一排排挂满红色、黄色、绿色的羽绒服，墙上挂着几块彩色雪板，货架上摆着橙色滑雪头盔，门口玻璃窗外是白雪；店里灯光明亮，画面颜色饱满。",
 wear("酒红色","蓝色",P2,S2,"一开始搭在背后"),"蓝色",voice("三十岁左右","声音利落有劲"),[
 row(1,"全身","手持，轻轻晃",f"模特穿着{P2}和{S2}，外套拉链敞开，帽子搭在背后。{TWIST}；模特眼睛看着镜头，张嘴对着镜头说话。视觉中心是转动的上身","不紧绷","Twist left, twist right, this jacket moves with you,"),
 row(2,"中景，头顶到大腿","手持，往前走近",f"{HOOD}；模特对着镜头说话。视觉中心是戴好的帽子","防风帽子","hood up in one move when the wind picks up,"),
 row(3,"中景，头顶到大腿","手持，轻轻晃",f"帽子戴着。{CORD}；模特眯一下眼，对着镜头说话。视觉中心是收紧的帽子边","帽子收紧","pull the silver tips and it closes in snug,"),
 row(4,"中景，头顶到大腿","手持靠近",f"帽子戴着。{R}；模特笑着对着镜头说话。视觉中心是米色绒","米色加绒","under the shell there's plush cream fleece,"),
 row(5,"中景，头顶到大腿","手持，轻轻晃",f"帽子戴着。{L}；模特挑一下眉，对着镜头说话。视觉中心是米色绒","两边都是绒","on both sides, all the way down to the hem,"),
 row(6,"全身","手持，往后退两步拉远","帽子戴着。模特眼睛看着镜头，张嘴对着镜头说话，说完笑着点一下头的那一刻，视频结束。视觉中心是模特胸口的外套","下单","the blue one is ready to ship, tap the link below."),
])
os.makedirs("/tmp/out",exist_ok=True); open("/tmp/out/391-392.txt","w",encoding="utf-8").write(A+"\n\n\n"+B+"\n"); print(len(A),len(B))
