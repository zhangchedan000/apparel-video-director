import sys, os; sys.path.insert(0, os.path.dirname(__file__))
from 拼提示词 import *
VC = fixed("视觉中心"); CAM = fixed("运镜"); QC = fixed("画质约束")
R = action("翻前襟看绒（四色）"); L = action("翻左边前襟看绒（四色）（未验证 12-10，镜像）")
UP = lambda to: action("拉上外套").replace("[胸口 / 下巴]", to)
HOOD = action("戴帽子"); CORD = action("拉帽绳").replace("[银色绳头 / 黑色调节扣]", "银色绳头")
PHONE = action("装手机（外套侧袋）"); POUR = action("倒水").replace("[镜头X边那条大腿 / 那边肩膀]", "镜头右边那个肩膀")
CUFF = "模特抬起镜头左边那只手臂，让罗纹袖口正对着镜头；镜头右边那只手的拇指食指捏住袖口边往外拉开一指宽，松手后袖口弹回贴住手腕"  # 新设计，未验证
PANTS = "深靛蓝色长牛仔裤"; SHOE = "深棕色工装靴"
def prod(c): return f"产品：{c}连帽外套：斜条压纹面料，防风防泼水；帽子连在衣服上，脸两边各一根黑色帽绳，绳头是银色金属；前面一条拉链，拉链只有一个拉链头；两侧腰部各一个拉链口袋；袖口和下摆是罗纹收口；长度到胯部；两片前襟翻开那一面是一整片平整的米色短绒，从领口到下摆连成一片，又密又软。"
def con(c): return "约束：" + QC + fixed("快节奏") + f"全片只有模特一个人，长相不变；全片只有模特一个人在说话，所有台词都是模特说的；外套全程是{c}款，和参考图一样不变形；两片前襟翻开那一面，从领口到下摆全部都是米色绒面。"
HEAD = "| 序号 | 时间 | 景别 | 机位/运镜 | 画面动作 | 展示的卖点 | 口播原文 |"
def wear(color, jacket):
    return f"模特：就是模特参考图里的这个男人，长相不变。模特上身穿一件{color}素面加厚长袖圆领卫衣，宽松，卫衣面料厚实，肚子前面的布面平平整整，袖子到手腕；卫衣外面套着{jacket}；模特下身穿{PANTS}，脚上穿{SHOE}。"
def row(n, t, shot, cam, act, sell, line=None):
    return f"| {n} | {t} | {shot} | {cam} | {act} | {sell} | " + ("{" + line + "}" if line else "无") + " |"
VOICE = "{}的美国男人，{}，音量适中，全片音量不变；主播身上戴着隐藏式麦克风，说话音量一直平稳，每个字一样响；不管模特离镜头远还是近、低头还是转身，声音都像贴在耳边说的，大小完全一样；美式英语口播，语速偏快，约1.3倍；全片只有模特一个人在说话；无背景音乐。"
def build(title, ref, scene, c, color, jacket, prop, voice, rows):
    return "\n".join([title, ref, "场景：" + scene + VC + CAM, wear(color, jacket), prod(c), "道具：" + prop, "声音：" + voice, "分镜脚本：", HEAD] + rows + [con(c)])

