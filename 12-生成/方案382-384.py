import sys, os, re; sys.path.insert(0, os.path.dirname(__file__))
from 拼提示词 import *
# 12-11 用户结构（12-10 20:57）+ 12-10 晚到 12-11 的全部反馈
VC = fixed("视觉中心"); CAM = fixed("运镜"); QC = fixed("画质约束")
R = action("CLAW 翻前襟"); L = action("CLAW 翻左边前襟（未验证 12-10，照 CLAW 翻前襟镜像）")
OPEN = action("拉开外套"); UP = lambda to: action("拉上外套").replace("[胸口 / 下巴]", to)
HOOD = action("戴帽子"); CORD = action("拉帽绳").replace("[银色绳头 / 黑色调节扣]", "黑色调节扣")
SIDE = action("侧身看版型")
PANTS = "深靛蓝色长牛仔裤"; SHOE = "深棕色工装靴"
PROD = "产品：黑色连帽外套：哑光面料，胸口镜头右边一个白色小Logo，前面一条挡风门襟盖住拉链，拉链只有一个拉链头，高立领，两侧腰部各一条竖着的细拉链口袋，长度到胯部；两片前襟翻开那一面是一整片黑色和深棕色竖条纹交替的长毛，又密又厚，有柔和的光泽；镜头右边那片前襟翻开那一面有一条竖着的红色拉链暗袋。"
CON = "约束：" + QC + "全片只有模特一个人，长相不变；全片只有模特一个人在说话，所有台词都是模特说的；外套全程是黑色款，和参考图一样不变形；红色暗袋在镜头右边那片前襟翻开那一面，拉链一直拉着；全片出现的字只有外套胸口的Logo。"
REF = "参考图：@=模特；@=黑色款；@=内里细节"
HEAD = "| 序号 | 时间 | 景别 | 机位/运镜 | 画面动作 | 展示的卖点 | 口播原文 |"
def wear(color, jacket):
    return f"模特：就是模特参考图里的这个男人，长相不变。模特上身穿一件{color}素面加厚长袖圆领卫衣，宽松，卫衣面料厚实，肚子前面的布面平平整整，袖子到手腕；卫衣外面套着{jacket}；模特下身穿{PANTS}，脚上穿{SHOE}。"
def row(n, t, shot, cam, act, sell, line=None):
    return f"| {n} | {t} | {shot} | {cam} | {act} | {sell} | " + ("{" + line + "}" if line else "无") + " |"
def build(title, scene, color, jacket, voice, rows):
    return "\n".join([title, REF, "场景：" + scene + VC + CAM, wear(color, jacket), PROD, "道具：无。", "声音：" + voice, "分镜脚本：", HEAD] + rows + [CON])
VOICE = "{}的美国男人，{}，音量适中，全片音量不变；主播身上戴着隐藏式麦克风，说话音量一直平稳，每个字一样响；不管模特离镜头远还是近、低头还是转身，声音都像贴在耳边说的，大小完全一样；美式英语口播，语速偏快，约1.3倍；全片只有模特一个人在说话；无背景音乐。"

