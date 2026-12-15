import sys, os; sys.path.insert(0, os.path.dirname(__file__))
from 拼提示词 import *
VC=fixed("视觉中心"); CAM=fixed("运镜"); QC=fixed("画质约束"); FAST=fixed("快节奏"); MIC=fixed("隐藏麦"); OPEN=fixed("敞开拉链状态")
R=action("翻前襟看绒（四色）"); L=action("翻左边前襟看绒（四色）（未验证 12-10，镜像）")
UNZIP=action("拉开外套"); UP=lambda to: action("拉上外套").replace("[胸口 / 下巴]", to)
HOOD=action("戴帽子"); CORD=action("拉帽绳").replace("[银色绳头 / 黑色调节扣]","银色绳头")
POCK=action("看外套侧袋"); SIDE=action("侧身看版型")
ARMS="模特双臂一起举过头顶，手掌朝前，停一下再放下，外套下摆只往上提一点，卫衣一直盖住腰"
TWIST="模特双手叉腰，上身往镜头左边转四十五度，再往镜头右边转四十五度，回到正面"
CUFF="模特抬起镜头左边那只手臂，让罗纹袖口正对着镜头；镜头右边那只手的拇指食指捏住袖口边往外拉开一指宽，松手后袖口弹回贴住手腕"; unverified("拉袖口")
JUMP="模特原地开合跳两下，双臂在头顶拍一下手，落地站稳，外套下摆只往上提一点，卫衣一直盖住腰"; unverified("开合跳")
FACE="模特的脸一直在画面里，对着镜头说话"; TALK="模特眼睛看着镜头，张嘴对着镜头说话"
T=["0-2.5秒","2.5-5秒","5-7.5秒","7.5-10秒","10-12.5秒","12.5-15秒"]
HEAD="| 序号 | 时间 | 景别 | 机位/运镜 | 画面动作 | 展示的卖点 | 口播原文 |"
def prod(c): return f"产品：{c}连帽外套：斜条压纹面料，防风防泼水；帽子连在衣服上，脸两边各一根黑色帽绳，绳头是银色金属；前面一条拉链，拉链只有一个拉链头；两侧腰部各一个拉链口袋；袖口和下摆是罗纹收口；长度到胯部；两片前襟翻开那一面是一整片平整的米色短绒，从领口到下摆连成一片，又密又软。"
def con(c, op=""): return "约束："+QC+FAST+op+f"全片只有模特一个人，长相不变；全片只有模特一个人在说话，所有台词都是模特说的；外套全程是{c}款，和参考图一样不变形；两片前襟翻开那一面，从领口到下摆全部都是米色绒面。"
def wear(top, c, zip_, pants, shoe, hood): return f"模特：就是模特参考图里的这个男人，长相不变。模特上身穿一件{top}素面加厚长袖圆领卫衣，宽松，卫衣面料厚实，肚子前面的布面平平整整，袖子到手腕；卫衣外面套着{c}款外套，{zip_}，帽子{hood}；模特下身穿{pants}，脚上穿{shoe}。"
def voice(age, tone): return f"声音：{age}的美国男人，{tone}，音量适中，全片音量不变；{MIC}；美式英语口播，语速偏快；全片只有模特一个人在说话；无背景音乐。"
def row(n, shot, cam, act, sell, line=None): return f"| {n} | {T[n-1]} | {shot} | {cam} | {act} | {sell} | "+("{"+line+"}" if line else "无")+" |"
def build(title, ref, scene, w, c, v, rows, op="", prop="无。"): return "\n".join([title, ref, "场景："+scene+VC+CAM, w, prod(c), "道具："+prop, v, "分镜脚本：", HEAD]+rows+[con(c, op)])
M="中景，头顶到大腿"; O="拉链敞开"

POUR=action("倒水").replace("[镜头X边那条大腿 / 那边肩膀]","镜头左边那边肩膀")

P,S="卡其色直筒工装裤","棕色工装靴"; H="帽子戴着"
A=build("方案416-雪后小镇面包店门口-蓝色款连帽加绒外套-15秒","参考图：@=模特；@=蓝色款；@=前襟翻开米色绒面",
 "雪后晴朗的冬天上午，天空湛蓝，小镇街角一家面包店门口，薄荷绿的木门和橱窗，橱窗里摆着彩色的圣诞饼干，门口挂着红色花环和金色铃铛，屋檐挂着彩色串灯，地上是白雪，模特说话时呼出白气；阳光照在模特正面，画面明亮，颜色饱满。",
 wear("白色","蓝色",OPEN,P,S,"一开始搭在背后"),"蓝色",voice("三十岁左右","声音明亮爽快"),[
 row(1,M,"手持，轻轻晃",f"模特穿着{P}和{S}，{O}，帽子搭在背后。{HOOD}；{FACE}。视觉中心是戴好的帽子","帽子","Pull the hood up and it fits snug around your head and ears"),
 row(2,M,"手持靠近",f"{H}，{O}。{R}；模特笑着，{FACE}。视觉中心是米色绒","米色加绒","flip the front open and the whole panel is cream fleece"),
 row(3,M,"手持，轻轻晃",f"{H}，{O}。{L}；{FACE}。视觉中心是米色绒","两边都是绒","the left side matches, soft and thick from top to bottom"),
 row(4,"近景，腰部","手持，往前走近",f"{H}，{O}。{POCK}。视觉中心是腰部拉链口袋","拉链侧袋"),
 row(5,"全身","手持，往后退两步",f"{H}，{O}。模特站稳，双手垂在身体两边；{TALK}。视觉中心是外套的长度和罗纹下摆","到胯版型","it falls right at the hip with ribbed cuffs that seal in heat"),
 row(6,"全身","手持，轻轻晃",f"{H}，{O}。{TALK}，说完笑着点一下头的那一刻，视频结束。视觉中心是模特胸口的外套","下单","The blue one looks great in the snow, it's ready to ship."),
])

