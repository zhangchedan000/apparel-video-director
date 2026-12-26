# CLAW 毛里连帽外套：527/529 分段硬切+多色结尾，528 一镜到底（用户 12-25 发）；这款首次用“第一秒就是卖点”框架；灰色款首次
import os
HERE=os.path.dirname(os.path.abspath(__file__)); __file__=os.path.join(HERE,"方案527-529.py")
exec(open(os.path.join(HERE,"方案518-520.py"),encoding="utf-8").read().split('G="军绿色摇粒绒"')[0].replace("马甲","外套"))
FAST=fixed("快节奏"); CAM=fixed("运镜")
Rc=action("CLAW 翻前襟").replace("露出翻开那一面的条纹短绒毛和那条竖着的红色拉链暗袋","露出条纹短绒毛和红色暗袋").replace("另一只手四根手指按进暗袋旁边的短绒毛里","另一只手按进旁边的短绒毛里"); Lc=action("CLAW 翻左边前襟（未验证 12-10，照 CLAW 翻前襟镜像）"); HOOD=action("戴帽子")
DOWN=action("拉开外套（从胸口开始，按原表注意把“领口”换成“胸口”）"); UP=action("拉上外套").replace("[胸口 / 下巴]","胸口")
F="黑棕竖条短绒毛"; UPD="外套拉链拉在胸口，帽子搭在背后"
T=["0-2.5秒","2.5-5秒","5-7.5秒","7.5-10秒","10-12.5秒","12.5-15秒"]
def row(n,shot,cam,act,sell,vo): return f"| {n} | {T[n-1]} | {shot} | {cam} | {act} | {sell} | {{{vo}}} |"
def PROD(c): return f"产品：{c}连帽外套：哑光面料，胸口一个白色小Logo，位置和参考图一样，前面一条挡风门襟盖住拉链，拉链只有一个拉链头，高立领，帽子两边各一个黑色调节扣，两侧腰部各一条竖着的细拉链口袋，长度到胯部；两片前襟翻开那一面是一整片黑色和深棕色竖条纹交替的短绒毛，毛长一到两厘米，又密又软，有一层柔和的丝光；镜头右边那片前襟翻开那一面有一条竖着的红色拉链暗袋；后背那一面是米色小菱形暗纹布，下沿一条红白条纹织带。"
def build(t,c,k,scene,voice,rows,top,pants,shoe,zipc,start,hood,h=None):
    hard=h is not None
    refs=f"参考图：@=模特；@={k}外套正面；"+(f"@={h}外套正面；" if hard else "")+"@=外套内里，严格按照参考图上衣服的细节生成"
    v2="，特写镜头里看不到脸，口播接着说不停" if hard else ""
    cols="| 序号 | 时间 | 场景 | 景别 | 画面动作 | 展示的卖点 | 口播原文 |" if hard else "| 序号 | 时间 | 景别 | 机位/运镜 | 画面动作 | 展示的卖点 | 口播原文 |"
    pace="模特动作流畅利落，没有慢动作，一个镜头做完马上硬切下一个；口播从第一个字到最后一个字连着说，中间没有停顿；" if hard else FAST
    return "\n".join([t,TOP,refs]+(scene if hard else ["场景："+scene+LIGHT+VC+CAM])+[
    f"模特：就是模特参考图里的这个男人，长相不变。模特上身穿一件宽松的{top}长袖圆领卫衣，外面穿{k}款连帽外套，{start}，帽子搭在背后；下身穿{pants}，裤腿盖到脚踝，脚上穿{shoe}。",
    PROD(c),"道具：无。",
    f"声音：{voice}，音量适中，全片音量不变；{MIC}；美式英语口播，语速偏快，约1.3倍语速{v2}；全片只有模特一个人在说话；无背景音乐。",
    "分镜脚本：",cols]+rows+[
    "约束：整体动作节奏是正常速度的1.1到1.2倍，"+pace+zipc+f"领口两边的拉链顶端平平地收住；全片只有模特一个人，长相不变；全片只有模特一个人在说话，所有台词都是模特说的；模特身上的外套全程是{k}款，和参考图一样不变形；{hood}；红色暗袋在镜头右边那片前襟翻开那一面，拉链一直拉着；"+(f"{h}款只在模特手里的衣架上，拉链拉着；" if hard else "")+"全片出现的字只有外套胸口的Logo。"])
