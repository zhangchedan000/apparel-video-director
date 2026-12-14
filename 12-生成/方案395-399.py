import sys, os; sys.path.insert(0, os.path.dirname(__file__))
from 拼提示词 import *
VC=fixed("视觉中心"); CAM=fixed("运镜"); QC=fixed("画质约束"); FAST=fixed("快节奏"); MIC=fixed("隐藏麦"); OPENST=fixed("敞开拉链状态")
FLIP=action("翻裤脚"); PINCH=action("捏面料（裤子）")
POUR=lambda side: action("倒水").replace("[镜头X边那条大腿 / 那边肩膀]", side)
LUNGE="模特把镜头左边那条腿往前迈出一大步，弯膝成弓步，后腿伸直，停一下再收回站直，膝盖处的裤子自然弯折"
JOG="模特原地小跑四步，两条腿轮流抬起，束脚口一直贴着靴口，再站稳"
SQUAT="模特双手叉腰，蹲到大腿和地面平行，再站起来；膝盖处的裤子自然弯折"; unverified("深蹲")
HIGHKNEE="模特原地高抬腿四下，两条膝盖轮流抬到腰的高度，束脚口一直贴着鞋口，再站稳"; unverified("高抬腿")
SIDE="模特双脚分开比肩宽很多，身体往镜头左边压下去，镜头左边那条腿弯膝，镜头右边那条腿伸直，裤子跟着拉开，停一下再回到中间"; unverified("侧压腿")
BALL="模特镜头右边那只手在身前把篮球往地上拍两下，篮球弹回手里"; unverified("拍篮球")
ARMS="模特双臂一起举过头顶，手掌朝前，停一下再放下，卫衣下摆只往上提一点，卫衣一直盖住腰"
POCKET="镜头左边那条带NEW SPORT字的拉链口袋在画面中间，拉链拉着，NEW SPORT字样清楚；模特的手不碰口袋"
FACE="模特的脸一直在画面里，对着镜头说话"; TALK="模特眼睛看着镜头，张嘴对着镜头说话"
T=["0-2.5秒","2.5-5秒","5-7.5秒","7.5-10秒","10-12.5秒","12.5-15秒"]
HEAD="| 序号 | 时间 | 景别 | 机位/运镜 | 画面动作 | 展示的卖点 | 口播原文 |"
HOOD="模特上身穿一件{c}素面加厚长袖圆领卫衣，宽松，卫衣面料厚实，肚子前面的布面平平整整，袖子到手腕"
def prod(c, bag=False): return f"产品：{c}加绒束脚运动裤：斜条压花面料，表面一道道斜着的短压纹，防泼水；裤腿宽松，裤脚是罗纹束脚口；裤脚翻开那一面是一整层米色短绒，又密又软；两侧胯前各一个斜开的拉链口袋，拉链布带上有NEW SPORT字样"+("，口袋里面是黑色口袋布" if bag else "")+"。"
def con(c, pk="两侧口袋的拉链一直拉着"): return "约束："+QC+FAST+f"全片只有模特一个人，长相不变；全片只有模特一个人在说话，所有台词都是模特说的；裤子全程是{c}款，和参考图一样不变形；整条裤子只有两侧胯前这两个拉链口袋；{pk}；全片出现的字只有口袋拉链布带上的NEW SPORT。"
def wear(top, coat, c, shoe):
    s="模特：就是模特参考图里的这个男人，长相不变。"+HOOD.format(c=top)
    if coat: s+="；卫衣外面套着"+coat
    return s+f"；模特下身先穿黑色贴身薄秋裤，秋裤外面套着{c}款加绒运动裤，束脚口收在{shoe}口上面；脚上穿{shoe}。"
def voice(age, tone): return f"声音：{age}的美国男人，{tone}，音量适中，全片音量不变；{MIC}；美式英语口播，语速偏快；全片只有模特一个人在说话；无背景音乐。"
def row(n, shot, cam, act, sell, line=None): return f"| {n} | {T[n-1]} | {shot} | {cam} | {act} | {sell} | "+("{"+line+"}" if line else "无")+" |"
def build(title, ref, scene, w, c, prop, v, rows, bag=False, pk="两侧口袋的拉链一直拉着"):
    return "\n".join([title, ref, "场景："+scene+VC+CAM, w, prod(c,bag), "道具："+prop, v, "分镜脚本：", HEAD]+rows+[con(c,pk)])