P,S="黑色直筒牛仔裤","白色运动鞋"; H="帽子戴着"
B=build("方案417-室内攀岩馆-棕色款连帽加绒外套-15秒","参考图：@=模特；@=棕色款；@=米色绒面内里",
 "冬天的室内攀岩馆，一整面墙上布满红、黄、蓝、绿、紫的彩色岩点，墙顶挂着红绿相间的圣诞彩带，地上铺着蓝色软垫，大窗户外是白雪；馆里灯光明亮，画面颜色饱满。",
 wear("墨绿色","棕色",OPEN,P,S,"戴在头上"),"棕色",voice("二十多岁","声音有劲，节奏明快"),[
 row(1,M,"手持，轻轻晃",f"模特穿着{P}和{S}，{O}，{H}。{ARMS}；{FACE}。视觉中心是抬起的肩膀和袖子","活动不卡","Arms all the way up and the shoulders still move free"),
 row(2,M,"手持，往前走近",f"{H}，{O}。{L}；{FACE}。视觉中心是米色绒","米色加绒","open the left side and it's lined with dense cream fleece"),
 row(3,M,"手持，轻轻晃",f"{H}，{O}。{R}；{FACE}。视觉中心是米色绒","两边都是绒","the right side too, one smooth layer from collar to hem"),
 row(4,"全身","手持，往后退两步",f"{H}，{O}。模特站稳，双手垂在身体两边；{TALK}。视觉中心是外套的长度","到胯版型","the cut stops at the hip so it never gets in your way"),
 row(5,"近景，手腕","手持，往前走近",f"{H}，{O}。镜头左边那只手臂的罗纹袖口贴着手腕，斜条压纹清楚。视觉中心是罗纹袖口","罗纹袖口"),
 row(6,M,"手持，轻轻晃",f"{H}，{O}。{FACE}，说完笑着点一下头的那一刻，视频结束。视觉中心是模特胸口的外套","下单","Brown hides dirt and still looks sharp, see all four colors below."),
])

P,S="深灰色运动长裤","红色运动鞋"; Z="拉链拉在下巴"
C=build("方案418-冬季花房-黑色款连帽加绒外套-15秒","参考图：@=模特；@=黑色款；@=黑色款前襟米色绒",
 "冬天的上午，明亮的玻璃花房里，一排排红色一品红和白色、粉色的花，绿色的松枝花环挂在木架上，玻璃顶外是蓝天和屋顶的白雪；阳光透过玻璃照在模特正面，画面明亮，颜色饱满。",
 wear("芥末黄色","黑色",OPEN,P,S,"搭在背后"),"黑色",voice("三十五岁左右","声音沉稳有磁性").replace("全片只有模特一个人在说话；无背景音乐。","全片只有模特一个人在说话；无背景音乐。"),[
 row(1,M,"手持，轻轻晃",f"模特穿着{P}和{S}，{O}。{POUR}；{FACE}。视觉中心是滚落的水珠","防泼水","Water hits the shoulder and just rolls right off the shell"),
 row(2,M,"手持靠近",f"{O}。{R}；模特笑着，{FACE}。视觉中心是米色绒","米色加绒","open the front and there's thick cream fleece across the panel"),
 row(3,M,"手持，轻轻晃",f"{O}。{L}；{FACE}。视觉中心是米色绒","两边都是绒","the left side is just as warm and soft to the touch"),
 row(4,"全身","手持，往后退两步",f"{O}。模特站稳，双手垂在身体两边；{TALK}。视觉中心是外套的长度和袖口","罗纹收口","ribbed cuffs and hem hold the heat in on windy days"),
 row(5,"近景，腰部","手持，往前走近",f"{O}。{POCK}。视觉中心是腰部拉链口袋","拉链侧袋"),
 row(6,M,"手持，往后退一步",f"{O}。{FACE}，说完笑着点一下头的那一刻，视频结束。视觉中心是模特胸口的外套","下单","Black is the classic pick of the four colors, order yours today."),
], prop="一个透明水杯，第0秒就在模特镜头右边那只手里，倒完水放到旁边的木架上。")
os.makedirs("/tmp/out",exist_ok=True)
for n,x in zip(range(416,419),[A,B,C]): open(f"/tmp/out/{n}.txt","w",encoding="utf-8").write(x+"\n"); print(n,len(x))
open("/tmp/out/416-418.txt","w",encoding="utf-8").write("\n\n\n".join([A,B,C])+"\n")
