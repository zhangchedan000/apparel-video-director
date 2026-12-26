# 四色连帽加绒外套：512/513 照3k分段硬切+多色结尾，514 照458一镜到底（用户 12-23 发）
import sys, os; sys.path.insert(0, os.path.dirname(__file__))
from 拼提示词 import *
MIC=fixed("隐藏麦"); FAST=fixed("快节奏"); CAM=fixed("运镜")
VC=fixed("视觉中心").replace("；画面下面四分之一拍到的只是腿、靴子或地面","")
FACE="模特的脸一直在画面里，对着镜头说话"; TALK="模特眼睛看着镜头，张嘴对着镜头说话"
TOP="画质：用相机拍摄的真实视频，4K高清画质，细节丰富；模特无美颜、无滤镜，脸部皮肤和衣服面料的纹理真实清晰。"
LIGHT="光线明亮，光从拍摄的人身后斜着照过来，照亮模特和衣服；不管镜头怎么动、从哪个角度拍，镜头都不对着太阳、灯和窗户，光一直照在模特和衣服上，画面里没有光晕。"
CUT="镜头：全片分段硬切，每个镜头机位固定、平视，不推不拉，像真人拿着相机拍的，带一点自然的手持感；每个镜头只展示一件事；"+VC
F="米色短绒"; R=action("翻前襟看绒（四色）").replace("米色绒",F); L=action("翻左边前襟看绒（四色）（未验证 12-10，镜像）").replace("米色绒",F)
DOWN=action("拉开外套（从胸口开始，按原表注意把“领口”换成“胸口”）")
OPEN=action("同时撑开两片前襟（未验证 12-23，军绿马甲；458 成片里模特自己多做的动作）").replace("军绿色摇粒绒",F); ZIP=action("拉上外套").replace("[胸口 / 下巴]","胸口")
CORD=action("拉帽绳").replace("[银色绳头 / 黑色调节扣]","银色绳头"); POCKET=action("看外套侧袋")
SIDE="模特往镜头左边侧过身，再转回正面"
M="中景，头顶到大腿"; O="外套拉链敞开"; UPD="外套拉链拉在胸口，帽子搭在背后"
T=["0-2.5秒","2.5-5秒","5-7.5秒","7.5-10秒","10-12.5秒","12.5-15秒"]
def row(n,shot,cam,act,sell,vo): return f"| {n} | {T[n-1]} | {shot} | {cam} | {act} | {sell} | {{{vo}}} |"
def hrow(n,t,sc,shot,act,sell,vo): return f"| {n} | {t} | {sc} | {shot} | {act} | {sell} | {{{vo}}} |"
END="说完笑着点一下头的那一刻，视频结束。视觉中心是模特身上的外套"
def prod(name): return f"产品：{name}：斜条压纹面料，防泼水；帽子连在衣服上，脸两边各一根黑色帽绳，绳头是银色金属；前面一条拉链，拉链只有一个拉链头；两侧腰部各一个拉链口袋；袖口和下摆是罗纹收口；长度到胯部；两片前襟翻开那一面是一整片{F}，又密又软。"
def build(t,c,refs,scene,name,voice,rows,top,pants,shoe,zipc,prop="无。",start="拉链敞开",hold=None):
    hard=hold is not None
    head=[t,TOP,"参考图：@=模特；"+refs+"；@=外套内里，严格按照参考图上衣服的细节生成"]+(scene if hard else ["场景："+scene+LIGHT+VC+CAM])
    v2="，特写镜头里看不到脸，口播接着说不停" if hard else ""
    cols="| 序号 | 时间 | 场景 | 景别 | 画面动作 | 展示的卖点 | 口播原文 |" if hard else "| 序号 | 时间 | 景别 | 机位/运镜 | 画面动作 | 展示的卖点 | 口播原文 |"
    pace="模特动作流畅利落，没有慢动作，一个镜头做完马上硬切下一个；口播从第一个字到最后一个字连着说，中间没有停顿；" if hard else FAST
    tail=f"{hold}款只在模特手里的衣架上，拉链拉着；" if hard else ""
    return "\n".join(head+[
    f"模特：就是模特参考图里的这个男人，长相不变。模特上身穿一件宽松的{top}长袖圆领卫衣，外面穿{c}款连帽外套，{start}，帽子搭在背后；下身穿{pants}，裤腿盖到脚踝，脚上穿{shoe}。",
    prod(name),"道具："+prop,
    f"声音：{voice}，音量适中，全片音量不变；{MIC}；美式英语口播，语速偏快，约1.3倍语速{v2}；全片只有模特一个人在说话；无背景音乐。",
    "分镜脚本：",cols]+rows+[
    "约束：整体动作节奏是正常速度的1.1到1.2倍，"+pace+zipc+f"领口两边的拉链顶端平平地收住；全片只有模特一个人，长相不变；全片只有模特一个人在说话，所有台词都是模特说的；模特身上的外套全程是{c}，和参考图一样不变形；两片前襟翻过来的那一面全部是{F}；{tail}全片出现的字只有拉链挂片和口袋拉链布带上的字。"])
