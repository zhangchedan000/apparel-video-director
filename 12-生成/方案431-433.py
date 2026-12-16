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
def con(c, op="", top=""): return "约束："+FAST+op+f"全片只有模特一个人，长相不变；全片只有模特一个人在说话，所有台词都是模特说的；外套全程是{c}款，和参考图一样不变形；两片前襟翻开那一面，从领口到下摆全部都是米色绒面，米色绒只长在外套上；卫衣全程是{top}素面圆领卫衣，领口一圈圆领，胸口平平整整一整片{top}。"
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

WALK="模特朝镜头走两步站稳，双手自然垂在身体两边"
LUNGEJ="模特把镜头左边那条腿往前迈出一大步，弯膝成弓步，后腿伸直，停一下再收回站直，外套下摆跟着轻轻动"; unverified("弓步（外套）")
HIGHJ="模特原地高抬腿四下，两条膝盖轮流抬到腰的高度，外套下摆跟着轻轻晃，再站稳"; unverified("高抬腿（外套）")

P,S="卡其色工装裤","棕色工装靴"; Z="拉链拉在下巴"
A=build("方案431-明亮书店-黑色款连帽加绒外套-15秒","参考图：@=模特；@=黑色款；@=黑色款前襟米色绒面",
 "冬天的白天，一家书店，原木书架上摆满书，窗边一棵小圣诞树，大窗户外是白雪；阳光从窗户照进来，店里灯光也很亮，画面明亮。",
 wear("芥末黄色","黑色",Z,P,S,"搭在背后"),"黑色",voice("三十多岁","声音温和带笑"),[
 row(1,"全身","手持，往后退两步",f"模特穿着{P}和{S}，外套{Z}。{WALK}；{TALK}。视觉中心是外套的帽子和袖口","版型","Clean black shell, ribbed cuffs, and a hood that sits just right on you"),
 row(2,M,"手持，往前走近",f"{UNZIP}；{FACE}。视觉中心是拉开的前襟","一拉到底","unzip it all the way from the chin and look what's inside"),
 row(3,M,"手持，轻轻晃",f"{O}。{R}；{FACE}。视觉中心是米色绒","米色加绒","the right panel is one smooth, thick layer of cream fleece"),
 row(4,M,"手持，轻轻晃",f"{O}。{L}；{FACE}。视觉中心是米色绒","两边都是绒","and the left side matches, soft from collar to hem"),
 row(5,"近景，腰部","手持，轻轻晃",f"{O}。{POCK}。视觉中心是腰部拉链口袋","拉链侧袋"),
 row(6,"全身","手持，往后退两步",f"{O}。{TALK}，说完笑着点一下头的那一刻，视频结束。视觉中心是模特胸口的外套","下单","Black goes with everything you own, so pick yours up today."),
], op="拉开以后"+OPEN+"；")

P,S="黑色直筒牛仔裤","白色高帮运动鞋"; Z="拉链拉在胸口"
B=build("方案432-街角咖啡店门口-灰色款连帽加绒外套-15秒","参考图：@=模特；@=灰色款；@=灰色款两片前襟米色绒",
 "雪后晴朗的上午，街角一家咖啡店门口，红色遮阳棚，门边一张白色小圆桌，人行道两边堆着扫开的白雪，模特说话时呼出白气；阳光很足，照在模特正面，画面明亮。",
 wear("藏蓝色","灰色",OPEN,P,S,"搭在背后"),"灰色",voice("三十岁左右","声音轻松爽快"),[
 row(1,"全身","手持，轻轻晃",f"模特穿着{P}和{S}，{O}。{LUNGEJ}；{TALK}。视觉中心是外套的下摆","活动自如","Lunge forward and this jacket moves with you, not against you"),
 row(2,M,"手持，往前走近",f"{O}。{L}；{FACE}。视觉中心是米色绒","米色加绒","open the left side and it's soft cream fleece all the way down"),
 row(3,M,"手持，轻轻晃",f"{O}。{R}；模特笑着，{FACE}。视觉中心是米色绒","两边都是绒","same thick fleece on the right, it holds heat so well"),
 row(4,"近景，下摆","手持，轻轻晃",f"{O}。外套的罗纹下摆贴着腰，斜条压纹清楚。视觉中心是罗纹下摆","罗纹下摆"),
 row(5,M,"手持，往后退一步",f"{UP('胸口')}；{FACE}。视觉中心是拉好的外套前片","拉上利落","zip it up to the chest for a cleaner look on cold days"),
 row(6,"全身","手持，往后退两步",f"{Z}。{TALK}，说完笑着点一下头的那一刻，视频结束。视觉中心是模特胸口的外套","下单","Gray pairs with anything in your closet, order yours now."),
], op="拉上以前"+OPEN+"；")

P,S="黑色直筒工装裤","黄色徒步靴"; H="帽子戴着"
C=build("方案433-室内农夫市场-蓝色款连帽加绒外套-15秒","参考图：@=模特；@=蓝色款；@=蓝色款前襟米色绒面",
 "冬天的白天，室内农夫市场，木头摊位上摆着红苹果、橙子和绿色蔬菜，头顶是一排大天窗，阳光照下来，市场里很亮，画面明亮。",
 wear("白色","蓝色",OPEN,P,S,"戴在头上"),"蓝色",voice("二十多岁","声音明快有活力"),[
 row(1,"全身","手持，轻轻晃",f"模特穿着{P}和{S}，{O}，{H}。{HIGHJ}；{TALK}。视觉中心是外套的肩膀和下摆","轻便","High knees and this jacket stays light, no stiff shoulders"),
 row(2,M,"手持，往前走近",f"{H}，{O}。{R}；{FACE}。视觉中心是米色绒","米色加绒","flip the right side and there's a full panel of cream fleece"),
 row(3,M,"手持，轻轻晃",f"{H}，{O}。{L}；{FACE}。视觉中心是米色绒","两边都是绒","the left side is lined the same, warm and smooth"),
 row(4,"全身","手持，往后退两步",f"{H}，{O}。模特站稳，双手垂在身体两边；{TALK}。视觉中心是外套的长度","到胯版型","the hood stays up and the hem stops right at the hip"),
 row(5,"近景，帽子","手持，往前走近",f"{H}，{O}。帽子边贴着脸，两根黑色帽绳上的银色绳头清楚。视觉中心是银色绳头","银色绳头"),
 row(6,M,"手持，往后退一步",f"{H}，{O}。{CORD}；{FACE}，说完笑着点一下头的那一刻，视频结束。视觉中心是银色绳头","下单","Pull the silver cords and lock in the warmth, grab the blue one today."),
])
os.makedirs("/tmp/out",exist_ok=True)
for n,x in zip(range(431,434),[A,B,C]): open(f"/tmp/out/{n}.txt","w",encoding="utf-8").write(x+"\n"); print(n,len(x))
open("/tmp/out/431-433.txt","w",encoding="utf-8").write("\n\n\n".join([A,B,C])+"\n")
