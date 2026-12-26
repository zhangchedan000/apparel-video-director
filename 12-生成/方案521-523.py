# 六色多口袋加绒马甲：521 照458一镜到底，522/523 照3k分段硬切（用户 12-25 发）；公用部分读 方案518-520.py
import os
HERE=os.path.dirname(os.path.abspath(__file__)); __file__=os.path.join(HERE,"方案521-523.py")
exec(open(os.path.join(HERE,"方案518-520.py"),encoding="utf-8").read().split('G="军绿色摇粒绒"')[0])
FAST=fixed("快节奏"); CAM=fixed("运镜")
def Lf(f): return action("翻左边前襟看绒（四色）（未验证 12-10，镜像）").replace("米色绒",f)
unverified("立领往外翻露绒（522 开头）"); unverified("手举敞开的另一件露内里（523 开头）")
T=["0-2.5秒","2.5-5秒","5-7.5秒","7.5-10秒","10-12.5秒","12.5-15秒"]
def row(n,shot,cam,act,sell,vo): return f"| {n} | {T[n-1]} | {shot} | {cam} | {act} | {sell} | "+("{"+vo+"}" if vo else "无")+" |"
n_="深蓝色摇粒绒"
rowsA=[
 row(1,M,"手持，轻轻晃",f"模特穿着长裤和靴子，{O}。{PT}；{FACE}。视觉中心是马甲上的口袋","四个外口袋","One, two, three, four, that's four zip pockets right up front"),
 row(2,"中景","手持，往前走近",f"{O}。{R(n_)}；{FACE}","加绒","open it up and it's all thick soft fleece"),
 row(3,"中景","手持，轻轻晃",f"{O}。{Lf(n_)}；{FACE}","两边都有绒、内袋","this side too, plus a zip pocket inside for your wallet"),
 row(4,M,"手持，往后退一步",f"{UP}；{FACE}。视觉中心是立起来的立领","立领挡风","zip it to the chin and that sea breeze stays out"),
 row(5,"近景，领口","手持，往前走近",f"{UPD}。立领立起来贴着下巴，立领翻过来那一面的{n_}露出一点。视觉中心是立领","立领加绒",None),
 row(6,"全身","手持，往后退两步",f"{UPD}。{TALK}，说完笑着点一下头的那一刻，视频结束。视觉中心是模特身上的马甲","下单","Made for fishing, boating or just walking the dog, grab one in my shop."),
]
A="\n".join(["方案521-海边灯塔-数口袋开头-深蓝色多口袋加绒马甲-15秒",TOP,"参考图：@=模特；@=深蓝色马甲正面；@=马甲内里，严格按照参考图上衣服的细节生成",
 "场景：冬天晴朗的白天，海边的木栈道，后面是一座红白相间的灯塔，木栏杆上挂着一排红、黄、绿色的浮球，木板上有沙子和脚印；"+LIGHT+VC+CAM,
 "模特：就是模特参考图里的这个男人，长相不变。模特上身穿一件宽松的芥末黄色长袖圆领卫衣，外面穿深蓝色马甲，拉链敞开；下身穿深灰色牛仔长裤，裤腿盖到脚踝，脚上穿棕色徒步靴。",
 f"产品：深蓝色多口袋加绒马甲：哑光面料，立领，前面一条拉链，拉链只有一个拉链头，没有袖子，长度到胯部；镜头左边胸口一块刺绣标，下面一个竖拉链口袋，镜头右边胸口一个小拉链口袋，下摆两侧各一个斜拉链口袋，位置都和参考图一样；两片前襟翻过来的那一面是一整片{n_}，又软又厚，立领翻过来的那一面也是{n_}，两片前襟翻过来那一面的下摆各有一个拉链内袋。",
 "道具：无。",f"声音：五十岁左右的美国男人，声音沉稳有劲，音量适中，全片音量不变；{MIC}；美式英语口播，语速偏快，约1.3倍语速；全片只有模特一个人在说话；无背景音乐。",
 "分镜脚本：","| 序号 | 时间 | 景别 | 机位/运镜 | 画面动作 | 展示的卖点 | 口播原文 |"]+rowsA+[
 "约束：整体动作节奏是正常速度的1.1到1.2倍，"+FAST+ZUP+"领口两边的拉链顶端平平地收住；全片只有模特一个人，长相不变；全片只有模特一个人在说话，所有台词都是模特说的；模特身上的马甲全程是深蓝色，内里也是深蓝色，和参考图一样不变形；全片出现的字只有马甲胸口刺绣标上的字。"])
