# 六色多口袋加绒马甲：536/537 照458一镜到底，538 分段硬切但全程一个场景（用户 12-26 发；刚反馈穿搭会变，减少切换）
import os
HERE=os.path.dirname(os.path.abspath(__file__)); __file__=os.path.join(HERE,"方案536-538.py")
exec(open(os.path.join(HERE,"方案518-520.py"),encoding="utf-8").read().split('G="军绿色摇粒绒"')[0])
FAST=fixed("快节奏"); CAM=fixed("运镜")
def Lf(f): return action("翻左边前襟看绒（四色）（未验证 12-10，镜像）").replace("米色绒",f)
T=["0-2.5秒","2.5-5秒","5-7.5秒","7.5-10秒","10-12.5秒","12.5-15秒"]
def row(n,shot,cam,act,sell,vo): return f"| {n} | {T[n-1]} | {shot} | {cam} | {act} | {sell} | "+("{"+vo+"}" if vo else "无")+" |"
def one(t,c,scene,voice,rows,top,pants,shoe,zipc,start="拉链敞开"):
    f=c+"摇粒绒"; k=c+"款" if c=="灰色" else c
    return "\n".join([t,TOP,f"参考图：@=模特；@={c}马甲正面；@=马甲内里，严格按照参考图上衣服的细节生成","场景："+scene+LIGHT+VC+CAM,
    f"模特：就是模特参考图里的这个男人，长相不变。模特上身穿一件宽松的{top}长袖圆领卫衣，外面穿{k}马甲，{start}；下身穿{pants}，裤腿盖到脚踝，脚上穿{shoe}。",
    f"产品：{c}多口袋加绒马甲：哑光面料，立领，前面一条拉链，拉链只有一个拉链头，没有袖子，长度到胯部；镜头左边胸口一块刺绣标，下面一个竖拉链口袋，镜头右边胸口一个小拉链口袋，下摆两侧各一个斜拉链口袋，位置都和参考图一样；两片前襟翻过来的那一面是一整片{f}，又软又厚，立领翻过来的那一面也是{f}，两片前襟翻过来那一面的下摆各有一个拉链内袋。",
    "道具：无。",f"声音：{voice}，音量适中，全片音量不变；{MIC}；美式英语口播，语速偏快，约1.3倍语速；全片只有模特一个人在说话；无背景音乐。",
    "分镜脚本：","| 序号 | 时间 | 景别 | 机位/运镜 | 画面动作 | 展示的卖点 | 口播原文 |"]+rows+[
    "约束：整体动作节奏是正常速度的1.1到1.2倍，"+FAST+zipc+f"领口两边的拉链顶端平平地收住；全片只有模特一个人，长相不变；全片只有模特一个人在说话，所有台词都是模特说的；模特身上的马甲全程是{c}，内里也是{c}，和参考图一样不变形；全片出现的字只有马甲胸口刺绣标上的字。"])
