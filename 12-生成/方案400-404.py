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
def build(title, ref, scene, w, c, v, rows, op=""): return "\n".join([title, ref, "场景："+scene+VC+CAM, w, prod(c), "道具：无。", v, "分镜脚本：", HEAD]+rows+[con(c, op)])
M="中景，头顶到大腿"; O="拉链敞开"

P,S="浅蓝色直筒牛仔裤","白色运动鞋"
A=build("方案400-雪后游乐场旋转木马-黑色款连帽加绒外套-15秒","参考图：@=模特；@=黑色款；@=前襟米色绒细节",
 "雪后晴朗的冬天下午，天空湛蓝，游乐场里一座亮着暖黄色灯泡的旋转木马，木马漆成红色、金色和薄荷绿，旁边的树上挂着彩色串灯，地上铺着薄雪，模特说话时呼出白气；阳光照在模特正面，画面明亮，颜色饱满。",
 wear("白色","黑色","拉链拉在下巴",P,S,"搭在背后"),"黑色",voice("三十岁左右","声音干净利落"),[
 row(1,M,"手持，轻轻晃",f"模特穿着{P}和{S}，外套拉链拉在下巴。{UNZIP}；{FACE}。视觉中心是拉开的前襟","一拉到底","Unzip it top to bottom and the whole inside is fleece"),
 row(2,M,"手持靠近",f"{O}。{R}；模特笑着，{FACE}。视觉中心是米色绒","米色加绒","soft cream fleece running from the collar all the way down"),
 row(3,M,"手持，轻轻晃",f"{O}。{L}；模特挑一下眉，{FACE}。视觉中心是米色绒","两边都是绒","the other panel matches, thick and smooth on both sides"),
 row(4,M,"手持，往后退一步",f"{O}。{ARMS}；{FACE}。视觉中心是抬起的肩膀和袖子","活动不卡","arms up high and the shoulders still move totally free"),
 row(5,"全身","手持，往后退两步拉远",f"{O}。模特往前迈一步站稳；{TALK}。视觉中心是外套的下摆和袖口","罗纹锁温","ribbed cuffs and hem lock the warmth in"),
 row(6,"全身","手持，轻轻晃",f"{O}。{TALK}，说完笑着点一下头的那一刻，视频结束。视觉中心是模特胸口的外套","下单","The black one goes with everything, it's waiting in my shop."),
], op="拉开以后"+OPEN+"；")

P,S="黑色直筒工装裤","棕色工装靴"; H="帽子戴着"
B=build("方案401-家居卖场圣诞装饰区-灰色款连帽加绒外套-15秒","参考图：@=模特；@=灰色款；@=翻开那一面米色绒",
 "冬天的家居卖场里，圣诞装饰区的货架上堆满红色和金色的彩球，一排排亮着彩灯的圣诞树，地上摆着红色礼物盒，旁边挂着白色雪花灯；卖场灯光明亮，画面颜色饱满。",
 wear("墨绿色","灰色",OPEN,P,S,"一开始搭在背后"),"灰色",voice("三十多岁","声音放松带笑"),[
 row(1,"全身","手持，轻轻晃",f"模特穿着{P}和{S}，{O}，帽子搭在背后。{TWIST}；{TALK}。视觉中心是转动的上身","不紧绷","Twist both ways and this hooded jacket never feels stiff"),
 row(2,M,"手持，往前走近",f"{O}。{HOOD}；{FACE}。视觉中心是戴好的帽子","帽子","pull the hood up and it frames your face just right"),
 row(3,M,"手持靠近",f"{H}，{O}。{R}；模特笑着，{FACE}。视觉中心是米色绒","米色加绒","open the front and there's dense cream fleece inside"),
 row(4,M,"手持，轻轻晃",f"{H}，{O}。{L}；{FACE}。视觉中心是米色绒","两边都是绒","same plush fleece on the left side all the way down"),
 row(5,"全身","手持，往后退两步拉远",f"{H}，{O}。{SIDE}；{TALK}。视觉中心是外套侧面的版型","到胯版型","the cut stops at the hip so it layers easy over anything"),
 row(6,M,"手持靠近",f"{H}，{O}。{FACE}，说完笑着点一下头的那一刻，视频结束。视觉中心是模特胸口的外套","下单","Gray works with every outfit, tap below to get it."),
])

P,S="卡其色工装裤","黑色雪地靴"
C=build("方案402-雪山小木屋露台-蓝色款连帽加绒外套-15秒","参考图：@=模特；@=蓝色款；@=米色绒内里细节",
 "晴朗的冬天上午，天空湛蓝，雪山脚下一座小木屋的露台，红色木栏杆上积着雪，栏杆上挂着绿色松枝花环，背后是白色雪山和一片深绿色松林，模特说话时呼出白气；阳光照在模特正面，画面明亮，颜色饱满。",
 wear("酒红色","蓝色",OPEN,P,S,"搭在背后"),"蓝色",voice("四十岁左右","声音温厚稳重"),[
 row(1,M,"手持，轻轻晃",f"模特穿着{P}和{S}，{O}。{CORD}；{FACE}。视觉中心是银色绳头","银色金属绳头","Check out these silver tipped drawcords, solid metal and built to last"),
 row(2,"近景，腰部","手持，往前走近",f"{O}。{POCK}。视觉中心是腰部拉链口袋","拉链侧袋"),
 row(3,M,"手持，轻轻晃",f"{O}。{L}；模特笑着，{FACE}。视觉中心是米色绒","米色加绒","flip the left side and it's lined with soft cream fleece"),
 row(4,M,"手持，轻轻晃",f"{O}。{R}；模特挑一下眉，{FACE}。视觉中心是米色绒","两边都是绒","the right side too, warm from the collar to the hem"),
 row(5,M,"手持，轻轻晃",f"{UP('胸口')}；{FACE}。视觉中心是拉好的外套前片","拉上挡风","zip it up to the chest and the cold wind stays outside"),
 row(6,"全身","手持，往后退两步拉远","拉链拉在胸口。"+TALK+"，说完笑着点一下头的那一刻，视频结束。视觉中心是模特胸口的外套","下单","The blue one is in stock now, grab it while it's here."),
])