k="卡其色摇粒绒"
B=build("方案522-园艺店-翻立领开头-卡其色多口袋加绒马甲-15秒","卡其色","军绿色",
 "冬天晴朗的白天，园艺店门口，绿色木门，门边停着一辆黄色手推车，车里放着几盆红色的花，地上有泥土和脚印；","园艺店的花架前，木架上摆满红、黄、蓝、橙色的花盆；","四十岁左右的美国男人，声音温和厚实",[
 hrow(1,"0-2秒","场景一","特写，领口",f"视觉中心是立领。模特穿着长裤和靴子，{O}；模特用拇指食指捏住镜头右边那一侧立领的上沿，往外翻下来，露出立领翻过来那一面的{k}","立领加绒","Even the collar on this vest is lined with fleece"),
 hrow(2,"2-3.5秒","场景一","特写，翻开的前襟",f"视觉中心是{k}。{PRESS(k)}","绒厚","and so is the whole inside"),
 hrow(3,"3.5-5.5秒","场景二",M,HOLD(O,"军绿色"),"多色","this one's in army green"),
 hrow(4,"5.5-8秒","场景一",M,f"{O}。{PT}；{FACE}。视觉中心是马甲上的口袋","四个外口袋","one, two, three, four zip pockets for gloves, keys and your phone"),
 hrow(5,"8-10秒","场景一","中近景，头顶到腰",f"{UP}；{FACE}。视觉中心是立起来的立领","立领挡风","zip it all the way up when it's windy"),
 hrow(6,"10-12秒","场景一","全身",FULL(UPD),"手臂活动自如","your arms stay free for yard work"),
 hrow(7,"12-15秒","场景二",M,CTA(UPD,"军绿色"),"多色下单","Six colors in stock, tap below and get yours today."),
],"墨绿色","深蓝色牛仔长裤","棕色工装靴",ZUP)
g="灰色摇粒绒"
OPENRED="模特双手举着衣架上的砖红色款放在胸前，这件的前襟敞开，翻开那一面朝着镜头，露出一整片和外面同色的绒"
C=build("方案523-摩托车行-手举砖红露内里开头-灰色多口袋加绒马甲-15秒","灰色","砖红色",
 "冬天晴朗的白天，摩托车行门口，停着一辆红色摩托和一辆橙色摩托，旁边立着一个蓝色工具柜，水泥地上有轮胎印；","车行的展示墙前，白色墙上挂着一排红、黄、蓝、橙色的摩托车油箱；","三十五岁左右的美国男人，声音爽快有劲",[
 hrow(1,"0-2.5秒","场景二",M,f"模特穿着长裤和靴子，身上的灰色款拉链敞开。{OPENRED}；{TALK}。视觉中心是手里砖红色款的绒","内里加绒","Look inside first, this vest is wall to wall fleece"),
 hrow(2,"2.5-5秒","场景一",M,f"{O}。{R(g)}；{FACE}。视觉中心是{g}","整片加绒","I'm wearing the gray one, same thick lining"),
 hrow(3,"5-7秒","场景一",M,f"{O}。{PT}；{FACE}。视觉中心是马甲上的口袋","四个外口袋","one, two, three, four zip pockets outside"),
 hrow(4,"7-8.5秒","场景一","特写，翻开的前襟下摆",f"视觉中心是内袋。{O}，镜头左边那片前襟翻开着，翻开那一面朝着镜头；下摆的拉链内袋在画面中间，内袋拉链拉着，周围是{g}","内袋","and more zip pockets inside"),
 hrow(5,"8.5-10.5秒","场景一","中近景，头顶到腰",f"{UP}；{FACE}。视觉中心是立起来的立领","立领挡风","zip it up and the wind stays out"),
 hrow(6,"10.5-12秒","场景一","全身",f"{UPD}。{TALK}。视觉中心是模特身上的马甲","上身效果","easy to layer up for a ride"),
 hrow(7,"12-15秒","场景二",M,CTA(UPD,"砖红色"),"多色下单","Six colors, red, gray, whatever you like, go grab one below."),
],"黑色","黑色工装长裤","黑色马丁靴",ZUP).replace("外面穿灰色马甲","外面穿灰色款马甲").replace("手里的衣架上，拉链拉着","手里的衣架上，拉链敞开")
os.makedirs("/tmp/out",exist_ok=True)
for n,x in ((521,A),(522,B),(523,C)): open(f"/tmp/out/{n}.txt","w",encoding="utf-8").write(lock_wear(x)+"\n"); print(n,len(x))
