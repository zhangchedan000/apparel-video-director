import sys, os; sys.path.insert(0, os.path.dirname(__file__))
from 拼提示词 import *
TOP="画质：用相机拍摄的真实视频，4K高清画质，细节丰富；模特无美颜、无滤镜，脸部皮肤和衣服面料的纹理真实清晰。"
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
def con(c, op="", top=""): return "约束："+FAST+op+f"全片只有模特一个人，长相不变；全片只有模特一个人在说话，所有台词都是模特说的；外套全程是{c}款，和参考图一样不变形；两片前襟翻开那一面，从领口到下摆全部都是米色绒面。"
def wear(top, c, zip_, pants, shoe, hood): return f"模特：就是模特参考图里的这个男人，长相不变。模特上身穿一件{top}素面加厚长袖圆领卫衣，宽松，卫衣面料厚实，肚子前面的布面平平整整，袖子到手腕；卫衣外面套着{c}款外套，{zip_}，帽子{hood}；模特下身穿{pants}，脚上穿{shoe}。"
def voice(age, tone): return f"声音：{age}的美国男人，{tone}，音量适中，全片音量不变；{MIC}；美式英语口播，语速偏快；全片只有模特一个人在说话；无背景音乐。"
def row(n, shot, cam, act, sell, line=None): return f"| {n} | {T[n-1]} | {shot} | {cam} | {act} | {sell} | "+("{"+line+"}" if line else "无")+" |"
def build(title, ref, scene, w, c, v, rows, op="", prop="无。"):
    import re as _re
    top=_re.search(r"穿一件(.+?)素面", w).group(1)
    return "\n".join([title, TOP, ref, "场景："+scene+VC+CAM, w, prod(c), "道具："+prop, v, "分镜脚本：", HEAD]+rows+[con(c, op, top)])
M="中景，头顶到大腿"; O="拉链敞开"

POUR=action("倒水").replace("[镜头X边那条大腿 / 那边肩膀]","镜头左边那边肩膀")

JOGJ="模特原地小跑四步，两条腿轮流抬起，外套下摆跟着轻轻晃，再站稳"; unverified("原地小跑（外套）")
SPIN="模特双手垂在身体两边，原地慢慢转一整圈，给镜头看外套的侧面和背面，再转回正面"; unverified("原地转一圈")

HUG="模特两只手臂在胸前交叉，两只手分别抱住对侧的肩膀，停一下再放下"; unverified("抱臂")
WHEEL="模特两只手臂往前伸直，两只手握拳放在胸前一臂远的地方，停一下再放下，外套下摆只往上提一点，卫衣一直盖住腰"; unverified("双臂前伸")
CIRCLE="模特两只手臂伸直，从前往后画一个大圈，再放回身体两边，外套下摆只往上提一点，卫衣一直盖住腰"; unverified("甩臂转肩")
def REF(c): return f"参考图：@=模特；@={c}款，是这件连帽加绒外套穿在外面的样子，{c}斜条压纹面料，带帽子；@={c}款前襟米色绒，是同一件外套把前襟翻开后看到的那一面，整片米色短绒"

P,S="深蓝色直筒牛仔裤","黑色雪地靴"; Z="拉链拉在下巴"
A=build("方案443-社区超市停车场-棕色款连帽加绒外套-15秒",REF("棕色"),
 "冬天的白天，社区小超市门口的停车场，地上有车轮印和化开的雪水，路边堆着铲开的旧雪，远处停着两辆车，超市门口立着一块促销牌；光线明亮，太阳从镜头左边斜着照过来。",
 wear("白色","棕色",Z,P,S,"搭在背后"),"棕色",voice("三十岁左右","声音自然随和"),[
 row(1,M,"手持，轻轻晃",f"模特穿着{P}和{S}，外套{Z}。{HUG}；{FACE}。视觉中心是肩膀和后背","肩背不紧","Hug your shoulders and nothing pulls tight across the back"),
 row(2,M,"手持，轻轻晃",f"{UNZIP}；{FACE}。视觉中心是拉开的前襟","一拉到底","now unzip it all the way and look at the inside"),
 row(3,M,"手持，往前走近",f"{O}。{R}；{FACE}。视觉中心是米色绒","米色加绒","the right panel is one thick layer of soft cream fleece"),
 row(4,M,"手持，轻轻晃",f"{O}。{L}；{FACE}。视觉中心是米色绒","两边都是绒","and the left side matches it from the collar to the hem"),
 row(5,"近景，腰部","手持，轻轻晃",f"{O}。{POCK}。视觉中心是腰部拉链口袋","拉链侧袋"),
 row(6,"全身","手持，往后退两步",f"{O}。{TALK}，说完笑着点一下头的那一刻，视频结束。视觉中心是模特胸口的外套","下单","Brown looks good with jeans all winter, so pick one up today."),
], op="拉开以后"+OPEN+"；")

