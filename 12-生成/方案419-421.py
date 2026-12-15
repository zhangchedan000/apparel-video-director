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

JOGJ="模特原地小跑四步，两条腿轮流抬起，外套下摆跟着轻轻晃，再站稳"; unverified("原地小跑（外套）")
SPIN="模特双手垂在身体两边，原地慢慢转一整圈，给镜头看外套的侧面和背面，再转回正面"; unverified("原地转一圈")

P,S="深蓝色直筒牛仔裤","白色高帮运动鞋"; Z="拉链拉在胸口"
A=build("方案419-雪后铁路小站-灰色款连帽加绒外套-15秒","参考图：@=模特；@=灰色款；@=灰色款前襟米色绒",
 "雪后晴朗的冬天上午，天空湛蓝，一座小镇铁路小站，红色木头站房，绿色窗框，站台的柱子上缠着红色和金色彩灯，站房门口挂着花环，铁轨两边是白雪和挂雪的松树，模特说话时呼出白气；阳光照在模特正面，画面明亮，颜色饱满。",
 wear("酒红色","灰色",OPEN,P,S,"搭在背后"),"灰色",voice("四十岁左右","声音稳重温和"),[
 row(1,"全身","手持，轻轻晃",f"模特穿着{P}和{S}，{O}。{SIDE}；{TALK}。视觉中心是外套侧面的版型","利落版型","From the side you can see the clean straight cut of this jacket"),
 row(2,M,"手持，往前走近",f"{O}。{R}；模特笑着，{FACE}。视觉中心是米色绒","米色加绒","open it up and the whole right panel is soft cream fleece"),
 row(3,M,"手持，轻轻晃",f"{O}。{L}；{FACE}。视觉中心是米色绒","两边都是绒","same soft fleece on the left, no cold spots anywhere"),
 row(4,"近景，下摆","手持，轻轻晃",f"{O}。外套的罗纹下摆贴着腰，斜条压纹清楚。视觉中心是罗纹下摆","罗纹下摆"),
 row(5,M,"手持，往后退一步",f"{UP('胸口')}；{FACE}。视觉中心是拉好的外套前片","拉上挡风","zip it to the chest and the ribbed hem keeps heat in"),
 row(6,"全身","手持，往后退两步",f"{Z}。{TALK}，说完笑着点一下头的那一刻，视频结束。视觉中心是模特胸口的外套","下单","Gray works with jeans or joggers, grab one before they're gone."),
], op="拉上以前"+OPEN+"；")

P,S="黑色运动长裤","白色运动鞋"; H="帽子戴着"
B=build("方案420-室内保龄球馆-蓝色款连帽加绒外套-15秒","参考图：@=模特；@=蓝色款；@=蓝色款米色绒内里",
 "冬天的室内保龄球馆，一条条亮着彩色灯带的木头球道，架子上摆着红、橙、紫、绿的保龄球，墙上挂着圣诞彩灯和雪花装饰；馆里灯光明亮，画面颜色饱满。",
 wear("白色","蓝色",OPEN,P,S,"一开始搭在背后"),"蓝色",voice("二十多岁","声音轻快带笑"),[
 row(1,"全身","手持，轻轻晃",f"模特穿着{P}和{S}，{O}，帽子搭在背后。{JOGJ}；{TALK}。视觉中心是外套的肩膀和下摆","轻便","Quick jog in place and it stays light on your shoulders"),
 row(2,M,"手持，往前走近",f"{O}。{L}；{FACE}。视觉中心是米色绒","米色加绒","flip the left side and it's thick cream fleece inside"),
 row(3,M,"手持，轻轻晃",f"{O}。{R}；模特笑着，{FACE}。视觉中心是米色绒","两边都是绒","the right side has the same soft lining all the way down"),
 row(4,"全身","手持，往后退两步",f"{O}，帽子搭在背后。模特站稳，双手垂在身体两边；{TALK}。视觉中心是外套的长度","到胯版型","the length sits right at the hip, easy to move in"),
 row(5,M,"手持，往前走近",f"{O}。{HOOD}；{FACE}。视觉中心是戴好的帽子","帽子","and the hood pulls up fast with silver drawcords"),
 row(6,M,"手持，轻轻晃",f"{H}，{O}。{FACE}，说完笑着点一下头的那一刻，视频结束。视觉中心是模特胸口的外套","下单","Blue stands out on gray winter days, it's one tap away."),
])

P,S="黑色直筒工装裤","黑色雪地靴"; H="帽子戴着"
C=build("方案421-冰雕公园-棕色款连帽加绒外套-15秒","参考图：@=模特；@=棕色款；@=棕色款两片前襟米色绒",
 "雪后晴朗的冬天中午，天空湛蓝，冰雕公园里一座座晶莹的冰雕，冰雕底座里亮着红、蓝、绿的彩色灯，路边插着彩色小旗，地上是厚厚的白雪，模特说话时呼出白气；阳光照在模特正面，画面明亮，颜色饱满。",
 wear("天蓝色","棕色",OPEN,P,S,"戴在头上"),"棕色",voice("三十多岁","声音低沉干脆"),[
 row(1,"全身","手持，轻轻晃",f"模特穿着{P}和{S}，{O}，{H}。{SPIN}；{TALK}。视觉中心是外套的背面和侧面","斜条压纹","Spin around and you can see the clean diagonal texture all over"),
 row(2,M,"手持，往前走近",f"{H}，{O}。{R}；{FACE}。视觉中心是米色绒","米色加绒","open the right side for a full panel of cream fleece"),
 row(3,M,"手持，轻轻晃",f"{H}，{O}。{L}；{FACE}。视觉中心是米色绒","两边都是绒","and the left side is lined just the same, warm and soft"),
 row(4,"近景，手腕","手持，轻轻晃",f"{H}，{O}。镜头左边那只手臂的罗纹袖口贴着手腕，斜条压纹清楚。视觉中心是罗纹袖口","罗纹袖口"),
 row(5,M,"手持，往后退一步",f"{H}，{O}。{CORD}；{FACE}。视觉中心是银色绳头","银色绳头","pull the silver drawcords and the hood seals around your face"),
 row(6,"全身","手持，往后退两步",f"{H}，{O}。{TALK}，说完笑着点一下头的那一刻，视频结束。视觉中心是模特胸口的外套","下单","Brown with black is such an easy winter fit, grab yours today."),
])
os.makedirs("/tmp/out",exist_ok=True)
for n,x in zip(range(419,422),[A,B,C]): open(f"/tmp/out/{n}.txt","w",encoding="utf-8").write(x+"\n"); print(n,len(x))
open("/tmp/out/419-421.txt","w",encoding="utf-8").write("\n\n\n".join([A,B,C])+"\n")
