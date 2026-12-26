# 六色多口袋加绒马甲：533 照458一镜到底（砖红），534/535 分段硬切（用户 12-25 发）；公用部分读 方案518-520.py、方案521-523.py
import os
HERE=os.path.dirname(os.path.abspath(__file__)); __file__=os.path.join(HERE,"方案533-535.py")
exec(open(os.path.join(HERE,"方案518-520.py"),encoding="utf-8").read().split('G="军绿色摇粒绒"')[0])
FAST=fixed("快节奏"); CAM=fixed("运镜")
def Lf(f): return action("翻左边前襟看绒（四色）（未验证 12-10，镜像）").replace("米色绒",f)
def OP(f): return action("同时撑开两片前襟（未验证 12-23，军绿马甲；458 成片里模特自己多做的动作）").replace("军绿色摇粒绒",f)
T=["0-2.5秒","2.5-5秒","5-7.5秒","7.5-10秒","10-12.5秒","12.5-15秒"]
def row(n,shot,cam,act,sell,vo): return f"| {n} | {T[n-1]} | {shot} | {cam} | {act} | {sell} | "+("{"+vo+"}" if vo else "无")+" |"
r="砖红色摇粒绒"
A="\n".join(["方案533-渔船码头-数口袋开头-砖红色多口袋加绒马甲-15秒",TOP,"参考图：@=模特；@=砖红色马甲正面；@=马甲内里，严格按照参考图上衣服的细节生成",
 "场景：冬天晴朗的白天，渔船码头，后面停着一排红、蓝、黄色的小渔船，木板上放着一捆绳子，木板上有水印和脚印；"+LIGHT+VC+CAM,
 "模特：就是模特参考图里的这个男人，长相不变。模特上身穿一件宽松的黑色长袖圆领卫衣，外面穿砖红色马甲，拉链敞开；下身穿深蓝色牛仔长裤，裤腿盖到脚踝，脚上穿棕色工装靴。",
 f"产品：砖红色多口袋加绒马甲：哑光面料，立领，前面一条拉链，拉链只有一个拉链头，没有袖子，长度到胯部；镜头左边胸口一块刺绣标，下面一个竖拉链口袋，镜头右边胸口一个小拉链口袋，下摆两侧各一个斜拉链口袋，位置都和参考图一样；前面的拉链和四个口袋的拉链都是黑色；两片前襟翻过来的那一面是一整片{r}，又软又厚，立领翻过来的那一面也是{r}，两片前襟翻过来那一面的下摆各有一个拉链内袋。",
 "道具：无。",f"声音：五十岁左右的美国男人，声音低沉有劲，音量适中，全片音量不变；{MIC}；美式英语口播，语速偏快，约1.3倍语速；全片只有模特一个人在说话；无背景音乐。",
 "分镜脚本：","| 序号 | 时间 | 景别 | 机位/运镜 | 画面动作 | 展示的卖点 | 口播原文 |",
 row(1,M,"手持，轻轻晃",f"模特穿着长裤和靴子，{O}。{PT}；{FACE}。视觉中心是黑色拉链口袋","四个外口袋","One, two, three, four, plenty of zip pockets for a day out"),
 row(2,"中景","手持，往前走近",f"{O}。{R(r)}；{FACE}","加绒","flip it open, thick soft fleece all the way down"),
 row(3,"中景","手持，轻轻晃",f"{O}。{Lf(r)}；{FACE}","两边都有绒、内袋","same on this side, with a zip pocket for your phone"),
 row(4,M,"手持，往后退一步",f"{UP}；{FACE}。视觉中心是立起来的立领","立领挡风","zip it to the chin and the wind can't get in"),
 row(5,"近景，领口","手持，往前走近",f"{UPD}。立领立起来贴着下巴，立领翻过来那一面的{r}露出一点。视觉中心是立领","立领加绒",None),
 row(6,"全身","手持，往后退两步",f"{UPD}。{TALK}，说完笑着点一下头的那一刻，视频结束。视觉中心是模特身上的马甲","下单","Great for fishing, boating or cold mornings, grab one in my shop."),
 "约束：整体动作节奏是正常速度的1.1到1.2倍，"+FAST+ZUP+"领口两边的拉链顶端平平地收住；全片只有模特一个人，长相不变；全片只有模特一个人在说话，所有台词都是模特说的；模特身上的马甲全程是砖红色，内里也是砖红色，和参考图一样不变形；全片出现的字只有马甲胸口刺绣标上的字。"])