P,S="卡其色工装裤","棕色工装靴"; H="帽子戴着"
B=build("方案444-自助洗衣店-黑色款连帽加绒外套-15秒",REF("黑色"),
 "冬天的白天，一家自助洗衣店，一排白色洗衣机，墙上贴着几张价目表，旁边一张塑料椅子上放着洗衣篮，玻璃门外是下过雪的街道，路边有脚印；店里灯光明亮，窗外的光从镜头右边照进来。",
 wear("酒红色","黑色",OPEN,P,S,"一开始搭在背后"),"黑色",voice("三十五岁左右","声音沉稳带笑"),[
 row(1,M,"手持，轻轻晃",f"模特穿着{P}和{S}，{O}，帽子搭在背后。{WHEEL}；{FACE}。视觉中心是伸出去的手臂和肩膀","后背不绷","Reach straight out and the back stays loose, no pulling at all"),
 row(2,M,"手持，往前走近",f"{O}。{L}；{FACE}。视觉中心是米色绒","米色加绒","flip the left side and it's lined with dense cream fleece"),
 row(3,M,"手持，轻轻晃",f"{O}。{R}；模特笑着，{FACE}。视觉中心是米色绒","两边都是绒","same soft fleece on the right, all the way down"),
 row(4,"近景，领口","手持，往前走近",f"{O}，帽子搭在背后。两根黑色帽绳上的银色金属绳头清楚。视觉中心是银色绳头","银色绳头"),
 row(5,M,"手持，往后退一步",f"{O}。{HOOD}；{FACE}。视觉中心是戴好的帽子","帽子","pull the hood up and it fits close around your head"),
 row(6,"全身","手持，往后退两步",f"{H}，{O}。{TALK}，说完笑着点一下头的那一刻，视频结束。视觉中心是模特胸口的外套","下单","Black is the easy everyday pick, tap the cart while it's in stock."),
])

P,S="黑色运动长裤","白色运动鞋"; H="帽子戴着"; Z="拉链拉在胸口"
C=build("方案445-雪后公交车站-灰色款连帽加绒外套-15秒",REF("灰色"),
 "冬天雪后的白天，路边的公交车站，站牌旁边堆着铲开的雪，地上有一串串脚印和化开的雪水，远处有车慢慢开过，街对面是几家小店；光线明亮，太阳从镜头左边斜着照过来，模特说话时呼出一点白气。",
 wear("藏蓝色","灰色",OPEN,P,S,"戴在头上"),"灰色",voice("二十多岁","声音轻快"),[
 row(1,"全身","手持，轻轻晃",f"模特穿着{P}和{S}，{O}，{H}。{CIRCLE}；{TALK}。视觉中心是转动的肩膀","肩膀灵活","Swing your arms around and the shoulders move totally free"),
 row(2,M,"手持，往前走近",f"{H}，{O}。{R}；{FACE}。视觉中心是米色绒","米色加绒","open the right side and there's thick cream fleece inside"),
 row(3,M,"手持，轻轻晃",f"{H}，{O}。{L}；{FACE}。视觉中心是米色绒","两边都是绒","the left side is lined the same, soft and warm"),
 row(4,"近景，袖口","手持，轻轻晃",f"{H}，{O}。镜头左边那只手臂的罗纹袖口贴着手腕，斜条压纹清楚。视觉中心是罗纹袖口","罗纹袖口"),
 row(5,M,"手持，往后退一步",f"{H}。{UP('胸口')}；{FACE}。视觉中心是拉好的外套前片","拉上挡风","zip it to the chest and the wind at the bus stop stays out"),
 row(6,"全身","手持，往后退两步",f"{H}，{Z}。{TALK}，说完笑着点一下头的那一刻，视频结束。视觉中心是模特胸口的外套","下单","Gray goes with every pair of pants you own, order yours now."),
], op="拉上以前"+OPEN+"；")
os.makedirs("/tmp/out",exist_ok=True)
for n,x in zip(range(443,446),[A,B,C]): open(f"/tmp/out/{n}.txt","w",encoding="utf-8").write(x+"\n"); print(n,len(x))
open("/tmp/out/443-445.txt","w",encoding="utf-8").write("\n\n\n".join([A,B,C])+"\n")