END="说完笑着点一下头的那一刻，视频结束。视觉中心是模特身上的马甲"
b="黑色摇粒绒"
A=one("方案536-铁路红车厢旁-一拉到底露绒开头-黑色多口袋加绒马甲-15秒","黑色","冬天晴朗的白天，铁路边，后面停着一节红色旧车厢，旁边一道黄色栏杆，地上有残雪、碎石和脚印；","五十岁左右的美国男人，声音低沉有劲",[
 row(1,M,"手持，轻轻晃",f"模特穿着长裤和靴子，马甲拉链拉在领口。{DOWN}；两片前襟松开，露出里面的{b}；{FACE}。视觉中心是露出来的绒","拉开露绒","Looks like a plain black vest, right? Now watch this"),
 row(2,"中景","手持，往前走近",f"{O}。{R(b)}；{FACE}","绒厚","thick soft fleece, press it and it springs back"),
 row(3,"中景","手持，轻轻晃",f"{O}。{Lf(b)}；{FACE}","两边都有绒、内袋","this side too, plus a hidden zip pocket down here"),
 row(4,M,"手持，往后退一步",f"{O}。{PT}；{FACE}。视觉中心是马甲上的口袋","四个外口袋","one, two, three, four more pockets on the outside"),
 row(5,"全身","手持，往后退两步",FULL(O),"手臂活动自如","no sleeves, so your arms stay free all day"),
 row(6,"全身","手持，轻轻晃",f"{O}。{TALK}，{END}","下单","Standing outside all day? You need this one, link's below."),
],"酒红色","深蓝色牛仔长裤","棕色工装靴",ZDN,start="拉链拉在领口")
g="灰色摇粒绒"
B=one("方案537-户外篮球场-翻前襟按绒开头-灰色多口袋加绒马甲-15秒","灰色","冬天晴朗的白天，户外篮球场，蓝色和橙色的球场地面，旁边一张绿色长椅，地上有几片落叶；","四十岁左右的美国男人，声音爽朗",[
 row(1,"中景","手持，轻轻晃",f"模特穿着长裤和运动鞋，{O}。{R(g)}；{FACE}。视觉中心是{g}","绒厚","Watch my hand, that's how thick the fleece is in this vest"),
 row(2,"中景","手持，往前走近",f"{O}。{Lf(g)}；{FACE}","两边都有绒、内袋","same on this side, and there's a zip pocket inside"),
 row(3,M,"手持，往后退一步",f"{O}。{PT}；{FACE}。视觉中心是马甲上的口袋","四个外口袋","outside, one, two, three, four, room for everything you carry"),
 row(4,M,"手持，轻轻晃",f"{UP}；{FACE}。视觉中心是立起来的立领","立领挡风","zip it to the chin when the wind picks up"),
 row(5,"近景，领口","手持，往前走近",f"{UPD}。立领立起来贴着下巴，立领翻过来那一面的{g}露出一点。视觉中心是立领","立领加绒",None),
 row(6,"全身","手持，往后退两步",f"{UPD}。{TALK}，{END}","下单","Morning walks, games with the kids, this vest does it all, grab yours below."),
],"藏蓝色","黑色工装长裤","白色运动鞋",ZUP)
k="卡其色摇粒绒"; S="场景一"
C=build("方案538-油漆店-数口袋开头-卡其色多口袋加绒马甲-15秒","卡其色","砖红色",
 "冬天的白天，油漆店里面，木架上整齐摆满红、黄、蓝、绿色的油漆桶，旁边一张蓝色工作台，台面上有几滴干掉的油漆；店里明亮均匀，","XX","四十五岁左右的美国男人，声音沉稳带笑",[
 hrow(1,"0-2.5秒",S,M,f"模特穿着长裤和靴子，{O}。{PT}；{FACE}。视觉中心是马甲上的口袋","四个外口袋","One, two, three, four, all zip pockets, nothing falls out"),
 hrow(2,"2.5-4秒",S,"特写，翻开的前襟",f"视觉中心是{k}。{PRESS(k)}","绒厚","inside, it's all thick fleece"),
 hrow(3,"4-5.5秒",S,"特写，翻开的前襟下摆",f"视觉中心是内袋。{O}，镜头左边那片前襟翻开着，翻开那一面朝着镜头；下摆的拉链内袋在画面中间，内袋拉链拉着，周围是{k}","内袋","plus a zip pocket in here"),
 hrow(4,"5.5-7.5秒",S,M,HOLD(O,"砖红色"),"多色","want something brighter? here's the red"),
 hrow(5,"7.5-9.5秒",S,"中近景，头顶到腰",f"{UP}；{FACE}。视觉中心是立起来的立领","立领挡风","zip it up and your neck stays warm"),
 hrow(6,"9.5-12秒",S,"全身",FULL(UPD),"手臂活动自如","and it's warm enough for the garage, easy to work in"),
 hrow(7,"12-15秒",S,M,CTA(UPD,"砖红色"),"多色下单","Six colors in all, tap below and get yours today."),
],"墨绿色","深灰色牛仔长裤","黑色马丁靴",ZUP)
def single(p):
    """全程一个场景：去掉场景二那行和“场景”列"""
    p="\n".join(l for l in p.split("\n") if not l.startswith("场景二：")).replace("场景一：","场景：").replace("| 序号 | 时间 | 场景 |","| 序号 | 时间 |").replace("秒 | 场景一 |","秒 |")
    return p.replace("镜头：全片分段硬切，","镜头：全片分段硬切，都在同一个地方拍，")
os.makedirs("/tmp/out",exist_ok=True)
for n,x in ((536,A),(537,B),(538,C)):
    x=x.replace(TALK,"模特眼睛看着镜头；"+FACE) if n==538 else x; x=lock_wear(x); x=single(x) if n==538 else x
    open(f"/tmp/out/{n}.txt","w",encoding="utf-8").write(x+"\n"); print(n,len(x))