S="棕色工装靴"; ST="拉链拉在胸口"
A=build("方案395-雪后门前车道-黑色款加绒运动裤-15秒","参考图：@=模特；@=黑色款；@=裤脚米色绒细节",
 "雪后晴朗的冬天上午，天空湛蓝，一栋白色木屋门前的车道铺着厚厚的白雪，红色大门上挂着绿色圣诞花环，门边插着一把红色雪铲，屋檐挂着彩色串灯，模特说话时呼出白气；阳光照在模特正面，画面明亮，颜色饱满。",
 wear("白色","正红色羽绒服，长度到腰，"+ST,"黑色",S),"黑色","一个透明水杯，放在门廊台阶上，第7.5秒模特拿起来，倒完水放回台阶。",voice("三十五岁左右","声音低沉干脆"),[
 row(1,"全身","手持，从低处往上拍",f"模特穿着黑色款加绒运动裤和{S}，羽绒服{ST}。模特往前一步踩进车道边的厚雪里，雪埋到靴面，束脚口贴着靴口；{TALK}。视觉中心是踩进雪里的靴子和束脚口","不怕雪","Can your pants handle a morning of shoveling snow like this"),
 row(2,"近景，膝盖到靴子","手持，往前走近",FLIP+"。视觉中心是翻开的米色绒","加绒"),
 row(3,"全身","手持，往后退两步拉远",f"羽绒服{ST}。{SQUAT}；{TALK}。视觉中心是弯折的膝盖","弹力","squat all the way down and these fleece lined pants stretch with you"),
 row(4,"中景，头顶到膝盖","手持，往后退一步",f"羽绒服{ST}。模特从台阶上拿起透明杯，{POUR('镜头左边那条大腿')}；{FACE}。视觉中心是滚落的水珠","防泼水","pour water on the leg and it just beads up and rolls"),
 row(5,"全身","手持，轻轻晃",f"羽绒服{ST}。模特在车道上往前走两步，靴子踩在雪上，束脚口一直贴着靴口；{TALK}。视觉中心是束脚口","束脚贴靴","the ribbed cuffs stay tucked over your boots in the deep snow"),
 row(6,"中景，头顶到膝盖","手持靠近",f"羽绒服{ST}。{FACE}，说完笑着点一下头的那一刻，视频结束。视觉中心是模特腿上的裤子","下单","Black matches everything, grab a pair before the next storm rolls in."),
])

S="黑色雪地靴"; ST="扣子全部解开，前襟敞开"
B=build("方案396-圣诞树农场-灰色款加绒运动裤-15秒","参考图：@=模特；@=灰色款",
 "晴朗的冬天下午，天空湛蓝，圣诞树农场里一排排挂着白雪的绿色松树，木栅栏上缠着红色和金色的彩灯，旁边停着一辆红色手推车，车上放着一棵捆好的小松树，模特说话时呼出白气；阳光照在模特正面，画面明亮，颜色饱满。",
 wear("白色","红黑格子抓绒衬衫外套，长度到腰，"+ST,"灰色",S),"灰色","无。",voice("二十五岁左右","声音明亮，爱笑"),[
 row(1,"全身","手持，轻轻晃",f"模特穿着灰色款加绒运动裤和{S}，格子外套{ST}。{JOG}；{TALK}。视觉中心是束脚口","束脚贴靴","I spent all morning picking out our tree and my legs stayed warm"),
 row(2,"中景，头顶到膝盖","手持靠近",f"格子外套{ST}。{PINCH}；{FACE}。视觉中心是捏起的面料","斜条压纹","feel this textured fabric, it's thick but still really soft"),
 row(3,"全身","手持，往后退两步拉远",f"格子外套{ST}。{LUNGE}；{TALK}。视觉中心是弯着的膝盖","弹力","and it stretches all the way down without pulling at the knee"),
 row(4,"近景，大腿","手持，往前走近",POCKET+"。视觉中心是这条拉链口袋","拉链口袋"),
 row(5,"中景，头顶到膝盖","手持，往后退一步",f"格子外套{ST}。模特用两只手掌拍一下两边大腿；{FACE}。视觉中心是两侧的拉链口袋","口袋","two zip pockets keep my keys safe while I'm hauling trees"),
 row(6,"全身","手持，轻轻晃",f"格子外套{ST}。{TALK}，说完笑着点一下头的那一刻，视频结束。视觉中心是模特腿上的裤子","下单","Gray goes with every winter jacket, tap below and pick yours."),
])

