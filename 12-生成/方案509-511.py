# 红棕色长绒内里马甲：509/511 照458一镜到底，510 分段硬切（用户 12-23 发）
import sys, os; sys.path.insert(0, os.path.dirname(__file__))
from 拼提示词 import *
MIC=fixed("隐藏麦"); FAST=fixed("快节奏"); CAM=fixed("运镜")
VC=fixed("视觉中心").replace("；画面下面四分之一拍到的只是腿、靴子或地面","")
FACE="模特的脸一直在画面里，对着镜头说话"; TALK="模特眼睛看着镜头，张嘴对着镜头说话"
TOP="画质：用相机拍摄的真实视频，4K高清画质，细节丰富；模特无美颜、无滤镜，脸部皮肤和衣服面料的纹理真实清晰。"
LIGHT="光线明亮，光从拍摄的人身后斜着照过来，照亮模特和衣服；不管镜头怎么动、从哪个角度拍，镜头都不对着太阳、灯和窗户，光一直照在模特和衣服上，画面里没有光晕。"
F="奶黄色长绒"
R=action("翻前襟看绒（四色）").replace("米色绒",F)
L=action("翻左边前襟看绒（四色）（未验证 12-10，镜像）").replace("米色绒",F)
UP=action("拉上外套").replace("[胸口 / 下巴]","下巴"); DOWN=action("拉开外套")
OPEN=action("同时撑开两片前襟（未验证 12-23，军绿马甲；458 成片里模特自己多做的动作）").replace("军绿色摇粒绒",F)
PT="模特用食指依次点一下下摆两侧的两个斜拉链口袋，口袋拉链都拉着，橙色拉绳垂在外面"
SIDE="模特往镜头左边侧过身，再转回正面"
M="中景，头顶到大腿"; O="马甲拉链敞开"; UPD="马甲拉链拉在下巴"
T=["0-2.5秒","2.5-5秒","5-7.5秒","7.5-10秒","10-12.5秒","12.5-15秒"]
H=["0-2秒","2-4.5秒","4.5-6秒","6-7.5秒","7.5-10秒","10-12秒","12-15秒"]
def v(x): return "{"+x+"}" if x else "无"
def row(n,shot,cam,act,sell,vo): return f"| {n} | {T[n-1]} | {shot} | {cam} | {act} | {sell} | {v(vo)} |"
def hrow(n,sc,shot,act,sell,vo): return f"| {n} | {H[n-1]} | {sc} | {shot} | {act} | {sell} | {v(vo)} |"
END="说完笑着点一下头的那一刻，视频结束。视觉中心是模特身上的马甲"
PROD=f"产品：红棕色马甲：哑光面料，立领，立领里外都是红棕色面料；前面一条拉链，拉链只有一个拉链头，没有袖子，长度到胯部；镜头左边腰部一块纯黑色方标；下摆两侧各一个斜拉链口袋，银色拉链头上挂着橙色拉绳，位置都和参考图一样；两片前襟翻过来的那一面是一整片{F}，又密又软。"
def build(t,scene,voice,rows,top,pants,shoe,zipc,start="拉链敞开",hard=False,extra=""):
    head=[t,TOP,"参考图：@=模特；@=红棕色马甲正面；@=马甲内里，严格按照参考图上衣服的细节生成"]
    head+= scene if hard else ["场景："+scene+LIGHT+VC+CAM]
    v2="，特写镜头里看不到脸，口播接着说不停" if hard else ""
    cols="| 序号 | 时间 | 场景 | 景别 | 画面动作 | 展示的卖点 | 口播原文 |" if hard else "| 序号 | 时间 | 景别 | 机位/运镜 | 画面动作 | 展示的卖点 | 口播原文 |"
    pace="模特动作流畅利落，没有慢动作，一个镜头做完马上硬切下一个；口播从第一个字到最后一个字连着说，中间没有停顿；" if hard else FAST
    return "\n".join(head+[
    f"模特：就是模特参考图里的这个男人，长相不变。模特上身穿一件宽松的{top}长袖圆领卫衣，外面穿红棕色马甲，{start}；下身穿{pants}，裤腿盖到脚踝，脚上穿{shoe}。",
    PROD,"道具：无。",
    f"声音：{voice}，音量适中，全片音量不变；{MIC}；美式英语口播，语速偏快，约1.3倍语速{v2}；全片只有模特一个人在说话；无背景音乐。",
    "分镜脚本：",cols]+rows+[
    "约束：整体动作节奏是正常速度的1.1到1.2倍，"+pace+zipc+"领口两边的拉链顶端平平地收住；全片只有模特一个人，长相不变；全片只有模特一个人在说话，所有台词都是模特说的；马甲全程是红棕色，和参考图一样不变形；画面干净，腰部方标是纯黑色。"])
