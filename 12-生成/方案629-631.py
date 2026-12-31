# 五色长绒内里马甲：629/630 一镜到底，631 分段硬切单场景（用户 12-31 发）；声音统一 HOST；公用部分读 方案509-511.py
import os
HERE=os.path.dirname(os.path.abspath(__file__)); __file__=os.path.join(HERE,"方案629-631.py")
exec(open(os.path.join(HERE,"方案509-511.py"),encoding="utf-8").read().split("A=build(")[0])
def color(p,c,h=None):
    p=p.replace("红棕色",c)
    if c=="藏蓝色": p=p.replace("一块纯黑色方标","一块深棕色方标").replace("腰部方标是纯黑色","腰部方标是深棕色")
    if h: p=p.replace(f"@={c}马甲正面",f"@={c}马甲正面；@={h}马甲正面").replace(f"马甲全程是{c}，和参考图一样不变形；",f"模特身上的马甲全程是{c}，和参考图一样不变形；{h}款只在模特手里的衣架上，拉链拉着；")
    return p
FULLT=f"{UPD}。{SIDE}；{TALK}。视觉中心是模特身上的马甲"
A=color(build("方案629-雪后果园蓝色拖拉机-一拉到底露绒开头-军绿色长绒马甲-15秒","冬天晴朗的白天，雪后的果园，后面停着一辆蓝色拖拉机，旁边摞着几个红色苹果筐，雪地上有车辙和脚印；",HOST,[
 row(1,M,"手持，轻轻晃",f"模特穿着长裤和靴子，马甲拉链拉在领口。{DOWN}；两片前襟松开，露出里面的{F}；{FACE}。视觉中心是露出来的绒","拉开露绒","Looks like a light vest, right? Now unzip it"),
 row(2,"中景","手持，往前走近",f"{O}。{R}；{FACE}","绒厚","that's long, fluffy fleece, press it and it springs back"),
 row(3,"中景","手持，轻轻晃",f"{O}。{L}；{FACE}","两边都有绒","this side too, soft from top to bottom"),
 row(4,M,"手持，往后退一步",f"{O}。{PT}；{FACE}。视觉中心是口袋上的橙色拉绳","橙色拉绳口袋","two zip pockets, with orange pulls you can grab fast"),
 row(5,M,"手持，轻轻晃",f"{UP}；{FACE}。视觉中心是立起来的立领","立领挡风","zip it up, and the collar blocks the wind"),
 row(6,"全身","手持，往后退两步",f"{UPD}。{TALK}，{END}","下单","Out working in the orchard or the yard, grab one below."),
],"黑色","深蓝色牛仔长裤","棕色工装靴","马甲敞开的时候前面的拉链完全分开，整条前拉链只有一个拉链头，停在下摆底端；",start="拉链一开始拉在领口"),"军绿色")
B=color(build("方案630-海边红白灯塔-撑开前襟开头-藏蓝色长绒马甲-15秒","冬天晴朗的白天，海边的石板路上，后面是一座红白条纹的灯塔，旁边停着一条黄色小木船，地上有残雪和水印；",HOST,[
 row(1,M,"手持，轻轻晃",f"模特穿着长裤和靴子，{O}。{OPEN}；{FACE}。视觉中心是两边的绒","整片加绒","Both sides open, and it's all thick fluffy fleece"),
 row(2,"中景","手持，往前走近",f"{O}。{R}；{FACE}","绒厚","my hand sinks in, that's how deep this fleece is"),
 row(3,M,"手持，往后退一步",f"{O}。{PT}；{FACE}。视觉中心是口袋上的橙色拉绳","橙色拉绳口袋","zip pockets here and here, with bright orange pulls"),
 row(4,M,"手持，轻轻晃",f"{UP}；{FACE}。视觉中心是立起来的立领","立领挡风","zip it to the chin, no wind down your neck"),
 row(5,"全身","手持，往后退两步",FULLT,"手臂活动自如","no sleeves, so your arms can move any way you want"),
 row(6,"全身","手持，轻轻晃",f"{UPD}。{TALK}，{END}","下单","Windy by the ocean? Get this vest, link's below."),
],"酒红色","黑色工装长裤","棕色徒步靴",ZUP),"藏蓝色")
S="场景一"; E="模特眼睛看着镜头；"+FACE
def kr(n,t,shot,act,sell,vo): return f"| {n} | {t} | {S} | {shot} | {act} | {sell} | {v(vo)} |"
HB=f"模特双手举着衣架上的黑色款放在胸前，正面朝着镜头；{E}"
C=color(build("方案631-渔具店-按绒特写开头-红棕色长绒马甲-15秒",[
 "场景一：冬天的白天，渔具店里面，木板墙上整齐挂满红、黄、蓝、绿色的鱼漂，旁边立着一排钓竿，木地板上有磨痕；"+LIGHT,
 "镜头：全片分段硬切，都在同一个地方拍，每个镜头机位固定、平视，不推不拉，像真人拿着相机拍的，带一点自然的手持感；每个镜头只展示一件事；"+VC],HOST,[
 kr(1,"0-2秒","特写，翻开的前襟",f"视觉中心是{F}。模特穿着长裤和靴子，{O}，镜头左边那片前襟翻开着，翻开那一面朝着镜头；模特一只手手掌平平地按进{F}里，按下去陷进去，松手又鼓回来","绒厚","Press this fleece, look how deep my hand goes"),
 kr(2,"2-4秒",M,f"{O}。{OPEN}；{FACE}。视觉中心是两边的绒","整片加绒","and it's on both sides, the whole inside"),
 kr(3,"4-6秒",M,f"{O}。{HB}。视觉中心是手里的黑色款","多色","I'm in the red, and here's the black"),
 kr(4,"6-7.5秒","特写，腰部到下摆",f"视觉中心是橙色拉绳。{O}；镜头左边下摆的斜拉链口袋在画面中间，口袋拉链拉着，橙色拉绳垂在外面；模特的手不碰口袋","橙色拉绳口袋","orange pulls, easy with gloves on"),
 kr(5,"7.5-9.5秒","中近景，头顶到腰",f"{UP}；{FACE}。视觉中心是立起来的立领","立领挡风","zip it up, and your neck stays warm"),
 kr(6,"9.5-12秒","全身",FULLT.replace(TALK,E),"上身效果","light to wear, and easy to layer"),
 kr(7,"12-15秒",M,f"{UPD}。{HB}，说完笑着点一下头，视频结束。视觉中心是手里的黑色款","多色下单","Five colors in all, tap below and pick your favorite."),
],"藏蓝色","深灰色牛仔长裤","黑色马丁靴",ZUP,hard=True),"暗红色","黑色")
def single(p): return p.replace("场景一：","场景：").replace("| 序号 | 时间 | 场景 |","| 序号 | 时间 |").replace("秒 | 场景一 |","秒 |")
os.makedirs("/tmp/out",exist_ok=True)
for n,x in ((629,A),(630,B),(631,C)):
    x=lock_wear(x); x=single(x) if n==631 else x
    open(f"/tmp/out/{n}.txt","w",encoding="utf-8").write(x+"\n"); print(n,len(x))
