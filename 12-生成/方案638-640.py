# 六色双面加绒马甲：638 全程光面 / 639 全程绒面 一镜到底，640 分段硬切单场景两面切换（用户 12-31 发）；声音统一 HOST；公用部分读 方案554-556.py、575-577.py
import os
HERE=os.path.dirname(os.path.abspath(__file__)); __file__=os.path.join(HERE,"方案638-640.py")
exec(open(os.path.join(HERE,"方案575-577.py"),encoding="utf-8").read().split('f="灰色摇粒绒"')[0])
f="军绿色摇粒绒"
A=bd("方案638-雪后公园冰淇淋车-数口袋开头-军绿色双面加绒马甲-15秒","军绿色","冬天晴朗的白天，雪后的公园路边，后面停着一辆红白色冰淇淋车，旁边一张蓝色长椅，地上有残雪和脚印；",HOST,[
 row(1,M,"手持，轻轻晃",f"模特穿着长裤和靴子，{IN}。{PT}；{FACE}。视觉中心是光面上的口袋","四个外口袋","One, two, three, four zip pockets, and that's just the outside"),
 row(2,M,"手持，往前走近",f"{IN}。{OP(f)}；{FACE}。视觉中心是两边的{f}","双面穿","open it up, you can wear this fleece side out too"),
 row(3,"中景","手持，轻轻晃",f"{IN}。{RT(f)}；{FACE}","绒厚","press it, it's thick and it bounces back"),
 row(4,M,"手持，往后退一步",f"{UP}；{FACE}。视觉中心是立起来的立领","立领挡风","zip it to your chin, and the wind stays out"),
 row(5,"全身","手持，往后退两步",f"{INZ}。{SIDE}；{TALK}。视觉中心是模特身上的马甲","手臂活动自如","your arms stay free, so you can do anything"),
 row(6,"全身","手持，轻轻晃",f"{INZ}。{TALK}，{END}","下单","Two vests in one, grab yours, link's below."),
],"酒红色","深蓝色牛仔长裤","黑色马丁靴",ZUP,"光面朝外，拉链一开始敞开","全程光面朝外")
f="灰色摇粒绒"
B=bd("方案639-雪后滑雪缆车站-翻开露光面开头-灰色双面加绒马甲-15秒","灰色","冬天晴朗的白天，雪后的滑雪场，后面是一座红色缆车站，旁边立着一排蓝色和黄色的滑雪板，雪地上有靴印；",HOST,[
 row(1,"中景","手持，轻轻晃",f"模特穿着长裤和靴子，{OUT}。{FR}；{FACE}。视觉中心是翻开的光面","双面穿","I'm wearing the fleece outside today, and here's the smooth side"),
 row(2,"中景","手持，轻轻晃",f"{OUT}。{FL}；{FACE}","双面穿","same over here, so you can wear it both ways"),
 row(3,"中近景，头顶到腰","手持，往前走近",f"{OUT}。模特一只手的手掌按进胸前的{f}里，按下去陷进去，松手又鼓回来；{FACE}。视觉中心是{f}","绒厚","feel how thick this is, it's so soft"),
 row(4,M,"手持，往后退一步",f"{OUT}。模特用食指依次点一下绒面下摆两侧的两个拉链口袋，口袋拉链都拉着；{FACE}。视觉中心是绒面上的口袋","绒面也有口袋","the fleece side has two zip pockets of its own"),
 row(5,"全身","手持，往后退两步",f"{OUT}。{SIDE}；{TALK}。视觉中心是模特身上的马甲","版型","goes right over a sweatshirt, easy on, easy off"),
 row(6,"全身","手持，轻轻晃",f"{OUT}。{TALK}，{END}","下单","Heading up the mountain? Get this one right here."),
],"藏蓝色","黑色工装长裤","棕色工装靴","马甲前面的拉链全程完全敞开，整条前拉链只有一个拉链头，停在下摆底端；","绒面朝外，拉链敞开","全程绒面朝外")
f="深蓝色摇粒绒"
C=bd("方案640-滑板店-绒面按绒特写开头-深蓝色双面加绒马甲-15秒","深蓝色","冬天的白天，滑板店里面，木板墙上整齐挂满红、黄、绿、橙色的纯色滑板，旁边一张木长凳，水泥地上有磨痕；",HOST,[
 sr(1,"0-2秒","特写，胸前的绒",f"视觉中心是{f}。模特穿着长裤和靴子，{OUT}；模特一只手手掌按进胸前的{f}里，按下去陷进去，松手又鼓回来","绒厚","All this thick fleece is on the outside"),
 sr(2,"2-4秒","全身",f"{OUT}，外面是一整片{f}；{EYE}。视觉中心是马甲外面的绒","绒面能穿","wear it like this, soft and cozy"),
 sr(3,"4-6秒","全身",f"{IN}，模特站在同一个位置、同样的站姿；{EYE}。视觉中心是模特身上的马甲","光面也能穿","or turn it inside out, clean and smooth"),
 sr(4,"6-8.5秒",M,f"{IN}。{PT}；{EYE}。视觉中心是光面上的口袋","四个外口袋","now you've got one, two, three, four zip pockets"),
 sr(5,"8.5-10.5秒","中近景，头顶到腰",f"{UP}，马甲光面朝外；{EYE}。视觉中心是立起来的立领","立领挡风","zip it up, and your neck's covered"),
 sr(6,"10.5-12.5秒","全身",f"{INZ}。{SIDE}；{EYE}。视觉中心是模特身上的马甲","版型","easy to throw on over just about anything"),
 sr(7,"12.5-15秒",M,f"{INZ}。{EYE}，{END}","下单","One vest, two looks, six colors, tap below for yours."),
],"芥末黄色","深灰色牛仔长裤","棕色徒步靴","马甲敞开的时候前面的拉链完全敞开，整条前拉链只有一个拉链头，停在下摆底端；","一开始绒面朝外，拉链敞开","第1、2段绒面朝外，其他几段光面朝外",hard=True)
os.makedirs("/tmp/out",exist_ok=True)
for n,x in ((638,A),(639,B),(640,C)):
    x=lock_wear(x)
    if n==640: x=x.replace("| 序号 | 时间 | 场景 |","| 序号 | 时间 |").replace("秒 | 场景一 |","秒 |")
    open(f"/tmp/out/{n}.txt","w",encoding="utf-8").write(x+"\n"); print(n,len(x))