A = build("方案382-橙色木屋雪地-黑色款毛里外套-15秒",
 "严冬晴天的上午，天空湛蓝，一面亮橙色的木屋墙前面是一片白雪地，门口放着一架红色雪橇，远处是一排深绿色松树；阳光照在模特正面，画面明亮，颜色饱满。",
 "酒红色", "黑色款外套，拉链一开始拉在下巴，帽子搭在背后", VOICE.format("三十多岁", "声音温和有磁性"), [
 row(1,"0-3秒","中景","手持，轻轻晃",f"模特穿着{PANTS}和{SHOE}，外套拉链拉在下巴。{OPEN}；模特眼睛看着镜头，对着镜头说话。视觉中心是拉开的前襟","一拉到底","Zip this black jacket all the way down and look what's hiding inside."),
 row(2,"3-5.5秒","中景","手持走近",f"{R}；模特笑着对着镜头说话。视觉中心是长毛","长毛暗袋","Thick striped fur, plus a hidden red zip pocket."),
 row(3,"5.5-8秒","中景","手持，轻轻晃",f"{L}；模特挑一下眉，对着镜头说话。视觉中心是长毛","两边都是长毛","Same long fur on this side, black and brown."),
 row(4,"8-11.5秒","全身","手持，往后退两步拉远",f"{SIDE}；模特眼睛看着镜头，张嘴对着镜头说话。视觉中心是外套侧面的版型","长度到胯","It stops right at the hip, so it never feels bulky."),
 row(5,"11.5-15秒","全身","手持，轻轻晃","模特往前迈一步，眼睛看着镜头，张嘴对着镜头说话，说完笑着点一下头的那一刻，视频结束。视觉中心是模特胸口的外套","下单","Built for real cold days, so tap the orange cart and grab yours today."),
])
B = build("方案383-黄色小货车雪地-黑色款毛里外套-15秒",
 "严冬晴天的上午，天空湛蓝，一辆亮黄色小货车停在白雪地上，远处是一排深绿色松树；阳光照在模特正面，画面明亮，颜色饱满。",
 "墨绿色", "黑色款外套，拉链一开始敞开，帽子一开始搭在背后", VOICE.format("三十多岁", "声音爽朗清楚"), [
 row(1,"0-3秒","中景","手持，轻轻晃",f"模特穿着{PANTS}和{SHOE}，外套拉链敞开，帽子搭在背后。{HOOD}；模特眼睛看着镜头，对着镜头说话。视觉中心是戴好的帽子","防风帽子","Pull the hood up and it blocks that cold wind right away."),
 row(2,"3-5.5秒","中景","手持靠近",f"帽子戴着。{R}；模特笑着对着镜头说话。视觉中心是长毛","长毛","Open the front and it's thick striped fur, with a red zip pocket."),
 row(3,"5.5-8秒","中景","手持，轻轻晃",f"帽子戴着。{L}；模特挑一下眉，对着镜头说话。视觉中心是长毛","两边都是长毛","The other side is just as soft and warm."),
 row(4,"8-11.5秒","中景","手持，轻轻晃",f"帽子戴着。{UP('下巴')}；高立领立起来贴住下巴，模特下巴往领子里一缩，对着镜头说话。视觉中心是立起来的高领","高立领挡风","Zip it to the chin and the high collar seals out the cold."),
 row(5,"11.5-15秒","全身","手持，往后退两步拉远","帽子戴着，拉链在下巴。模特往前迈一步，眼睛看着镜头，张嘴对着镜头说话，说完笑着点一下头的那一刻，视频结束。视觉中心是模特胸口的外套","下单","Tap the orange cart and get yours before this snow sticks around."),
])
C = build("方案384-冰湖红色小木屋-黑色款毛里外套-15秒",
 "严冬晴天的上午，天空湛蓝，结冰的湖面泛着浅蓝色，湖边一栋正红色小木屋，地上是白雪；阳光照在模特正面，画面明亮，颜色饱满。",
 "芥末黄色", "黑色款外套，拉链一开始拉在下巴，帽子一开始戴在头上", VOICE.format("四十岁左右", "声音沉稳温和"), [
 row(1,"0-3秒","中景","手持，轻轻晃",f"模特穿着{PANTS}和{SHOE}，帽子戴着，拉链拉在下巴。{CORD}；模特眼睛看着镜头，对着镜头说话。视觉中心是收紧的帽子边","帽子收紧","Cinch the hood tight and your ears stay warm out here."),
 row(2,"3-6秒","中景","手持，轻轻晃",f"帽子戴着。{OPEN}；模特对着镜头说话。视觉中心是拉开的前襟","一拉到底","Now zip it open all the way down and check the lining."),
 row(3,"6-8.5秒","中景","手持靠近",f"帽子戴着。{R}；模特笑着对着镜头说话。视觉中心是长毛","长毛","Long striped fur and a hidden red zip pocket."),
 row(4,"8.5-11秒","中景","手持，轻轻晃",f"帽子戴着。{L}；模特挑一下眉，对着镜头说话。视觉中心是长毛","两边都是长毛","Same thick fur on this side, soft and warm."),
 row(5,"11-15秒","全身","手持，往后退两步拉远","帽子戴着。模特往前迈一步，眼睛看着镜头，张嘴对着镜头说话，说完笑着点一下头的那一刻，视频结束。视觉中心是模特胸口的外套","不臃肿、下单","It sits right at the hip, not bulky at all, so tap the orange cart and grab yours."),
])
os.makedirs("/tmp/out", exist_ok=True)
open("/tmp/out/382-384.txt","w",encoding="utf-8").write(A+"\n\n\n"+B+"\n\n\n"+C+"\n")
print(len(A),len(B),len(C))
