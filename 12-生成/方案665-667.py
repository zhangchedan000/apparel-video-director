# 五色长绒内里马甲：665/666 一镜到底，667 分段硬切单场景（用户 2027-01-02 发，继续不用红色）；三条声音行一字不差；公用部分读 方案629-631.py
import os
HERE=os.path.dirname(os.path.abspath(__file__)); __file__=os.path.join(HERE,"方案665-667.py")
_s=open(os.path.join(HERE,"方案629-631.py"),encoding="utf-8").read()
exec(_s.split('A=color(build(')[0]); exec(_s[_s.index('S="场景一"; E='):_s.index("HB=f")])
def tag(p): return p.replace("一块纯黑色方标","一块方标，颜色和参考图一样").replace("腰部方标是纯黑色","腰部方标和参考图一样")
A=color(build("方案665-雪后消防站红色消防车-一拉到底露绒开头-军绿色长绒马甲-15秒","冬天晴朗的白天，雪后的小镇消防站外面，后面停着一辆红色消防车，旁边立着一个黄色消防栓，地上有残雪和车辙；",HOST,[
 row(1,M,"手持，轻轻晃",f"模特穿着长裤和靴子，马甲拉链拉在领口。{DOWN}；两片前襟松开，露出里面的{F}；{FACE}。视觉中心是露出来的绒","拉开露绒","From the outside it's just a vest, now unzip it"),
 row(2,"中景","手持，往前走近",f"{O}。{R}；{FACE}","绒厚","there it is, long fluffy fleece you can really press"),
 row(3,"中景","手持，轻轻晃",f"{O}。{L}；{FACE}","两边都有绒","same on this side, soft all the way down"),
 row(4,M,"手持，往后退一步",f"{O}。{PT}；{FACE}。视觉中心是口袋上的橙色拉绳","橙色拉绳口袋","zip pockets on both sides, just grab the orange pulls"),
 row(5,"全身","手持，往后退两步",f"{O}。{SIDE}；{TALK}。视觉中心是模特身上的马甲","手臂活动自如","leave it open, and your arms still move easy"),
 row(6,"全身","手持，轻轻晃",f"{O}。{TALK}，{END}","下单","Always out in the cold? Grab this vest, link's below."),
],"黑色","深灰色牛仔长裤","棕色徒步靴",ZDN,start="拉链一开始拉在领口"),"军绿色")
B=tag(color(build("方案666-雪后滑雪缆车站-撑开前襟开头-深蓝色长绒马甲-15秒","冬天晴朗的白天，雪后的滑雪场，后面是一座红色缆车站，旁边立着一排蓝色和黄色的滑雪板，雪地上有靴印；",HOST,[
 row(1,M,"手持，轻轻晃",f"模特穿着长裤和靴子，{O}。{OPEN}；{FACE}。视觉中心是两边的绒","整片加绒","Look at both sides, all of this is thick fleece"),
 row(2,"中景","手持，往前走近",f"{O}。{R}；{FACE}","绒厚","push your hand in, and it just disappears in there"),
 row(3,M,"手持，往后退一步",f"{O}。{PT}；{FACE}。视觉中心是口袋上的橙色拉绳","橙色拉绳口袋","orange pulls on the pockets, so they're easy to spot"),
 row(4,M,"手持，轻轻晃",f"{UP}；{FACE}。视觉中心是立起来的立领","立领挡风","zip it all the way up, and your neck's covered"),
 row(5,"全身","手持，往后退两步",FULLT,"上身效果","no sleeves in the way, wear it over any sweatshirt"),
 row(6,"全身","手持，轻轻晃",f"{UPD}。{TALK}，{END}","下单","Hitting the slopes this weekend? Get yours right here."),
],"墨绿色","黑色工装长裤","棕色工装靴",ZUP),"深蓝色"))
HB=f"模特双手举着衣架上的军绿色款放在胸前，正面朝着镜头；{E}"
C=tag(color(build("方案667-汽修店-按绒特写开头-黑色长绒马甲-15秒",[
 "场景一：冬天的白天，汽修店里面，墙上整齐挂满红、黄、蓝色手柄的工具，旁边一个红色工具柜，水泥地上有几道轮胎印；"+LIGHT,
 "镜头：全片分段硬切，都在同一个地方拍，每个镜头机位固定、平视，不推不拉，像真人拿着相机拍的，带一点自然的手持感；每个镜头只展示一件事；"+VC],HOST,[
 kr(1,"0-2秒","特写，翻开的前襟",f"视觉中心是{F}。模特穿着长裤和靴子，{O}，镜头左边那片前襟翻开着，翻开那一面朝着镜头；模特一只手手掌平平地按进{F}里，按下去陷进去，松手又鼓回来","绒厚","Watch this fleece, press it and it pops back"),
 kr(2,"2-4秒",M,f"{O}。{OPEN}；{FACE}。视觉中心是两边的绒","整片加绒","open it up, and it's all the way across"),
 kr(3,"4-6秒",M,f"{O}。{HB}。视觉中心是手里的军绿色款","多色","I'm wearing black, and here's the army green"),
 kr(4,"6-7.5秒","特写，腰部到下摆",f"视觉中心是橙色拉绳。{O}；镜头左边下摆的斜拉链口袋在画面中间，口袋拉链拉着，橙色拉绳垂在外面；模特的手不碰口袋","橙色拉绳口袋","orange pulls on the zip pockets"),
 kr(5,"7.5-9.5秒","中近景，头顶到腰",f"{UP}；{FACE}。视觉中心是立起来的立领","立领挡风","zip it up, no cold air gets in"),
 kr(6,"9.5-12秒","全身",FULLT.replace(TALK,E),"上身效果","works in the shop, works on the weekend"),
 kr(7,"12-15秒",M,f"{UPD}。{HB}，说完笑着点一下头，视频结束。视觉中心是手里的军绿色款","多色下单","More colors to choose from, tap below and get yours."),
],"酒红色","深蓝色牛仔长裤","黑色马丁靴",ZUP,hard=True),"黑色","军绿色"))
X="，特写镜头里看不到脸，口播接着说不停"; assert X in C  # 三条声音行一字不差：这半句挪到约束
C=C.replace(X,"").replace("中间没有停顿；","中间没有停顿，特写镜头里看不到脸，口播接着说不停；",1)
def single(p): return p.replace("场景一：","场景：").replace("| 序号 | 时间 | 场景 |","| 序号 | 时间 |").replace("秒 | 场景一 |","秒 |")
os.makedirs("/tmp/out",exist_ok=True); vs=set()
for n,x in ((665,A),(666,B),(667,C)):
    x=lock_wear(x); x=single(x) if n==667 else x
    vs.add(next(l for l in x.split("\n") if l.startswith("声音：")))
    open(f"/tmp/out/{n}.txt","w",encoding="utf-8").write(x+"\n"); print(n,len(x))
assert len(vs)==1,"三条声音行不一样"
