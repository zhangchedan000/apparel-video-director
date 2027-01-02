# 四口袋双面加绒马甲（用户叫“五色的加绒马甲 / 工装马甲 / 两面穿的”）：重出 665–667（那三条认错款，写成了奶黄色长绒，用户 2027-01-02 15:40 截图指出）
# 674/675 一镜到底，676 分段硬切单场景；全程光面朝外；绒和光面同色写死；三条声音行一字不差；公用部分读 方案575-577.py
import os
HERE=os.path.dirname(os.path.abspath(__file__)); __file__=os.path.join(HERE,"方案674-676.py")
exec(open(os.path.join(HERE,"方案575-577.py"),encoding="utf-8").read().split('f="灰色摇粒绒"')[0])
def LT(f): return RT(f).replace("镜头右边","镜头左边")
def same(p,c):
    a=f"马甲两面全程都是{c}，和参考图一样不变形；"; assert p.count(a)==1
    return p.replace(a,f"马甲两面全程都是{c}，绒毛和光面是同一个{c}，和参考图一样不变形；马甲内里图只用来看绒毛和内袋的样子；").replace(f"绒面是一整片{c}摇粒绒，又软又厚，下摆两侧各一个拉链口袋。",f"绒面是一整片{c}摇粒绒，和光面同一个颜色，又软又厚，下摆两侧各一个拉链口袋。")