def PR(): return f"视觉中心是{F}。{O}，镜头左边那片前襟翻开着，翻开那一面朝着镜头；模特一只手四根手指按进{F}里，按下去陷进去，松手又鼓回来"
O="外套拉链敞开"
A=build("方案527-铲雪车旁-按绒毛特写开头-黑色毛里连帽外套-15秒","黑色","黑色",[
 "场景一：冬天晴朗的白天，路边停着一辆橙色铲雪车，旁边是铲好的雪堆，雪堆上插着一把蓝色雪铲，地上有车辙和脚印；"+LIGHT,
 "场景二：路边一座车库，黄色卷帘门关着，门边立着一排红色路锥；光同样从拍摄的人身后照过来。",CUT],"五十岁左右的美国男人，声音低沉有劲",[
 hrow(1,"0-2秒","场景一","特写，翻开的前襟",PR().replace("。外套拉链敞开","。模特穿着长裤和靴子，外套拉链敞开",1),"绒毛厚","Ever seen a lining this thick in a jacket"),
 hrow(2,"2-4.5秒","场景一",M,f"{O}。{Rc}；{FACE}。视觉中心是红色暗袋","暗袋","striped plush, plus a red hidden pocket"),
 hrow(3,"4.5-6.5秒","场景二",M,HOLD(O,"蓝色"),"多色","you can also get it in this navy"),
 hrow(4,"6.5-8.5秒","场景一","中近景，头顶到腰",f"{UP}；{FACE}。视觉中心是立起来的高领","高领挡风","zip it up, that tall collar blocks the wind"),
 hrow(5,"8.5-10秒","场景一","特写，腰部口袋",f"视觉中心是腰部口袋。{UPD}。镜头左边那个腰部口袋在画面中间，口袋拉链拉着，模特的手不碰口袋","拉链口袋","zip pockets on both sides"),
 hrow(6,"10-12秒","场景一","全身",FULL(UPD),"上身效果","clean on the outside, and warm all day long"),
 hrow(7,"12-15秒","场景二",M,CTA(UPD,"蓝色"),"多色下单","Black, navy or gray, tap below and pick yours before the next storm."),
],"墨绿色","深蓝色牛仔长裤","棕色工装靴",ZUP,"拉链敞开","帽子一直搭在背后",h="蓝色")
B=build("方案528-有轨电车站台-一拉到底露绒毛开头-蓝色毛里连帽外套-15秒","藏蓝色","蓝色",
 "冬天晴朗的白天，街边的有轨电车站台，后面停着一辆红色有轨电车，旁边一张绿色长椅，站台地面有残雪和脚印；","四十岁左右的美国男人，声音爽朗",[
 row(1,M,"手持，轻轻晃",f"模特穿着长裤和靴子，外套拉链拉在胸口。{DOWN}；两片前襟松开，露出{F}；{FACE}。视觉中心是露出来的绒毛","拉开露绒毛","Looks like a simple navy jacket, right? Look what's inside"),
 row(2,"中景","手持，往前走近",f"{O}。{Rc}；{FACE}","暗袋","thick striped plush, plus a red hidden pocket"),
 row(3,"中景","手持，轻轻晃",f"{O}。{Lc}；{FACE}","两边都有绒毛","this side is just as soft, press it and it bounces right back"),
 row(4,M,"手持，往后退一步",f"{O}。{HOOD}；{FACE}。视觉中心是戴好的帽子","帽子","hood goes up when the wind hits"),
 row(5,"全身","手持，往后退两步",f"{O}，帽子戴着。模特往镜头左边侧过身，再转回正面；{TALK}。视觉中心是模特身上的外套","版型","and it's not bulky at all when you move"),
 row(6,"全身","手持，轻轻晃",f"{O}，帽子戴着。{TALK}，说完笑着点一下头的那一刻，视频结束。视觉中心是模特身上的外套","下单","No more freezing at the stop, grab this jacket below."),
],"芥末黄色","黑色工装长裤","黑色马丁靴",ZDN,"拉链拉在胸口","帽子戴上以后一直戴着")
C=build("方案529-集装箱堆场-红色暗袋特写开头-灰色毛里连帽外套-15秒","灰色","灰色",[
 "场景一：冬天晴朗的白天，集装箱堆场，后面整齐码着红色、蓝色、黄色的集装箱，水泥地上有水印和轮胎印；"+LIGHT,
 "场景二：同一个堆场，一面绿色集装箱前，旁边停着一辆黄色叉车；光同样从拍摄的人身后照过来。",CUT],"三十五岁左右的美国男人，声音爽快有劲",[
 hrow(1,"0-2秒","场景一","特写，翻开的前襟",f"视觉中心是红色暗袋。模特穿着长裤和靴子，{O}，镜头右边那片前襟翻开着，翻开那一面朝着镜头；模特一只手的食指指着这条红色拉链暗袋，红色暗袋的拉链拉着，拉链头在最上面，周围是{F}","隐藏暗袋","See this red zipper? That's a hidden pocket"),
 hrow(2,"2-3.5秒","场景一","特写，翻开的前襟",PR(),"绒毛厚","and all this is thick warm plush"),
 hrow(3,"3.5-5.5秒","场景二",M,HOLD(O,"黑色"),"多色","I'm in gray, this one's black"),
 hrow(4,"5.5-7秒","场景一","特写，胸口",f"视觉中心是白色Logo。{O}。胸口的白色Logo在画面中间，周围灰色哑光面料的纹理清楚","Logo和面料","smooth matte shell, small logo"),
 hrow(5,"7-9.5秒","场景一","中近景，头顶到腰",f"{UP}；{FACE}。视觉中心是立起来的高领","高领挡风","zip it up and the collar keeps your neck warm"),
 hrow(6,"9.5-12秒","场景一","全身",FULL(UPD),"上身效果","sits right at the hip, so it's easy to move in all day"),
 hrow(7,"12-15秒","场景二",M,CTA(UPD,"黑色"),"多色下单","Three colors, one seriously warm jacket, get yours right here."),
],"藏蓝色","浅蓝色牛仔长裤","棕色徒步靴",ZUP,"拉链敞开","帽子一直搭在背后",h="黑色")
os.makedirs("/tmp/out",exist_ok=True)
for n,x in ((527,A),(528,B),(529,C)): open(f"/tmp/out/{n}.txt","w",encoding="utf-8").write(lock_wear(x)+"\n"); print(n,len(x))
