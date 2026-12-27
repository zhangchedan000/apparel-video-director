# 四色连帽加绒外套：560/561 一镜到底，562 分段硬切单场景（用户 12-27 发）；公用部分读 方案512-514.py
import os
HERE=os.path.dirname(os.path.abspath(__file__)); __file__=os.path.join(HERE,"方案560-562.py")
exec(open(os.path.join(HERE,"方案512-514.py"),encoding="utf-8").read().split("A=build(")[0])
HOOD=action("戴帽子")
A=build("方案560-轮渡甲板-撑开露绒开头-黑色连帽加绒外套-15秒","黑色","@=黑色外套正面","冬天晴朗的白天，轮渡的甲板上，白色栏杆上挂着两个橙色救生圈，后面是蓝色海面，甲板上有水印；","黑色连帽加绒外套","五十岁左右的美国男人，声音低沉有劲",[
 row(1,M,"手持，轻轻晃",f"模特穿着长裤和靴子，{O}。{OPEN}；{FACE}。视觉中心是两边的{F}","整片加绒","Take a look at this, the whole inside is fleece"),
 row(2,"中景","手持，往前走近",f"{O}。{R}；{FACE}","绒厚","thick and soft, press it and it comes right back"),
 row(3,M,"手持，往后退一步",f"{ZIP}；{FACE}。视觉中心是拉好的外套","拉上挡风","zip it up and that sea wind stays out"),
 row(4,M,"手持，轻轻晃",f"{UPD}。模特用食指依次点一下两侧腰部的两个拉链口袋，口袋拉链都拉着；{FACE}。视觉中心是腰部拉链口袋","拉链口袋","both pockets zip shut, so your phone stays put"),
 row(5,"全身","手持，往后退两步",f"{UPD}。{SIDE}；{TALK}。视觉中心是模特身上的外套","版型","sits right at the hip, easy to move in"),
 row(6,"全身","手持，轻轻晃",f"{UPD}。{TALK}，{END}","下单","Always out in the wind? Get this jacket, link's below."),
],"酒红色","深蓝色牛仔长裤","棕色徒步靴",ZUP)
B=build("方案561-雪后伐木场-拍雪开头-棕色连帽加绒外套-15秒","棕色","@=棕色外套正面","冬天晴朗的白天，雪后的伐木场，后面整齐码着一堆原木，旁边停着一台黄色装载机，雪地上有车辙和脚印；","棕色连帽加绒外套","四十五岁左右的美国男人，声音沉稳带笑",[
 row(1,M,"手持，轻轻晃",f"模特穿着长裤和靴子，{O}，镜头左边那只袖子的前臂上沾着一片白雪；模特用镜头右边那只手的手掌在这片雪上从上往下拍两下，拍完以后雪全部掉下去，袖子还是干的；{FACE}。视觉中心是袖子上的雪","防泼水","Snow on the sleeve? Pat it twice, it's gone, still dry"),
 row(2,"中景","手持，往前走近",f"{O}。{R}；{FACE}","绒厚","and inside, thick soft fleece from top to bottom"),
 row(3,"中景","手持，轻轻晃",f"{O}。{L}；{FACE}","两边都有绒","same on this side, no thin spots anywhere"),
 row(4,M,"手持，往后退一步",f"{O}。{HOOD}；{FACE}。视觉中心是戴好的帽子","帽子","snow coming down again? hood goes up"),
 row(5,"中近景，头顶到胸口","手持，轻轻晃",f"{O}，帽子戴着。{CORD}；{FACE}。视觉中心是银色绳头","帽绳","pull these cords and it stays right where you want it"),
 row(6,"全身","手持，往后退两步",f"{O}，帽子戴着。{TALK}，{END}","下单","If snow doesn't stop your workday, grab this one right here."),
],"墨绿色","黑色工装长裤","棕色雪地靴","外套前面的拉链全程完全敞开，整条前拉链只有一个拉链头，停在下摆底端；帽子戴上以后一直戴着；")
S="场景一"
C=build("方案562-陶艺工坊-按绒特写开头-蓝色连帽加绒外套-15秒","蓝色","@=蓝色外套正面；@=黑色外套正面",[
 "场景一：冬天的白天，陶艺工坊里面，木架上整齐摆满红、黄、蓝、绿色的陶罐，前面一张木工作台，台面上有干掉的陶土；"+LIGHT,CUT.replace("全片分段硬切，","全片分段硬切，都在同一个地方拍，")],NAME.format("蓝色","黑色"),"三十五岁左右的美国男人，声音爽快有劲",[
 hrow(1,"0-2秒",S,"特写，翻开的前襟",f"视觉中心是{F}。模特穿着长裤和靴子，{O}，镜头左边那片前襟翻开着，翻开那一面朝着镜头；模特一只手手掌平平地按进{F}里，按下去陷进去，松手又鼓回来","绒厚","Feel that? It's like wearing a blanket"),
 hrow(2,"2-4.5秒",S,M,f"{O}。{OPEN}；{FACE}。视觉中心是两边的{F}","整片加绒","the whole inside is lined, both sides, front to back"),
 hrow(3,"4.5-6.5秒",S,M,HOLD("黑色"),"多色","mine's blue, but here's the black one"),
 hrow(4,"6.5-8秒",S,"特写，袖口",f"视觉中心是袖口。{O}。袖口的罗纹收口贴着手腕，斜条压纹清楚","袖口挡风","snug cuffs, no cold air"),
 hrow(5,"8-10秒",S,"中近景，头顶到腰",f"{ZIP}；{FACE}。视觉中心是拉好的外套","拉上保暖","zip it up and you're warm in seconds"),
 hrow(6,"10-12秒",S,"全身",f"{UPD}。{SIDE}；{TALK}。视觉中心是模特身上的外套","版型","and it's comfy enough to keep on all day"),
 hrow(7,"12-15秒",S,M,CTA("黑色"),"多色下单","Gray, blue, black or brown, tap below and get yours."),
],"芥末黄色","深灰色牛仔长裤","黑色马丁靴",ZUP,hold="黑色")
def single(p): return p.replace("场景一：","场景：").replace("| 序号 | 时间 | 场景 |","| 序号 | 时间 |").replace("秒 | 场景一 |","秒 |")
os.makedirs("/tmp/out",exist_ok=True)
for n,x in ((560,A),(561,B),(562,C)):
    x=x.replace(TALK,"模特眼睛看着镜头；"+FACE) if n==562 else x
    x=lock_wear(x); x=single(x) if n==562 else x
    open(f"/tmp/out/{n}.txt","w",encoding="utf-8").write(x+"\n"); print(n,len(x))