P,S="深蓝色直筒牛仔裤","白色高帮运动鞋"
D=build("方案403-雪后农场红色谷仓-棕色款连帽加绒外套-15秒","参考图：@=模特；@=棕色款；@=前襟翻开米色绒",
 "雪后晴朗的冬天上午，天空湛蓝，农场里一座红色谷仓，白色木栅栏上挂着绿色花环和红色蝴蝶结，地上是厚厚的白雪，远处几棵挂雪的松树，模特说话时呼出白气；阳光照在模特正面，画面明亮，颜色饱满。",
 wear("白色","棕色","拉链拉在下巴",P,S,"搭在背后"),"棕色",voice("三十五岁左右","声音低沉有磁性"),[
 row(1,M,"手持，轻轻晃",f"模特穿着{P}和{S}，外套拉链拉在下巴。{CUFF}；{FACE}。视觉中心是罗纹袖口","罗纹袖口","Stretch the ribbed cuff and it snaps right back to your wrist"),
 row(2,M,"手持，轻轻晃",f"{UNZIP}；{FACE}。视觉中心是拉开的前襟","一拉到底","unzip it all the way down and let it hang open"),
 row(3,"全身","手持，往后退两步拉远",f"{O}。{SIDE}；{TALK}。视觉中心是外套侧面和下摆","罗纹下摆","the ribbed hem sits at the hip and never rides up"),
 row(4,M,"手持，往前走近",f"{O}。{R}；模特笑着，{FACE}。视觉中心是米色绒","米色加绒","inside there's a thick layer of cream fleece across the front"),
 row(5,M,"手持，轻轻晃",f"{O}。{L}；模特挑一下眉，{FACE}。视觉中心是米色绒","两边都是绒","and the left side is just as soft"),
 row(6,M,"手持靠近",f"{O}。{FACE}，说完笑着点一下头的那一刻，视频结束。视觉中心是模特胸口的外套","下单","Brown looks great against fresh snow, pick yours up today."),
], op="拉开以后"+OPEN+"；")

P,S="黑色运动长裤","红色运动鞋"; Z="拉链拉在下巴"
E=build("方案404-城市屋顶露台-灰色款连帽加绒外套-15秒","参考图：@=模特；@=灰色款；@=两片前襟米色绒细节",
 "雪后晴朗的冬天下午，天空湛蓝，城市高楼的屋顶露台，头顶拉满红、黄、绿、蓝的彩色串灯，露台边摆着几盆挂了彩球的小松树，远处是盖着白雪的城市天际线，模特说话时呼出白气；阳光照在模特正面，画面明亮，颜色饱满。",
 wear("芥末黄色","灰色",OPEN,P,S,"搭在背后"),"灰色",voice("二十多岁","声音有活力，带点俏皮"),[
 row(1,"全身","手持，轻轻晃",f"模特穿着{P}和{S}，{O}。{JUMP}；{TALK}。视觉中心是外套的肩膀和下摆","轻便好活动","Jump around in it and the jacket still feels light"),
 row(2,M,"手持，往前走近",f"{O}。{L}；模特笑着，{FACE}。视觉中心是米色绒","米色加绒","the lining on this side is all soft cream fleece"),
 row(3,M,"手持，轻轻晃",f"{O}。{R}；模特挑一下眉，{FACE}。视觉中心是米色绒","两边都是绒","same on the right, one smooth layer from top to bottom"),
 row(4,M,"手持，往后退一步",f"{UP('下巴')}；{FACE}。视觉中心是拉到下巴的领口","拉上挡风","zip it to the chin and that collar blocks the cold"),
 row(5,"全身","手持，往后退两步拉远",f"{Z}。模特往前迈一步站稳；{TALK}。视觉中心是外套的长度","到胯不臃肿","it stops at the hip, so it never feels bulky"),
 row(6,"全身","手持，轻轻晃",f"{Z}。{TALK}，说完笑着点一下头的那一刻，视频结束。视觉中心是模特胸口的外套","下单","Order the gray one today from the link right here."),
])
os.makedirs("/tmp/out",exist_ok=True)
for n,x in zip(range(400,405),[A,B,C,D,E]): open(f"/tmp/out/{n}.txt","w",encoding="utf-8").write(x+"\n"); print(n,len(x))
open("/tmp/out/400-404.txt","w",encoding="utf-8").write("\n\n\n".join([A,B,C,D,E])+"\n")
print(report())