g="军绿色摇粒绒"
B=build("方案534-农机店-拉到下巴开头-军绿色多口袋加绒马甲-15秒","军绿色","卡其色",
 "冬天晴朗的白天，农机店门口，后面停着一辆绿色拖拉机，旁边放着一个红色油桶，水泥地上有泥土和轮胎印；","农机店的侧面，一排黄色大轮毂靠在蓝色铁皮墙上；","五十岁左右的美国男人，声音沉稳有劲",[
 hrow(1,"0-2秒","场景一","中近景，头顶到腰",f"模特穿着长裤和靴子，马甲拉链一开始是敞开的。{UP}，立领立起来；{FACE}。视觉中心是立起来的立领","立领挡风","One zip, and the wind stays out of this vest"),
 hrow(2,"2-3.5秒","场景一","特写，领口",f"视觉中心是立领。{UPD}。立领立起来贴着下巴，立领翻过来那一面的{g}露出一点，纹理清楚","立领加绒","there's fleece right inside the collar"),
 hrow(3,"3.5-5.5秒","场景二",M,HOLD(UPD,"卡其色"),"多色","I also like it in khaki"),
 hrow(4,"5.5-7.5秒","场景一",M,f"{UPD}。{PT}；{FACE}。视觉中心是马甲上的口袋","四个外口袋","one, two, three, four zip pockets"),
 hrow(5,"7.5-10秒","场景一",M,f"{UPD}。{DOWN}；两片前襟松开，露出里面的{g}；{FACE}。视觉中心是露出来的绒","拉开露绒","open it up, and it's thick fleece all the way down"),
 hrow(6,"10-12秒","场景一","全身",FULL(O),"手臂活动自如","no sleeves, so you can work freely all day"),
 hrow(7,"12-15秒","场景二",M,CTA(O,"卡其色"),"多色下单","Six colors to pick from, tap below and get yours."),
],"酒红色","黑色工装长裤","黑色马丁靴","马甲敞开的时候前面的拉链完全分开，整条前拉链只有一个拉链头，停在下摆底端；")
n_="深蓝色摇粒绒"
C=build("方案535-彩色蜂箱果园-撑开前襟开头-深蓝色多口袋加绒马甲-15秒","深蓝色","军绿色",
 "冬天晴朗的白天，果园边的草地上，摆着一排红、黄、蓝、白色的木蜂箱，草地上有残雪和脚印；","果园旁边的红色谷仓门前，门边放着一个绿色浇水壶；","四十岁左右的美国男人，声音爽朗",[
 hrow(1,"0-2秒","场景一",M,f"模特穿着长裤和靴子，{O}。{OP(n_)}；{FACE}。视觉中心是两边的{n_}","整片加绒","Take a look inside, this vest is all fleece"),
 hrow(2,"2-3.5秒","场景一","特写，翻开的前襟",f"视觉中心是{n_}。{PRESS(n_)}","绒厚","really thick, really soft"),
 hrow(3,"3.5-5秒","场景一","特写，翻开的前襟下摆",f"视觉中心是内袋。{O}，镜头左边那片前襟翻开着，翻开那一面朝着镜头；下摆的拉链内袋在画面中间，内袋拉链拉着，周围是{n_}","内袋","with a hidden pocket down here"),
 hrow(4,"5-7秒","场景二",M,HOLD(O,"军绿色"),"多色","this is the army green, looks good too"),
 hrow(5,"7-9秒","场景一",M,f"{O}。{PT}；{FACE}。视觉中心是马甲上的口袋","四个外口袋","one, two, three, four pockets outside"),
 hrow(6,"9-11秒","场景一","中近景，头顶到腰",f"{UP}；{FACE}。视觉中心是立起来的立领","立领挡风","zip it up and your neck stays warm"),
 hrow(7,"11-12.5秒","场景一","全身",f"{UPD}。{TALK}。视觉中心是模特身上的马甲","上身效果","just perfect for all those weekend chores"),
 hrow(8,"12.5-15秒","场景二",M,CTA(UPD,"军绿色"),"多色下单","It comes in six colors, go grab yours right here."),
],"芥末黄色","浅蓝色牛仔长裤","棕色徒步靴",ZUP)
os.makedirs("/tmp/out",exist_ok=True)
for n,x in ((533,A),(534,B),(535,C)): open(f"/tmp/out/{n}.txt","w",encoding="utf-8").write(lock_wear(x)+"\n"); print(n,len(x))