T=["0-2.5秒","2.5-5秒","5-7.5秒","7.5-10秒","10-12.5秒","12.5-15秒"]
END=lambda pre="": row(6,T[5],"全身","手持，轻轻晃",pre+"模特眼睛看着镜头，张嘴对着镜头说话，说完笑着点一下头的那一刻，视频结束。视觉中心是模特胸口的外套","下单",LINE[5])
STEP=lambda pre="": row(5,T[4],"全身","手持，往后退两步拉远",pre+"模特往前迈一步，穿着深棕色工装靴的脚稳稳踩住，眼睛看着镜头，张嘴对着镜头说话。视觉中心是模特整个人","版型",LINE[4])
LINE=["These ribbed cuffs keep the wind out of your sleeves,","flip the front, soft cream fleece all the way down,","same on this side, no cold spots anywhere,","zip it to the chest for a clean city look,","light enough to move in and warm on chilly days,","four colors in the shop below, grab yours before the first frost."]
A = build("方案385-秋天城市街头-蓝色款连帽加绒外套-15秒", "参考图：@=模特；@=蓝色款；@=米色绒内里细节",
 "晴朗的深秋下午，一条红砖墙的街边，墙边停着一辆橙色自行车，人行道上铺满金黄色的银杏叶，天空湛蓝；阳光照在模特正面，画面明亮，颜色饱满。",
 "蓝色", "芥末黄色", "蓝色款外套，拉链一开始敞开，帽子搭在背后", "无。", VOICE.format("三十岁左右", "声音轻松随意"), [
 row(1,T[0],"中景","手持，轻轻晃",f"模特穿着{PANTS}和{SHOE}，外套拉链敞开。{CUFF}；模特对着镜头说话。视觉中心是罗纹袖口","罗纹袖口锁风",LINE[0]),
 row(2,T[1],"中景","手持靠近",f"{R}；模特笑着对着镜头说话。视觉中心是米色绒","米色加绒",LINE[1]),
 row(3,T[2],"中景","手持，轻轻晃",f"{L}；模特挑一下眉，对着镜头说话。视觉中心是米色绒","两边都是绒",LINE[2]),
 row(4,T[3],"中景","手持，轻轻晃",f"{UP('胸口')}；模特点一下头，对着镜头说话。视觉中心是拉好的外套前片","拉上利落",LINE[3]),
 STEP("拉链在胸口。"), END("拉链在胸口。"),
])
LINE=["The wind off this lake is no joke, so the hood goes up,","pull both cords and it hugs your face nice and snug,","open the front and there's thick cream fleece underneath,","same on the other side, it really holds the heat in,","it's wind-resistant and water-resistant for days like this,","the link is right under this video if you want one."]
B = build("方案386-湖边码头-棕色款连帽加绒外套-15秒", "参考图：@=模特；@=棕色款；@=米色绒内里细节",
 "晴朗的深秋上午，一座木头码头伸进湛蓝的湖面，码头边拴着一艘红色小划艇，对岸是一片金黄色的树林；阳光照在模特正面，画面明亮，颜色饱满。",
 "棕色", "墨绿色", "棕色款外套，拉链一开始敞开，帽子一开始搭在背后", "无。", VOICE.format("四十岁左右", "声音低沉稳重"), [
 row(1,T[0],"中景","手持，轻轻晃",f"模特穿着{PANTS}和{SHOE}，外套拉链敞开，帽子搭在背后。{HOOD}；模特对着镜头说话。视觉中心是戴好的帽子","防风帽子",LINE[0]),
 row(2,T[1],"中景","手持靠近",f"帽子戴着。{CORD}；模特眯一下眼，对着镜头说话。视觉中心是收紧的帽子边","帽子收紧",LINE[1]),
 row(3,T[2],"中景","手持，轻轻晃",f"帽子戴着。{R}；模特对着镜头说话。视觉中心是米色绒","米色加绒",LINE[2]),
 row(4,T[3],"中景","手持，轻轻晃",f"帽子戴着。{L}；模特笑着对着镜头说话。视觉中心是米色绒","两边都是绒",LINE[3]),
 STEP("帽子戴着。"), END("帽子戴着。"),
])
LINE=["Rain or shine, watch the water bead up and roll right off,","it stops at the hip so you can move freely all day,","open it up and it's cozy cream fleece inside,","both panels feel warm and soft over your sweater,","black goes with literally everything in your closet,","so add it to your cart before the weekend rush."]
C = build("方案387-南瓜集市-黑色款连帽加绒外套-15秒", "参考图：@=模特；@=黑色款；@=米色绒内里细节",
 "晴朗的秋天下午，一排红白和黄白条纹的帐篷摊位，摊上堆着橙色南瓜和红苹果，头顶挂着彩色三角旗；阳光照在模特正面，画面明亮，颜色饱满。",
 "黑色", "酒红色", "黑色款外套，拉链一开始敞开，帽子搭在背后", "一个透明水杯：第0秒拿在模特镜头左边那只手里，倒完水后放在旁边摊位的木桌上。", VOICE.format("三十多岁", "声音爽朗有精神"), [
 row(1,T[0],"中景","手持，轻轻晃",f"模特穿着{PANTS}和{SHOE}，外套拉链敞开。{POUR}；模特对着镜头说话。视觉中心是肩膀上滚落的水珠","防泼水",LINE[0]),
 row(2,T[1],"全身","手持，往后退一步",f"{action('侧身看版型')}；模特眼睛看着镜头，张嘴对着镜头说话。视觉中心是外套侧面的版型","长度到胯",LINE[1]),
 row(3,T[2],"中景","手持靠近",f"{R}；模特笑着对着镜头说话。视觉中心是米色绒","米色加绒",LINE[2]),
 row(4,T[3],"中景","手持，轻轻晃",f"{L}；模特挑一下眉，对着镜头说话。视觉中心是米色绒","两边都是绒",LINE[3]),
 STEP(), END(),
])
os.makedirs("/tmp/out", exist_ok=True)
open("/tmp/out/385-387.txt","w",encoding="utf-8").write(A+"\n\n\n"+B+"\n\n\n"+C+"\n"); print(len(A),len(B),len(C))