S="白色运动鞋"; ST="拉链拉在胸口"
C=build("方案397-雪后公园篮球场-蓝色款加绒运动裤-15秒","参考图：@=模特；@=蓝色款",
 "雪后晴朗的冬天中午，天空湛蓝，公园的户外篮球场，场地已经扫干净，场边堆着白雪，后面一面彩色涂鸦墙，红色篮筐，模特说话时呼出白气；阳光照在模特正面，画面明亮，颜色饱满。",
 wear("白色","正红色羽绒马甲，长度到腰，"+ST,"蓝色",S),"蓝色","一个橙色篮球，全片在模特手里。",voice("二十多岁","声音有冲劲，节奏感强"),[
 row(1,"中景，头顶到膝盖","手持，轻轻晃",f"模特穿着蓝色款加绒运动裤和{S}，马甲{ST}。{BALL}；{FACE}。视觉中心是腰部的篮球和裤子","好活动","Cold court, no problem, these pants keep me moving all winter"),
 row(2,"全身","手持，往后退两步拉远",f"马甲{ST}，篮球夹在镜头右边腰侧。模特往镜头左边侧过身迈一步，给镜头看裤子侧面，再转回正面；{TALK}。视觉中心是裤子侧面的版型","收脚版型","the tapered cut looks clean from the side and never bags out"),
 row(3,"近景，膝盖到鞋","手持，往前走近","罗纹束脚口紧紧贴着白色运动鞋的鞋口，斜条压纹清楚。视觉中心是束脚口","束脚口"),
 row(4,"全身","手持，轻轻晃",f"马甲{ST}，篮球夹在镜头右边腰侧。{HIGHKNEE}；{TALK}。视觉中心是抬起的膝盖","弹力","high knees, quick feet, and the fabric stretches right with me"),
 row(5,"中景，头顶到膝盖","手持靠近",f"马甲{ST}，篮球夹在镜头右边腰侧。模特用镜头左边那只手拍一下大腿；{FACE}。视觉中心是大腿上的裤子","加绒","soft cream fleece inside keeps my legs warm between every single game"),
 row(6,"全身","手持，轻轻晃",f"马甲{ST}，篮球夹在镜头右边腰侧。{TALK}，说完笑着点一下头的那一刻，视频结束。视觉中心是模特腿上的裤子","下单","Snag the blue pair before the next snow day hits."),
])

S="灰色跑鞋"
D=build("方案398-家里客厅运动角-军绿色款加绒运动裤-15秒","参考图：@=模特；@=军绿色款；@=裤腿翻开米色绒细节",
 "冬天的上午，家里明亮温暖的客厅，地上铺着一张橙色瑜伽垫，旁边一棵挂满红色和金色彩球的圣诞树，大窗户外正在飘雪，窗台上放着几个红色靠垫；屋里暖黄色灯光加上窗外的亮光，画面明亮，颜色饱满。",
 wear("宝蓝色",None,"军绿色",S),"军绿色","无。",voice("三十岁出头","声音松弛温和"),[
 row(1,"全身","手持，轻轻晃",f"模特穿着军绿色款加绒运动裤和{S}，站在瑜伽垫上。{SIDE}；{TALK}。视觉中心是拉开的裤腿","弹力","Stretching at home in these is like wearing a soft blanket"),
 row(2,"近景，膝盖到鞋","手持，往前走近",FLIP.replace("靴口","鞋口")+"。视觉中心是翻开的米色绒","加绒"),
 row(3,"中景，头顶到膝盖","手持，往后退一步",f"模特直起身。{ARMS}；{FACE}。视觉中心是腰部和裤腰","裤腰舒服","the waist stays comfy, nothing digs in even when I reach up"),
 row(4,"全身","手持，往后退两步拉远",f"模特走两步到窗前，转回正面；{TALK}。视觉中心是裤子","保暖","thick cream fleece inside while the snow keeps falling outside"),
 row(5,"中景，头顶到膝盖","手持靠近",f"模特用两只手掌拍一下两边大腿；{FACE}。视觉中心是大腿上的斜条压纹","版型","loose through the leg with ribbed cuffs that stay put"),
 row(6,"全身","手持，轻轻晃",f"{TALK}，说完笑着点一下头的那一刻，视频结束。视觉中心是模特腿上的裤子","五色","Army green is my favorite of the five colors, see them all below."),
])

