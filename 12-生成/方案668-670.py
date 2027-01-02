# CLAW 毛里连帽外套：668/669 一镜到底，670 分段硬切单场景（用户 2027-01-02 发）；红色暗袋只在镜头右边那片（用户 15:30）；三条声音行一字不差；公用部分读 方案605-607.py
import os
HERE=os.path.dirname(os.path.abspath(__file__)); __file__=os.path.join(HERE,"方案668-670.py")
exec(open(os.path.join(HERE,"方案605-607.py"),encoding="utf-8").read().split('A=build("方案605')[0])
import importlib.util
_sp=importlib.util.spec_from_file_location("pj",os.path.join(HERE,"拼提示词.py")); _m=importlib.util.module_from_spec(_sp); _sp.loader.exec_module(_m); one_red_pocket=_m.one_red_pocket
FULLSIDE="这一片从上到下都是完整的短绒毛"
OP=f"模特双手各捏住一片前襟的边缘，同时往两边撑开一个手掌宽，露出{F}；镜头右边那片上有红色暗袋，红色暗袋的拉链拉着，拉链头在最上面；镜头左边那片是完整的短绒毛"
A=build("方案668-雪后消防站红色消防车-撑开露绒毛开头-蓝色毛里连帽外套-15秒","藏蓝色","蓝色","冬天晴朗的白天，雪后的小镇消防站外面，后面停着一辆红色消防车，旁边立着一个黄色消防栓，地上有残雪和车辙；",HOST,[
 row(1,M,"手持，轻轻晃",f"模特穿着长裤和靴子，{O}。{OP}；{FACE}。视觉中心是{F}","绒毛厚","Open this up, that's thick striped plush on both sides"),
 row(2,"中景","手持，往前走近",f"{O}。{Rc}；{FACE}","暗袋","and on this side only, a hidden red zip pocket"),
 row(3,M,"手持，往后退一步",f"{O}。{HOOD}；{FACE}。视觉中心是戴好的帽子","帽子","hood goes up quick when the wind starts blowing"),
 row(4,M,"手持，轻轻晃",f"{O}，帽子戴着。{PK}","拉链口袋","two more zip pockets outside, so your hands stay free"),
 row(5,"全身","手持，往后退两步",f"{O}，帽子戴着。{SIDE}；{TALK}。视觉中心是模特身上的外套","版型","clean look, and you can still move around easy"),
 row(6,"全身","手持，轻轻晃",f"{O}，帽子戴着。{TALK}，{END}","下单","Got a cold shift coming? Grab this jacket, link's below."),
],"酒红色","黑色工装长裤","棕色工装靴","外套前面的拉链全程完全敞开，整条前拉链只有一个拉链头，停在下摆底端；","拉链敞开","帽子戴上以后一直戴着").replace("帽子搭在背后；下身","帽子一开始搭在背后；下身")
B=build("方案669-雪后小镇黄色校车-红色暗袋开头-黑色毛里连帽外套-15秒","黑色","黑色","冬天晴朗的白天，雪后的小镇街边，后面停着一辆黄色校车，旁边是一排红色和蓝色的木房子，人行道上有残雪和脚印；",HOST,[
 row(1,"中景","手持，轻轻晃",f"模特穿着长裤和靴子，{O}。{Rc}；{FACE}。视觉中心是红色暗袋","暗袋","Check this out, a red zip pocket hidden inside the jacket"),
 row(2,"中景","手持，往前走近",f"{O}。{Lc}；{FULLSIDE}；{FACE}","绒毛厚","and this side is all plush, push your fingers in"),
 row(3,M,"手持，往后退一步",f"{UP}；{FACE}。视觉中心是立起来的高领","高领挡风","zip it up, and the high collar blocks the wind"),
 row(4,M,"手持，轻轻晃",f"{UPD}。{PK}","拉链口袋","zip pockets outside too, one left and one right"),
 row(5,"全身","手持，往后退两步",f"{UPD}。{SIDE}；{TALK}。视觉中心是模特身上的外套","百搭","wear it with jeans, it looks good all week long"),
 row(6,"全身","手持，轻轻晃",f"{UPD}。{TALK}，{END}","下单","Waiting out in the cold? Get yours right here."),
],"墨绿色","深灰色牛仔长裤","棕色徒步靴",ZUP,"拉链一开始敞开","帽子一直搭在背后")
S="场景一"
C=build("方案670-唱片店-按绒毛特写开头-灰色毛里连帽外套-15秒","灰色","灰色",[
 "场景一：冬天的白天，唱片店里面，木板墙上整齐挂满红、黄、绿、橙色的纯色唱片封套，旁边一排木头唱片架，木地板上有磨痕；"+LIGHT,CUT.replace("全片分段硬切，","全片分段硬切，都在同一个地方拍，")],HOST,[
 hrow(1,"0-2秒",S,"特写，翻开的前襟",PR().replace("。外套拉链敞开","。模特穿着长裤和靴子，外套拉链敞开",1)+"；"+FULLSIDE,"绒毛厚","Look at this plush, my fingers sink all the way"),
 hrow(2,"2-4秒",S,"特写，翻开的前襟",f"视觉中心是红色暗袋。{O}，镜头右边那片前襟翻开着，翻开那一面朝着镜头；模特一只手的食指指着这条红色拉链暗袋，红色暗袋的拉链拉着，拉链头在最上面，周围是{F}","隐藏暗袋","and one red pocket, hidden on this side"),
 hrow(3,"4-6秒",S,M,HOLD(O,"蓝色"),"多色","I'm in gray, and here's the navy"),
 hrow(4,"6-7.5秒",S,"特写，胸口",f"视觉中心是白色Logo。{O}。胸口的白色Logo在画面中间，周围灰色哑光面料的纹理清楚","Logo和面料","small white logo, smooth matte fabric"),
 hrow(5,"7.5-9.5秒",S,"中近景，头顶到腰",f"{UP}；{FACE}。视觉中心是立起来的高领","高领挡风","zip it up, and your neck's covered"),
 hrow(6,"9.5-12秒",S,"全身",f"{UPD}。{SIDE}；{TALK}。视觉中心是模特身上的外套","版型","simple enough for work, or a night out"),
 hrow(7,"12-15秒",S,M,CTA(UPD,"蓝色"),"多色下单","Black, navy or gray, tap below and pick your favorite."),
],"藏蓝色","深蓝色牛仔长裤","黑色马丁靴",ZUP,"拉链一开始敞开","帽子一直搭在背后",h="蓝色")
X="，特写镜头里看不到脸，口播接着说不停"; assert X in C  # 三条声音行一字不差：这半句挪到约束
C=C.replace(X,"").replace("中间没有停顿；","中间没有停顿，特写镜头里看不到脸，口播接着说不停；",1)
BK="；后背那一面是米色小菱形暗纹布，下沿一条红白条纹织带。"; assert BK in C; C=C.replace(BK,"。")  # 670 拍不到后背，删掉省字数
def single(p): return p.replace("场景一：","场景：").replace("| 序号 | 时间 | 场景 |","| 序号 | 时间 |").replace("秒 | 场景一 |","秒 |")
os.makedirs("/tmp/out",exist_ok=True); vs=set()
for n,x in ((668,A),(669,B),(670,C)):
    x=x.replace(TALK,"模特眼睛看着镜头；"+FACE) if n==670 else x
    x=one_red_pocket(lock_wear(x)); x=single(x) if n==670 else x
    vs.add(next(l for l in x.split("\n") if l.startswith("声音：")))
    open(f"/tmp/out/{n}.txt","w",encoding="utf-8").write(x+"\n"); print(n,len(x))
assert len(vs)==1,"三条声音行不一样"
