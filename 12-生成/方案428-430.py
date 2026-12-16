import sys, os; sys.path.insert(0, os.path.dirname(__file__))
from 拼提示词 import *
TOP="画质：用相机拍摄的真实视频，4K高清画质，细节丰富；模特无美颜、无滤镜，脸部皮肤和衣服面料的纹理真实清晰。"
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
def con(c, extra=""): return "约束："+FAST+extra+f"全片只有模特一个人，长相不变；全片只有模特一个人在说话，所有台词都是模特说的；裤子全程是{c}款，和参考图一样不变形；整条裤子只有两侧胯前这两个拉链口袋；两侧口袋的拉链一直拉着；全片出现的字只有口袋拉链布带上的NEW SPORT。"
def wear(top, coat, c, shoe):
    s="模特：就是模特参考图里的这个男人，长相不变。"+HOOD.format(c=top)
    if coat: s+="；卫衣外面套着"+coat
    return s+f"；模特下身先穿黑色贴身薄秋裤，秋裤外面套着{c}款加绒运动裤，束脚口收在{shoe}口上面；脚上穿{shoe}。"
def voice(age, tone): return f"声音：{age}的美国男人，{tone}，音量适中，全片音量不变；{MIC}；美式英语口播，语速偏快；全片只有模特一个人在说话；无背景音乐。"
def row(n, shot, cam, act, sell, line=None): return f"| {n} | {T[n-1]} | {shot} | {cam} | {act} | {sell} | "+("{"+line+"}" if line else "无")+" |"
def build(title, ref, scene, w, c, prop, v, rows, extra=""):
    return "\n".join([title, TOP, ref, "场景："+scene+VC+CAM, w, prod(c), "道具："+prop, v, "分镜脚本：", HEAD]+rows+[con(c, extra)])
M="中景，头顶到膝盖"
HIGHKNEE="模特原地高抬腿四下，两条膝盖轮流抬到腰的高度，束脚口一直贴着鞋口，再站稳"; unverified("高抬腿")

S="棕色工装靴"; ST="羽绒服拉链拉在胸口"
A=build("方案428-雪后小镇人行道-灰色款加绒运动裤-15秒","参考图：@=模特；@=灰色款；@=灰色款裤脚米色绒",
 "雪后晴朗的上午，小镇主街的人行道已经扫干净，路边是红砖墙和白色木门的老店铺，一家店门口挂着一个绿色圣诞花环，路沿上堆着扫开的白雪，模特说话时呼出白气；阳光很足，照在模特正面，画面明亮。",
 wear("白色","藏青色羽绒服，长度到腰，拉链拉在胸口","灰色",S),"灰色","无。",voice("三十岁左右","声音爽快，带点笑"),[
 row(1,"全身","手持，轻轻晃",f"模特穿着灰色款加绒运动裤和{S}，{ST}。{HIGHKNEE.replace('鞋口','靴口')}；{TALK}。视觉中心是抬起的膝盖","弹力","High knees on a cold morning and these pants move with every step"),
 row(2,"近景，膝盖到靴子","手持，往前走近",FLIP+"。视觉中心是翻开的米色绒","加绒"),
 row(3,M,"手持，往后退一步",f"{ST}。{PINCH}；{FACE}。视觉中心是捏起的面料","斜条压纹","feel that diagonal texture, thick outside and soft cream fleece inside"),
 row(4,"全身","手持，往后退两步",f"{ST}。模特站稳，双手垂在身体两边；{TALK}。视觉中心是收紧的束脚口","束脚","the ribbed cuffs hug your boots so no snow gets in"),
 row(5,M,"手持，往前走近",f"{ST}。模特用两只手掌拍一下两边大腿；{FACE}。视觉中心是两侧的拉链口袋","口袋","two zip pockets keep your keys and phone from falling out"),
 row(6,"全身","手持，往后退两步",f"{ST}。{TALK}，说完笑着点一下头的那一刻，视频结束。视觉中心是模特腿上的裤子","下单","Gray matches any winter coat you own, so pick up a pair today."),
])