ZUP="拉上以前外套前面的拉链完全敞开，整条前拉链只有一个拉链头，停在下摆底端；"
ZDN="拉开以后外套前面的拉链完全敞开，整条前拉链只有一个拉链头，停在下摆底端；"
POUR="视觉中心是袖子。模特穿着长裤和靴子，外套拉链敞开。模特镜头左边那只手臂平伸，镜头右边那只手拿着透明塑料杯，从袖子上方十厘米往前臂外侧倒一点水，水变成一颗颗水珠滚下去"
WIPE="视觉中心是袖子。外套拉链敞开。袖子上挂着几颗水珠，模特用手指一抹，水珠掉下去，面料还是干的"
def HOLD(h): return f"{O}。模特双手举着衣架上的{h}款放在胸前，正面朝着镜头；{TALK}。视觉中心是手里的{h}款"
def CTA(h): return f"{UPD}。模特双手举着衣架上的{h}款放在胸前，正面朝着镜头；{TALK}，说完笑着点一下头，视频结束。视觉中心是手里的{h}款"
NAME="连帽加绒外套，{}和{}两件款式完全一样"
A=build("方案512-滑雪缆车站-袖子倒水开头-蓝色连帽加绒外套-15秒","蓝色","@=蓝色外套正面；@=棕色外套正面",[
 "场景一：冬天晴朗的白天，滑雪缆车站外面的雪地，后面停着一节红色缆车厢，旁边一道黄色围栏，雪地上有靴印；"+LIGHT,
 "场景二：缆车站旁边的木板墙前，墙上挂着一排红、黄、蓝、绿色的滑雪板；光同样从拍摄的人身后照过来。",CUT],NAME.format("蓝色","棕色"),"四十岁左右的美国男人，声音爽朗",[
 hrow(1,"0-2秒","场景一","特写，袖子",POUR,"防泼水","Watch the water roll right off this sleeve"),
 hrow(2,"2-3.5秒","场景一","特写，袖子",WIPE,"防泼水","just one wipe and it's dry"),
 hrow(3,"3.5-5.5秒","场景二",M,HOLD("棕色"),"多色","it comes in this brown one too"),
 hrow(4,"5.5-8秒","场景一",M,f"{O}。{OPEN}；{FACE}。视觉中心是{F}","加绒内里","inside, it's all thick soft fleece, front to back"),
 hrow(5,"8-9.5秒","场景一","中近景，头顶到腰",f"{ZIP}；{FACE}。视觉中心是拉好的外套","拉上挡风","zip it up, stay warm"),
 hrow(6,"9.5-11秒","场景一","特写，腰部口袋",f"视觉中心是腰部口袋。{UPD}。镜头左边那个腰部口袋在画面中间，口袋拉链拉着，模特的手不碰口袋","拉链口袋","zip pockets on both sides"),
 hrow(7,"11-12.5秒","场景一","全身",f"{UPD}。{TALK}。视觉中心是模特身上的外套","上身效果","ready for any snow day out here"),
 hrow(8,"12.5-15秒","场景二",M,CTA("棕色"),"多色下单","Four colors to choose from, tap below and pick yours."),
],"黑色","黑色工装长裤","棕色雪地靴",ZUP,prop="透明塑料杯，在倒水那个镜头开始时已经在模特手里。",hold="棕色")
B=build("方案513-小镇滑冰场租鞋处-按绒特写开头-灰色连帽加绒外套-15秒","灰色","@=灰色外套正面；@=蓝色外套正面",[
 "场景一：冬天的白天，小镇滑冰场的租鞋处，一张黄色木柜台，后面架子上摆着一排白色冰鞋，柜台上放着红色头盔，橡胶地垫上有水印；"+LIGHT,
 "场景二：同一个滑冰场的储物柜墙前，一整排蓝色储物柜，旁边一张红色长凳；光同样从拍摄的人身后照过来。",CUT],NAME.format("灰色","蓝色"),"三十五岁左右的美国男人，声音爽快有劲",[
 hrow(1,"0-2秒","场景一","特写，翻开的前襟",f"视觉中心是{F}。模特穿着长裤和靴子，{O}，镜头左边那片前襟翻开着，翻开那一面朝着镜头；模特一只手手掌平平地按进{F}里，按下去陷进去，松手又鼓回来","绒厚","You have to feel how soft this fleece is"),
 hrow(2,"2-4秒","场景二",M,HOLD("蓝色"),"多色","same jacket, this one's in blue"),
 hrow(3,"4-6.5秒","场景一",M,f"{O}。{R}；{FACE}。视觉中心是{F}","整片加绒","the whole inside is lined with it, collar to hem"),
 hrow(4,"6.5-8秒","场景一","特写，袖口",f"视觉中心是袖口。{O}。袖口的罗纹收口贴着手腕，斜条压纹清楚","袖口挡风","snug cuffs keep the cold out"),
 hrow(5,"8-9.5秒","场景一","特写，胸口",f"视觉中心是银色绳头。{O}。两根黑色帽绳垂在胸口两边，银色绳头清楚","帽绳细节","metal tips on the drawstring"),
 hrow(6,"9.5-11秒","场景一","中近景，头顶到腰",f"{ZIP}；{FACE}。视觉中心是拉好的外套","拉上保暖","zip it up, you're cozy"),
 hrow(7,"11-12.5秒","场景一","全身",f"{UPD}。{TALK}。视觉中心是模特身上的外套","上身效果","and it fits great"),
 hrow(8,"12.5-15秒","场景二",M,CTA("蓝色"),"多色下单","Four colors, so grab your favorite before your size is gone."),
],"墨绿色","深蓝色牛仔长裤","黑色马丁靴",ZUP,hold="蓝色")
C=build("方案514-雪地露营车旁-一拉到底露绒开头-黑色连帽加绒外套-15秒","黑色","@=黑色外套正面","冬天晴朗的白天，雪地营地里停着一辆橙白色露营车，车旁摆着两把绿色折叠椅和一个红色保温箱，雪地上有脚印；","黑色连帽加绒外套","五十岁左右的美国男人，声音低沉有劲",[
 row(1,M,"手持，轻轻晃",f"模特穿着长裤和靴子，外套拉链拉在胸口。{DOWN}；两片前襟松开，露出里面的{F}；{FACE}。视觉中心是露出来的绒","拉开露绒","Just a plain black hoodie jacket? Look what's inside"),
 row(2,"中景","手持，往前走近",f"{O}。{R}；{FACE}","绒厚","thick cream fleece, soft all the way through"),
 row(3,"中景","手持，轻轻晃",f"{O}。{L}；{FACE}","两边都有绒","same on this side too, so no cold spots"),
 row(4,"中近景，头顶到胸口","手持，轻轻晃",f"{O}。{CORD}；{FACE}。视觉中心是银色绳头","帽绳","metal tipped cords, ready when you need the hood"),
 row(5,"全身","手持，往后退两步",f"{O}。{SIDE}；{TALK}。视觉中心是模特身上的外套","版型","easy fit, with room to layer up underneath"),
 row(6,"全身","手持，轻轻晃",f"{O}。{TALK}，{END}","下单","Cold mornings at camp just got easier, go get this jacket right here."),
],"藏蓝色","深灰色工装长裤","棕色徒步靴",ZDN,start="拉链拉在胸口")
os.makedirs("/tmp/out",exist_ok=True)
for n,x in ((512,A),(513,B),(514,C)): open(f"/tmp/out/{n}.txt","w",encoding="utf-8").write(lock_wear(x)+"\n"); print(n,len(x))