ZUP="拉上以前马甲前面的拉链完全敞开，整条前拉链只有一个拉链头，停在下摆底端；"
ZDN="拉开以后马甲前面的拉链完全敞开，整条前拉链只有一个拉链头，停在下摆底端；"
A=build("方案509-圣诞树农场-撑开前襟开头-红棕色长绒马甲-15秒","冬天晴朗的白天，圣诞树农场，后面是一排排绿色的圣诞树，旁边停着一辆红色木拖车，车上放着两棵捆好的树，地上有残雪和脚印；","四十岁左右的美国男人，声音爽朗",[
 row(1,M,"手持，轻轻晃",f"模特穿着长裤和靴子，{O}。{OPEN}；{FACE}。视觉中心是两边的绒","整片加绒","Look how thick the fleece is inside this vest"),
 row(2,"中景","手持，往前走近",f"{O}。{R}；{FACE}","绒厚","my hand sinks right in, it's that soft"),
 row(3,"中景","手持，轻轻晃",f"{O}。{L}；{FACE}","两边都有绒","this side too, all the way down to the hem"),
 row(4,M,"手持，往后退一步",f"{O}。{PT}；{FACE}。视觉中心是口袋上的橙色拉绳","橙色拉绳口袋","two zip pockets, with orange pulls you can grab with gloves on"),
 row(5,M,"手持，轻轻晃",f"{UP}；{FACE}。视觉中心是立起来的立领","立领","zip it to the chin, wind stays out"),
 row(6,"全身","手持，往后退两步",f"{UPD}。{TALK}，{END}","下单","Weekend trips with the family, this is the one, grab yours below."),
],"墨绿色","深蓝色牛仔长裤","棕色工装靴",ZUP)
B=build("方案510-街角咖啡店外-长绒特写开头-红棕色长绒马甲-15秒",[
 "场景一：冬天晴朗的白天，街角咖啡店外，蓝色墙面，一张黄色圆桌和两把黄色椅子，桌上放着一个白色咖啡杯，地上有水印和落叶；"+LIGHT,
 "场景二：同一条街的红砖墙边，墙边靠着一辆绿色自行车，地上有落叶；光同样从拍摄的人身后照过来。",
 "镜头：全片分段硬切，每个镜头机位固定、平视，不推不拉，像真人拿着相机拍的，带一点自然的手持感；每个镜头只展示一件事；"+VC],
 "三十五岁左右的美国男人，声音爽快有劲",[
 hrow(1,"场景一","特写，翻开的前襟",f"视觉中心是{F}。模特穿着长裤和运动鞋，{O}，镜头左边那片前襟翻开着，翻开那一面朝着镜头；模特一只手手掌平平地按进{F}里，按下去陷进去，松手又鼓回来","绒厚","Feel that, it's like a blanket inside"),
 hrow(2,"场景一",M,f"{O}。{R}；{FACE}。视觉中心是{F}","整片加绒","the whole vest is lined with it, front and back"),
 hrow(3,"场景一","特写，下摆口袋",f"视觉中心是橙色拉绳。{O}。镜头右边下摆的斜拉链口袋在画面中间，口袋拉链拉着，橙色拉绳垂在外面，模特的手不碰口袋","橙色拉绳口袋","zip pockets with bright orange pulls"),
 hrow(4,"场景一","特写，腰部方标",f"视觉中心是纯黑色方标。{O}。镜头左边腰部的方标在画面中间，周围红棕色面料的纹理清楚","方标和面料","one clean black patch"),
 hrow(5,"场景一","中近景，头顶到腰",f"{UP}；{FACE}。视觉中心是立起来的立领","立领","zip it up and your neck's covered"),
 hrow(6,"场景二","全身",f"{UPD}。{SIDE}；{TALK}。视觉中心是模特身上的马甲","版型","warm, but it still looks sharp on the way to work"),
 hrow(7,"场景二",M,f"{UPD}。{TALK}，{END}","下单","No bulky coat, no cold mornings, get this vest right here."),
],"藏蓝色","黑色工装长裤","白色运动鞋",ZUP,hard=True)
C=build("方案511-马场围栏边-一拉到底露绒开头-红棕色长绒马甲-15秒","冬天晴朗的白天，马场的白色木围栏边，后面是一座红色马厩，围栏旁边堆着几捆金黄色干草，地上有干草屑和脚印；","五十岁左右的美国男人，声音低沉有劲",[
 row(1,M,"手持，轻轻晃",f"模特穿着长裤和靴子，马甲拉链拉在领口。{DOWN}；两片前襟松开，露出里面的{F}；{FACE}。视觉中心是露出来的绒","拉开露绒","Looks like a plain brown vest, right? Now watch this"),
 row(2,"中景","手持，往前走近",f"{O}。{R}；{FACE}","绒厚","thick, fluffy fleece, you can press right into it"),
 row(3,"中景","手持，轻轻晃",f"{O}。{L}；{FACE}","两边都有绒","both sides, so your chest and back stay warm"),
 row(4,M,"手持，往后退一步",f"{O}。{PT}；{FACE}。视觉中心是口袋上的橙色拉绳","橙色拉绳口袋","zip pockets here and here, easy orange pulls"),
 row(5,"全身","手持，往后退两步",f"{O}。{SIDE}；{TALK}。视觉中心是模特身上的马甲","手臂活动自如","no sleeves, so your arms move free all day"),
 row(6,"全身","手持，轻轻晃",f"{O}。{TALK}，{END}","下单","If heavy coats slow you down, get this vest instead, link's below."),
],"黑色","浅蓝色牛仔长裤","棕色牛仔靴",ZDN,start="拉链拉在领口")
os.makedirs("/tmp/out",exist_ok=True)
for n,x in ((509,A),(510,B),(511,C)): open(f"/tmp/out/{n}.txt","w",encoding="utf-8").write(lock_wear(x)+"\n"); print(n,len(x))