S="黑色徒步靴"; ST="拉链敞开"
PHONE=action("装手机（裤子口袋，照外套侧袋句改，未验证 12-14）"); unverified("装手机（裤子口袋镜头方向版）")
HAS="镜头左边口袋鼓着手机"
E=build("方案399-加油站便利店-棕色款加绒运动裤-15秒","参考图：@=模特；@=棕色款",
 "雪后晴朗的冬天上午，加油站便利店里，门口一排亮着灯的彩色饮料冰柜，红色热饮机，货架上摆满彩色包装的零食，玻璃门外是白雪和蓝天；店里灯光明亮，画面颜色饱满。",
 wear("白色","黑色素面冲锋衣，长度到腰，下摆在裤子口袋上面，两侧没有口袋，"+OPENST,"棕色",S),"棕色","一个透明水杯，放在收银台上，第5秒模特拿起来，倒完水放回收银台。",voice("四十多岁","声音有点沙哑，很有味道"),[
 row(1,"中景，头顶到膝盖","手持，轻轻晃",f"棕色款运动裤配{S}，冲锋衣敞开。{PHONE}；{FACE}","拉链口袋","Phone goes in, zip it shut, and it's not going anywhere"),
 row(2,"近景，大腿","手持，往前走近",f"镜头左边口袋拉链拉着，里面鼓起手机的形状，NEW SPORT字样清楚；模特的手不碰口袋。视觉中心是这条口袋","口袋装得住"),
 row(3,"中景，头顶到膝盖","手持，轻轻晃",f"冲锋衣{ST}，{HAS}。模特拿起透明杯，{POUR('镜头右边那条大腿')}；{FACE}。视觉中心是滚落的水珠","防泼水","spill something on the leg and it just beads up and rolls right off"),
 row(4,"全身","手持，往后退两步拉远",f"冲锋衣{ST}，{HAS}。模特往前走两步，{TALK}。视觉中心是裤子","保暖","the fleece lining keeps me warm on every freezing road trip"),
 row(5,"全身","手持，轻轻晃",f"冲锋衣{ST}，{HAS}。模特走到玻璃门口，镜头左边那只手推开门，回头，{TALK}。视觉中心是束脚口","束脚贴靴","and the cuffs hug my boots when I step back into the snow"),
 row(6,"中景，头顶到膝盖","手持靠近",f"冲锋衣{ST}，{HAS}。模特站在门口回头，{FACE}，说完笑着点一下头的那一刻，视频结束。视觉中心是模特腿上的裤子","下单","Brown is the one everyone keeps asking about, it's in my shop."),
], bag=True, pk="镜头右边口袋的拉链一直拉着；拉开、装进、拉上只做一次；运动裤口袋袋口里面是黑色口袋布")
os.makedirs("/tmp/out",exist_ok=True)
for n,x in zip(range(395,400),[A,B,C,D,E]): open(f"/tmp/out/{n}.txt","w",encoding="utf-8").write(x+"\n"); print(n,len(x))
open("/tmp/out/395-399.txt","w",encoding="utf-8").write("\n\n\n".join([A,B,C,D,E])+"\n")
print(report())
