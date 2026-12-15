import sys, os; sys.path.insert(0, os.path.dirname(__file__))
from 拼提示词 import *
VC=fixed("视觉中心"); CAM=fixed("运镜"); QC=fixed("画质约束"); FAST=fixed("快节奏"); MIC=fixed("隐藏麦"); OPENST=fixed("敞开拉链状态")
FLIP=action("翻裤脚"); PINCH=action("捏面料（裤子）")
POUR=lambda side: action("倒水").replace("[镜头X边那条大腿 / 那边肩膀]", side)
SQUAT="模特双手叉腰，蹲到大腿和地面平行，再站起来；膝盖处的裤子自然弯折"; unverified("深蹲")
STEP="模特从台阶下面一步跨上两级台阶，站稳，膝盖处的裤子自然弯折"; unverified("跨台阶")
JUMP="模特原地开合跳两下，双臂在头顶拍一下手，落地站稳，束脚口一直贴着鞋口"; unverified("开合跳（裤子）")
SIDEP="模特往镜头左边侧过身迈一步，给镜头看裤子侧面，再转回正面"
POCKET="镜头左边那条带NEW SPORT字的拉链口袋在画面中间，拉链拉着，NEW SPORT字样清楚；模特的手不碰口袋"
FACE="模特的脸一直在画面里，对着镜头说话"; TALK="模特眼睛看着镜头，张嘴对着镜头说话"
T=["0-2.5秒","2.5-5秒","5-7.5秒","7.5-10秒","10-12.5秒","12.5-15秒"]
HEAD="| 序号 | 时间 | 景别 | 机位/运镜 | 画面动作 | 展示的卖点 | 口播原文 |"
HOOD="模特上身穿一件{c}素面加厚长袖圆领卫衣，宽松，卫衣面料厚实，肚子前面的布面平平整整，袖子到手腕"
def prod(c): return f"产品：{c}加绒束脚运动裤：斜条压花面料，表面一道道斜着的短压纹，防泼水；裤腿宽松，裤脚是罗纹束脚口；裤脚翻开那一面是一整层米色短绒，又密又软；两侧胯前各一个斜开的拉链口袋，拉链布带上有NEW SPORT字样。"
def con(c, extra=""): return "约束："+QC+FAST+extra+f"全片只有模特一个人，长相不变；全片只有模特一个人在说话，所有台词都是模特说的；裤子全程是{c}款，和参考图一样不变形；整条裤子只有两侧胯前这两个拉链口袋；两侧口袋的拉链一直拉着；全片出现的字只有口袋拉链布带上的NEW SPORT。"
def wear(top, coat, c, shoe):
    s="模特：就是模特参考图里的这个男人，长相不变。"+HOOD.format(c=top)
    if coat: s+="；卫衣外面套着"+coat
    return s+f"；模特下身先穿黑色贴身薄秋裤，秋裤外面套着{c}款加绒运动裤，束脚口收在{shoe}口上面；脚上穿{shoe}。"
def voice(age, tone): return f"声音：{age}的美国男人，{tone}，音量适中，全片音量不变；{MIC}；美式英语口播，语速偏快；全片只有模特一个人在说话；无背景音乐。"
def row(n, shot, cam, act, sell, line=None): return f"| {n} | {T[n-1]} | {shot} | {cam} | {act} | {sell} | "+("{"+line+"}" if line else "无")+" |"
def build(title, ref, scene, w, c, prop, v, rows, extra=""):
    return "\n".join([title, ref, "场景："+scene+VC+CAM, w, prod(c), "道具："+prop, v, "分镜脚本：", HEAD]+rows+[con(c, extra)])
M="中景，头顶到膝盖"

LUNGE="模特把镜头左边那条腿往前迈出一大步，弯膝成弓步，后腿伸直，停一下再收回站直，膝盖处的裤子自然弯折"
JOG="模特原地小跑四步，两条腿轮流抬起，束脚口一直贴着鞋口，再站稳"
SIDE="模特双脚分开比肩宽很多，身体往镜头左边压下去，镜头左边那条腿弯膝，镜头右边那条腿伸直，裤子跟着拉开，停一下再回到中间"; unverified("侧压腿")
BENCH="模特抬起镜头左边那条腿踩上床边的木头矮凳，膝盖弯起来，裤子跟着弯折，再把腿放回地面"
unverified("侧身看版型（裤子）")

