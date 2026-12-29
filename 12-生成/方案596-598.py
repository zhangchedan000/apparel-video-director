# 六色双面多口袋加绒马甲：596/597 一镜到底，598 分段硬切单场景（用户 12-29 发）；全程光面朝外；公用部分读 方案536-538.py
import os
HERE=os.path.dirname(os.path.abspath(__file__)); __file__=os.path.join(HERE,"方案596-598.py")
_s=open(os.path.join(HERE,"方案536-538.py"),encoding="utf-8").read()
exec(_s.split('b="黑色摇粒绒"')[0]); exec("def single(p):"+_s.split("def single(p):")[1].split("os.makedirs(")[0])
def OP(f): return f"模特双手各捏住一片前襟的边缘，同时往两边撑开一个手掌宽，两片前襟翻开的那一面都是一整片平整的{f}，正对着镜头"
g="军绿色摇粒绒"
A=one("方案596-山间溪边红色吊桥-翻前襟按绒开头-军绿色多口袋加绒马甲-15秒","军绿色","冬天晴朗的白天，雪后的山间溪边，后面是一座红色吊桥，溪边石头上有残雪，地上有脚印和几片黄色落叶；","五十岁左右的美国男人，声音低沉有劲",[
 row(1,"中景","手持，轻轻晃",f"模特穿着长裤和靴子，{O}。{R(g)}；{FACE}。视觉中心是{g}","绒厚","Look at my hand, it just disappears into this thick fleece"),
 row(2,"中景","手持，往前走近",f"{O}。{Lf(g)}；{FACE}","两边都有绒、内袋","other side too, and you get a zip pocket inside here"),
 row(3,M,"手持，往后退一步",f"{O}。{PT}；{FACE}。视觉中心是马甲上的口袋","四个外口袋","outside there's one, two, three, four more zip pockets"),
 row(4,M,"手持，轻轻晃",f"{UP}；{FACE}。视觉中心是立起来的立领","立领挡风","zip it to the chin, and the fleece collar keeps your neck warm"),
 row(5,"近景，领口","手持，往前走近",f"{UPD}。立领立起来贴着下巴，立领翻过来那一面的{g}露出一点。视觉中心是立领","立领加绒",None),
 row(6,"全身","手持，往后退两步",f"{UPD}。{TALK}，{END}","双面穿、下单","And it's reversible, so wear it either way, grab one in my shop."),
],"黑色","深蓝色牛仔长裤","棕色工装靴",ZUP)
n_="深蓝色摇粒绒"
B=one("方案597-货车停车场-数口袋开头-深蓝色多口袋加绒马甲-15秒","深蓝色","冬天晴朗的白天，货车停车场，后面并排停着一辆红色和一辆黄色的大货车头，水泥地上有残雪和轮胎印；","四十五岁左右的美国男人，声音沉稳带笑",[
 row(1,M,"手持，轻轻晃",f"模特穿着长裤和靴子，{O}。{PT}；{FACE}。视觉中心是马甲上的口袋","多口袋","One, two, three, four, plenty of zip pockets on the front"),
 row(2,M,"手持，往前走近",f"{O}。{OP(n_)}；{FACE}。视觉中心是两边的{n_}","整片加绒","open it up, and the whole inside is fleece"),
 row(3,"中景","手持，轻轻晃",f"{O}。{R(n_)}；{FACE}","绒厚","press it, it's thick and it springs right back"),
 row(4,"中景","手持，轻轻晃",f"{O}。{Lf(n_)}；{FACE}","内袋","this side too, with a zip pocket for your wallet"),
 row(5,M,"手持，往后退一步",f"{UP}；{FACE}。视觉中心是立起来的立领","立领挡风","zip it to the chin and the wind stays out"),
 row(6,"全身","手持，往后退两步",f"{UPD}。{TALK}，{END}","双面穿、下单","You can wear it inside out too, grab one below."),
],"酒红色","黑色工装长裤","棕色徒步靴",ZUP)
b="黑色摇粒绒"; S="场景一"
C=build("方案598-帽子店-按绒特写开头-黑色多口袋加绒马甲-15秒","黑色","砖红色",
 "冬天的白天，帽子店里面，木板墙上整齐挂满红、黄、蓝、绿色的毛线帽，旁边一张木柜台，木地板上有磨痕；","XX","三十五岁左右的美国男人，声音爽快有劲",[
 hrow(1,"0-2秒",S,"特写，翻开的前襟",f"视觉中心是{b}。模特穿着长裤和靴子，{PRESS(b)}","绒厚","Feel this fleece, it's thick and really soft"),
 hrow(2,"2-4秒",S,"中景",f"{O}。{R(b)}；{FACE}。视觉中心是{b}","整片加绒","it runs all the way down this side"),
 hrow(3,"4-6秒",S,"中景",f"{O}。{Lf(b)}；{FACE}。视觉中心是{b}","内袋","this side too, plus a zip pocket inside"),
 hrow(4,"6-8秒",S,M,HOLD(O,"砖红色"),"多色","I'm in black, and here's the red"),
 hrow(5,"8-10秒",S,M,f"{O}。{PT}；{FACE}。视觉中心是马甲上的口袋","四个外口袋","four zip pockets on the outside"),
 hrow(6,"10-12秒",S,"中近景，头顶到腰",f"{UP}；{FACE}。视觉中心是立起来的立领","立领挡风","zip it up, no wind on your neck"),
 hrow(7,"12-15秒",S,M,CTA(UPD,"砖红色"),"多色、双面穿下单","Six colors, and you can wear both sides, tap below now."),
],"芥末黄色","深灰色牛仔长裤","黑色马丁靴",ZUP)
os.makedirs("/tmp/out",exist_ok=True)
for n,x in ((596,A),(597,B),(598,C)):
    x=x.replace(TALK,"模特眼睛看着镜头；"+FACE) if n==598 else x
    x=lock_wear(x).replace("，拉链敞开；下身","，拉链一开始敞开；下身"); x=single(x) if n==598 else x
    open(f"/tmp/out/{n}.txt","w",encoding="utf-8").write(x+"\n"); print(n,len(x))