f="军绿色摇粒绒"
A=same(bd("方案674-雪后消防站红色消防车-一拉到底露绒开头-军绿色双面加绒马甲-15秒","军绿色","冬天晴朗的白天，雪后的小镇消防站外面，后面停着一辆红色消防车，旁边立着一个黄色消防栓，地上有残雪和车辙；",HOST,[
 row(1,M,"手持，轻轻晃",f"模特穿着长裤和靴子，马甲光面朝外，拉链拉在领口。{DOWN}；两片前襟松开，露出里面的{f}；{FACE}。视觉中心是露出来的绒","拉开露绒","Smooth on the outside, now unzip it and look inside"),
 row(2,"中景","手持，往前走近",f"{IN}。{RT(f)}；{FACE}","绒厚","that's thick fleece, same green, press it and it bounces"),
 row(3,"中景","手持，轻轻晃",f"{IN}。{LT(f)}；{FACE}","双面穿","this side too, and you can wear it fleece out"),
 row(4,M,"手持，往后退一步",f"{IN}。{PT}；{FACE}。视觉中心是光面上的口袋","四个外口袋","one, two, three, four zip pockets on the front"),
 row(5,"全身","手持，往后退两步",f"{IN}。{SIDE}；{TALK}。视觉中心是模特身上的马甲","手臂活动自如","leave it open, your arms move any way you want"),
 row(6,"全身","手持，轻轻晃",f"{IN}。{TALK}，{END}","下单","Two ways to wear it, grab this vest, link's below."),
],"黑色","深灰色牛仔长裤","棕色徒步靴","拉开以后马甲前面的拉链完全敞开，整条前拉链只有一个拉链头，停在下摆底端；","光面朝外，拉链一开始拉在领口","全程光面朝外"),"军绿色")
f="深蓝色摇粒绒"
B=same(bd("方案675-雪后小镇黄色校车-撑开露绒开头-深蓝色双面加绒马甲-15秒","深蓝色","冬天晴朗的白天，雪后的小镇街边，后面停着一辆黄色校车，旁边是一排红色和绿色的木房子，人行道上有残雪和脚印；",HOST,[
 row(1,M,"手持，轻轻晃",f"模特穿着长裤和靴子，{IN}。{OP(f)}；{FACE}。视觉中心是两边的{f}","双面穿","One vest, two ways to wear it, here's the fleece side"),
 row(2,"中景","手持，往前走近",f"{IN}。{RT(f)}；{FACE}","绒厚","it's thick, it's soft, and it's navy all the way"),
 row(3,M,"手持，往后退一步",f"{IN}。{PT}；{FACE}。视觉中心是光面上的口袋","四个外口袋","on the outside, you get one, two, three, four pockets"),
 row(4,M,"手持，轻轻晃",f"{UP}；{FACE}。视觉中心是立起来的立领","立领挡风","zip it to your chin, and the wind stays out"),
 row(5,"全身","手持，往后退两步",f"{INZ}。{SIDE}；{TALK}。视觉中心是模特身上的马甲","上身效果","wear it to work, then flip it for the weekend"),
 row(6,"全身","手持，轻轻晃",f"{INZ}。{TALK}，{END}","下单","Waiting on that cold bus stop? Get yours right here."),
],"墨绿色","黑色工装长裤","棕色工装靴",ZUP,"光面朝外，拉链一开始敞开","全程光面朝外"),"深蓝色")
f="黑色摇粒绒"; H=f"模特双手举着衣架上的军绿色款放在胸前，正面朝着镜头；{EYE}"
C=bd("方案676-唱片店-按绒特写开头-黑色双面加绒马甲-15秒","黑色","冬天的白天，唱片店里面，木板墙上整齐挂满红、黄、蓝、绿色的纯色唱片封套，旁边一排木头唱片架，木地板上有磨痕；",HOST,[
 sr(1,"0-2秒","特写，翻开的前襟",f"视觉中心是{f}。模特穿着长裤和靴子，{IN}，镜头左边那片前襟翻开着，翻开那一面朝着镜头；模特一只手手掌平平地按进{f}里，按下去陷进去，松手又鼓回来","绒厚","Black outside, black fleece inside, and it's this thick"),
 sr(2,"2-4秒",M,f"{IN}。{OP(f)}；{EYE}。视觉中心是两边的{f}","双面穿","both sides are fleece, so wear it inside out too"),
 sr(3,"4-6秒",M,f"{IN}。{H}。视觉中心是手里的军绿色款","多色","I'm in black, and here's the army green"),
 sr(4,"6-8秒",M,f"{IN}。{PT}；{EYE}。视觉中心是光面上的口袋","四个外口袋","one, two, three, four zip pockets"),
 sr(5,"8-10秒","中近景，头顶到腰",f"{UP}，马甲光面朝外；{EYE}。视觉中心是立起来的立领","立领挡风","zip it up and you're ready"),
 sr(6,"10-12秒","全身",f"{INZ}。{SIDE}；{EYE}。视觉中心是模特身上的马甲","上身效果","easy to throw on over a sweatshirt"),
 sr(7,"12-15秒",M,f"{INZ}。{H}，说完笑着点一下头，视频结束。视觉中心是手里的军绿色款","多色下单","More colors to choose from, tap below and get yours."),
],"酒红色","深蓝色牛仔长裤","黑色马丁靴",ZUP,"光面朝外，拉链一开始敞开","全程光面朝外",hard=True,extra="军绿色款只在模特手里的衣架上，拉链拉着；")
C=same(C,"黑色").replace("马甲两面全程都是黑色","模特身上的马甲两面全程都是黑色").replace("@=黑色马甲正面；","@=黑色马甲正面；@=军绿色马甲正面；")
X="，特写镜头里看不到脸，口播接着说不停"; assert X in C  # 三条声音行一字不差：这半句挪到约束
C=C.replace(X,"").replace("中间没有停顿；","中间没有停顿，特写镜头里看不到脸，口播接着说不停；",1)
os.makedirs("/tmp/out",exist_ok=True); vs=set()
for n,x in ((674,A),(675,B),(676,C)):
    x=lock_wear(x)
    if n==676: x=x.replace("| 序号 | 时间 | 场景 |","| 序号 | 时间 |").replace("秒 | 场景一 |","秒 |")
    assert "奶黄" not in x and "长绒" not in x
    vs.add(next(l for l in x.split("\n") if l.startswith("声音：")))
    open(f"/tmp/out/{n}.txt","w",encoding="utf-8").write(x+"\n"); print(n,len(x))
assert len(vs)==1,"三条声音行不一样"
