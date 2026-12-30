# 六色双面多口袋加绒马甲：608/609 一镜到底，610 分段硬切单场景（用户 12-30 发）；全程光面朝外；公用部分读 方案596-598.py
import os
HERE=os.path.dirname(os.path.abspath(__file__)); __file__=os.path.join(HERE,"方案608-610.py")
exec(open(os.path.join(HERE,"方案596-598.py"),encoding="utf-8").read().split('g="军绿色摇粒绒"')[0])
r="砖红色摇粒绒"
A=one("方案608-雪后露营地蓝色房车-黑拉链一拉到底开头-砖红色多口袋加绒马甲-15秒","砖红色","冬天晴朗的白天，雪后的露营地，后面停着一辆蓝色房车，旁边放着一把黄色折叠椅，地上有残雪、松针和脚印；","五十岁左右的美国男人，声音低沉有劲",[
 row(1,M,"手持，轻轻晃",f"模特穿着长裤和靴子，马甲拉链拉在领口。{DOWN}；两片前襟松开，露出里面的{r}；{FACE}。视觉中心是黑色拉链和露出来的绒","拉开露绒","Black zipper, bright red vest, now watch me open it up"),
 row(2,"中景","手持，往前走近",f"{O}。{R(r)}；{FACE}","绒厚","it's thick fleece inside, press it and it pops back"),
 row(3,"中景","手持，轻轻晃",f"{O}。{Lf(r)}；{FACE}","内袋","this side too, and there's a zip pocket in here"),
 row(4,M,"手持，往后退一步",f"{O}。{PT}；{FACE}。视觉中心是马甲上的口袋","四个外口袋","outside, one, two, three, four more zip pockets"),
 row(5,"全身","手持，往后退两步",FULL(O),"手臂活动自如","no sleeves, so your arms are free around camp"),
 row(6,"全身","手持，轻轻晃",f"{O}。{TALK}，{END}","下单","Camping in the cold? Grab this vest, link's below."),
],"黑色","深蓝色牛仔长裤","棕色工装靴",ZDN,start="拉链一开始拉在领口").replace("前面一条拉链，拉链只有一个拉链头","前面一条黑色拉链，拉链只有一个拉链头").replace("下摆两侧各一个斜拉链口袋，位置","下摆两侧各一个斜拉链口袋，口袋拉链都是黑色，位置")
g="灰色摇粒绒"
B=one("方案609-湖边红色船库-撑开露绒开头-灰色多口袋加绒马甲-15秒","灰色","冬天晴朗的白天，湖边，后面是一座红色木船库，墙边靠着几支黄色船桨，木板地上有残雪和脚印；","四十五岁左右的美国男人，声音沉稳带笑",[
 row(1,M,"手持，轻轻晃",f"模特穿着长裤和靴子，{O}。{OP(g)}；{FACE}。视觉中心是两边的{g}","整片加绒","Open this vest up, and it's fleece on both sides"),
 row(2,"中景","手持，往前走近",f"{O}。{R(g)}；{FACE}","绒厚","feel that, it's thick and really soft"),
 row(3,"中景","手持，轻轻晃",f"{O}。{Lf(g)}；{FACE}","内袋","here's a zip pocket on the inside for your wallet"),
 row(4,M,"手持，往后退一步",f"{O}。{PT}；{FACE}。视觉中心是马甲上的口袋","四个外口袋","and one, two, three, four more on the outside"),
 row(5,M,"手持，轻轻晃",f"{UP}；{FACE}。视觉中心是立起来的立领","立领挡风","zip it to the chin, and your neck stays warm"),
 row(6,"全身","手持，往后退两步",f"{UPD}。{TALK}，{END}","双面穿、下单","It's reversible too, so you get two looks, grab yours below."),
],"酒红色","黑色工装长裤","棕色徒步靴",ZUP)
k="卡其色摇粒绒"; S="场景一"
C=build("方案610-瓷砖店-点内袋特写开头-卡其色多口袋加绒马甲-15秒","卡其色","深蓝色",
 "冬天的白天，瓷砖店里面，展示墙上整齐贴满红、黄、蓝、绿色的瓷砖，旁边一张木工作台，台面上放着两块样品瓷砖，地面上有几个脚印；","XX","三十五岁左右的美国男人，声音爽快有劲",[
 hrow(1,"0-2.5秒",S,"特写，翻开的前襟下摆",f"视觉中心是内袋。模特穿着长裤和靴子，{O}，镜头左边那片前襟翻开着，翻开那一面朝着镜头；模特用食指点一下下摆的拉链内袋，内袋拉链拉着，周围是{k}","隐藏内袋","This vest has a zip pocket hidden on the inside"),
 hrow(2,"2.5-4秒",S,"特写，翻开的前襟",f"视觉中心是{k}。{PRESS(k).replace("镜头左边那片","镜头右边那片")}","绒厚","and it's all thick soft fleece"),
 hrow(3,"4-6秒",S,M,HOLD(O,"深蓝色"),"多色","I've got the khaki, and here's the navy"),
 hrow(4,"6-8秒",S,M,f"{O}。{PT}；{FACE}。视觉中心是马甲上的口袋","四个外口袋","one, two, three, four zip pockets outside"),
 hrow(5,"8-10秒",S,"中近景，头顶到腰",f"{UP}；{FACE}。视觉中心是立起来的立领","立领挡风","zip it up and the collar blocks the wind"),
 hrow(6,"10-12秒",S,"全身",FULL(UPD),"上身效果","wear it to work, or out on the weekend"),
 hrow(7,"12-15秒",S,M,CTA(UPD,"深蓝色"),"多色下单","Six colors in all, tap below and get yours."),
],"墨绿色","深灰色牛仔长裤","黑色马丁靴",ZUP)
os.makedirs("/tmp/out",exist_ok=True)
for n,x in ((608,A),(609,B),(610,C)):
    x=x.replace(TALK,"模特眼睛看着镜头；"+FACE) if n==610 else x
    x=lock_wear(x).replace("，拉链敞开；下身","，拉链一开始敞开；下身"); x=single(x) if n==610 else x
    open(f"/tmp/out/{n}.txt","w",encoding="utf-8").write(x+"\n"); print(n,len(x))