S="白色运动鞋"
B=build("方案429-家居卖场样板间-军绿色款加绒运动裤-15秒","参考图：@=模特；@=军绿色款；@=军绿色款裤腿米色绒",
 "冬天的白天，家居卖场里的客厅样板间，白色墙面，浅色木地板，米色沙发上搭着一条红色毛毯，沙发边一棵小圣诞树，木头茶几上放着一个透明水杯；店里灯光很亮，画面明亮干净。",
 wear("藏蓝色",None,"军绿色",S),"军绿色","一个透明水杯，放在茶几上，第2.5秒模特拿起来，倒完水放回茶几。",voice("三十五岁左右","声音温和踏实"),[
 row(1,"全身","手持，轻轻晃",f"模特穿着军绿色款加绒运动裤和{S}。{SIDEP}；{TALK}。视觉中心是裤子侧面的版型","收脚版型","From the side these joggers look clean and tapered, not baggy"),
 row(2,M,"手持，往前走近",f"模特从茶几上拿起透明杯，{POUR('镜头左边那条大腿')}；{FACE}。视觉中心是滚落的水珠","防泼水","pour water on the leg and it beads up and rolls right off"),
 row(3,"近景，膝盖到鞋","手持，往前走近",FLIP.replace("靴口","鞋口")+"。视觉中心是翻开的米色绒","加绒"),
 row(4,M,"手持，往后退一步",f"模特直起身，双手垂在身体两边；{FACE}。视觉中心是大腿上的斜条压纹","加绒保暖","a full layer of cream fleece runs down the inside of each leg"),
 row(5,"全身","手持，往后退两步",f"模特往前迈一步站稳；{TALK}。视觉中心是收紧的束脚口","束脚","ribbed cuffs and a soft waistband that stays comfy all day"),
 row(6,M,"手持，轻轻晃",f"{FACE}，说完笑着点一下头的那一刻，视频结束。视觉中心是模特腿上的裤子","下单","Army green is a little different, check out all five colors."),
])

S="灰色跑鞋"
C=build("方案430-家里洗衣房-黑色款加绒运动裤-15秒","参考图：@=模特；@=黑色款",
 "冬天的上午，家里的洗衣房，白色墙面，一台白色洗衣机和烘干机，旁边的架子上叠着几条彩色毛巾，大窗户外是白雪，阳光照进来，屋里很亮，画面明亮。",
 wear("红色",None,"黑色",S),"黑色","无。",voice("二十多岁","声音有活力"),[
 row(1,"全身","手持，轻轻晃",f"模特穿着黑色款加绒运动裤和{S}。{JUMP}；{TALK}。视觉中心是裤腰和裤腿","裤腰不掉","Jumping jacks and the waistband stays put, no pulling up"),
 row(2,M,"手持，往前走近",f"{PINCH}；{FACE}。视觉中心是捏起的面料","斜条压纹","pinch the fabric and you can feel how thick and soft it is"),
 row(3,"近景，大腿","手持，轻轻晃",POCKET+"。视觉中心是这条拉链口袋","拉链口袋"),
 row(4,M,"手持，往后退一步",f"模特用两只手掌拍一下两边大腿；{FACE}。视觉中心是大腿上的斜条压纹","加绒","cream fleece lines the whole leg so it stays warm in the cold"),
 row(5,"全身","手持，往后退两步",f"模特站稳，双手垂在身体两边；{TALK}。视觉中心是收紧的束脚口","版型","relaxed through the thigh, tapered at the ankle, easy to wear"),
 row(6,"全身","手持，轻轻晃",f"{TALK}，说完笑着点一下头的那一刻，视频结束。视觉中心是模特腿上的裤子","下单","Black never goes out of style, add a pair to your cart."),
])
os.makedirs("/tmp/out",exist_ok=True)
for n,x in zip(range(428,431),[A,B,C]): open(f"/tmp/out/{n}.txt","w",encoding="utf-8").write(x+"\n"); print(n,len(x))
open("/tmp/out/428-430.txt","w",encoding="utf-8").write("\n\n\n".join([A,B,C])+"\n")