S="白色雪地靴"; ST="羽绒服拉链拉在下巴"
A=build("方案413-滑雪场山脚彩旗-黑色款加绒运动裤-15秒","参考图：@=模特；@=黑色款；@=黑色款裤脚米色绒",
 "雪后晴朗的冬天上午，天空湛蓝，滑雪场山脚的雪地上插着一排红色、黄色、蓝色的彩旗，远处是白色雪道和红色缆车，模特说话时呼出白气；阳光照在模特正面，画面明亮，颜色饱满。",
 wear("白色","正红色羽绒服，长度到腰，拉链拉在下巴","黑色",S),"黑色","无。",voice("三十岁左右","声音爽朗有力"),[
 row(1,"全身","手持，轻轻晃",f"模特穿着黑色款加绒运动裤和{S}，{ST}。{LUNGE}；{TALK}。视觉中心是弯着的膝盖","弹力","Lunge deep and these black fleece pants stretch with every move"),
 row(2,"近景，膝盖到靴子","手持，往前走近",FLIP+"。视觉中心是翻开的米色绒","加绒"),
 row(3,M,"手持，往后退一步",f"{ST}。{PINCH}；{FACE}。视觉中心是捏起的面料","厚实面料","pinch the fabric and you can feel how thick it really is"),
 row(4,"全身","手持，往后退两步",f"{ST}。模特站稳，双手垂在身体两边；{TALK}。视觉中心是大腿上的斜条压纹","斜条压纹","the diagonal texture shows up clean in the bright snow light"),
 row(5,M,"手持，轻轻晃",f"{ST}。模特用两只手掌拍一下两边大腿；{FACE}。视觉中心是大腿上的裤子","加绒束脚","cream fleece inside, ribbed cuffs outside, nothing cold gets in"),
 row(6,"全身","手持，轻轻晃",f"{ST}。{TALK}，说完笑着点一下头的那一刻，视频结束。视觉中心是模特腿上的裤子","下单","Black goes with every jacket you own, it's in my shop now."),
])

S="黑色运动鞋"
B=build("方案414-明亮健身房-棕色款加绒运动裤-15秒","参考图：@=模特；@=棕色款",
 "冬天的上午，明亮的室内健身房，红色、蓝色、黄色的健身器械，木地板上铺着橙色瑜伽垫，墙上挂着红绿相间的圣诞彩带，大窗户外是白雪；屋里灯光明亮，画面颜色饱满。",
 wear("芥末黄色",None,"棕色",S),"棕色","无。",voice("二十多岁","声音有活力，节奏快"),[
 row(1,"全身","手持，轻轻晃",f"模特穿着棕色款加绒运动裤和{S}。{JOG}；{TALK}。视觉中心是束脚口","束脚贴脚踝","Quick warm up jog and the cuffs stay locked at the ankle"),
 row(2,"全身","手持，轻轻晃",f"{SIDE}；{TALK}。视觉中心是拉开的裤腿","弹力","drop into a wide side stretch, the fabric gives with you"),
 row(3,"近景，大腿","手持，往前走近",POCKET+"。视觉中心是这条拉链口袋","拉链口袋"),
 row(4,M,"手持，往后退一步",f"模特用两只手掌拍一下两边大腿；{FACE}。视觉中心是大腿上的斜条压纹","加绒","soft cream fleece inside keeps your legs warm before the workout"),
 row(5,"全身","手持，往后退两步",f"模特站稳，双手垂在身体两边；{TALK}。视觉中心是裤子的颜色和版型","颜色","and the rich brown color still looks clean after a long day"),
 row(6,M,"手持，轻轻晃",f"{FACE}，说完笑着点一下头的那一刻，视频结束。视觉中心是模特腿上的裤子","下单","Brown is the sleeper pick of the five colors, check it below."),
])

S="驼色雪地靴"; ST="抓绒外套拉链敞开"
C=build("方案415-家里卧室矮凳-蓝色款加绒运动裤-15秒","参考图：@=模特；@=蓝色款；@=蓝色款裤腿翻开米色绒",
 "冬天的上午，家里明亮温暖的卧室，床上铺着红白格子床单，摆着几个绿色和红色的圣诞抱枕，床边一张原木矮凳，窗外正在下雪；屋里暖黄色灯光加上窗外的亮光，画面明亮，颜色饱满。",
 wear("白色","深绿色抓绒外套，长度到腰，"+OPENST,"蓝色",S),"蓝色","无。",voice("三十多岁","声音温和带笑"),[
 row(1,"全身","手持，轻轻晃",f"模特穿着蓝色款加绒运动裤和{S}，{ST}。{BENCH}；{TALK}。视觉中心是弯起来的膝盖","弹力","Step up and the knee bends easy, no pulling anywhere"),
 row(2,"近景，膝盖到靴子","手持，往前走近",FLIP+"。视觉中心是翻开的米色绒","加绒"),
 row(3,"全身","手持，往后退两步",f"{ST}。{SIDEP}；{TALK}。视觉中心是裤子侧面的版型","收脚版型","turn to the side and the tapered leg looks sharp"),
 row(4,M,"手持，往前走近",f"{ST}。模特用两只手掌拍一下两边大腿；{FACE}。视觉中心是大腿上的裤子","加绒","warm cream fleece runs all the way down the inside of the leg"),
 row(5,M,"手持，轻轻晃",f"{ST}。模特双手垂在身体两边；{FACE}。视觉中心是两侧的拉链口袋","口袋","two zip pockets on the hips keep your keys and wallet secure"),
 row(6,"全身","手持，往后退两步",f"{ST}。{TALK}，说完笑着点一下头的那一刻，视频结束。视觉中心是模特腿上的裤子","下单","Blue is the fresh pick for winter, order a pair while it lasts."),
])
os.makedirs("/tmp/out",exist_ok=True)
for n,x in zip(range(413,416),[A,B,C]): open(f"/tmp/out/{n}.txt","w",encoding="utf-8").write(x+"\n"); print(n,len(x))
open("/tmp/out/413-415.txt","w",encoding="utf-8").write("\n\n\n".join([A,B,C])+"\n")
