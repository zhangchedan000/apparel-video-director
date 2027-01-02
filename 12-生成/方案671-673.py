# 五色长绒内里马甲，全穿咖啡色：671/672 一镜到底，673 分段硬切单场景（用户 2027-01-02 发，“还有其他的颜色”→结尾都提其他颜色，不提红色）；三条声音行一字不差；公用部分读 方案629-631.py
import os
HERE=os.path.dirname(os.path.abspath(__file__)); __file__=os.path.join(HERE,"方案671-673.py")
_s=open(os.path.join(HERE,"方案629-631.py"),encoding="utf-8").read()
exec(_s.split('A=color(build(')[0]); exec(_s[_s.index('S="场景一"; E='):_s.index("HB=f")])
A=color(build("方案671-雪后锯木厂黄色叉车-翻前襟按绒开头-咖啡色长绒马甲-15秒","冬天晴朗的白天，雪后的锯木厂，后面停着一辆黄色叉车，旁边整齐码着木板和红色油桶，地上有残雪、木屑和车辙；",HOST,[
 row(1,"中景","手持，轻轻晃",f"模特穿着长裤和靴子，{O}。{R}；{FACE}。视觉中心是{F}","绒厚","Push your hand in here, that's how thick this fleece is"),
 row(2,"中景","手持，轻轻晃",f"{O}。{L}；{FACE}","两边都有绒","same on the other side, long, soft, and fluffy"),
 row(3,M,"手持，往后退一步",f"{UP}；{FACE}。视觉中心是立起来的立领","立领挡风","zip it up, and your neck's covered too"),
 row(4,M,"手持，轻轻晃",f"{UPD}。{PT}；{FACE}。视觉中心是口袋上的橙色拉绳","橙色拉绳口袋","orange pulls, so you can grab them with gloves on"),
 row(5,"全身","手持，往后退两步",FULLT,"手臂活动自如","no sleeves, so lifting and carrying is easy"),
 row(6,"全身","手持，轻轻晃",f"{UPD}。{TALK}，{END}","还有其他颜色","It comes in other colors too, grab yours, link's below."),
],"藏蓝色","黑色工装长裤","棕色工装靴",ZUP),"咖啡色")
B=color(build("方案672-雪后公园冰淇淋车-一拉到底露绒开头-咖啡色长绒马甲-15秒","冬天晴朗的白天，雪后的公园路边，后面停着一辆红白色冰淇淋车，旁边一张蓝色长椅，地上有残雪和脚印；",HOST,[
 row(1,M,"手持，轻轻晃",f"模特穿着长裤和靴子，马甲拉链拉在领口。{DOWN}；两片前襟松开，露出里面的{F}；{FACE}。视觉中心是露出来的绒","拉开露绒","Simple brown vest, right? Now look what's inside"),
 row(2,M,"手持，往前走近",f"{O}。{OPEN}；{FACE}。视觉中心是两边的绒","整片加绒","long fluffy fleece, all the way across both sides"),
 row(3,"中景","手持，轻轻晃",f"{O}。{R}；{FACE}","绒厚","go ahead and press it, it springs right back"),
 row(4,M,"手持，往后退一步",f"{O}。{PT}；{FACE}。视觉中心是口袋上的橙色拉绳","橙色拉绳口袋","two zip pockets for your stuff, with bright orange pulls"),
 row(5,"全身","手持，往后退两步",f"{O}。{SIDE}；{TALK}。视觉中心是模特身上的马甲","上身效果","throw it over a sweatshirt, and you're ready to go"),
 row(6,"全身","手持，轻轻晃",f"{O}。{TALK}，{END}","还有其他颜色","Not into brown? It comes in other colors, link's below."),
],"墨绿色","深灰色牛仔长裤","黑色马丁靴",ZDN,start="拉链一开始拉在领口"),"咖啡色")
HB=f"模特双手举着衣架上的军绿色款放在胸前，正面朝着镜头；{E}"
C=color(build("方案673-乐器店-手举马甲露内里开头-咖啡色长绒马甲-15秒",[
 "场景一：冬天的白天，乐器店里面，木板墙上整齐挂满红、黄、绿、蓝色的吉他，旁边一张木凳，木地板上有磨痕；"+LIGHT,
 "镜头：全片分段硬切，都在同一个地方拍，每个镜头机位固定、平视，不推不拉，像真人拿着相机拍的，带一点自然的手持感；每个镜头只展示一件事；"+VC],HOST,[
 kr(1,"0-2.5秒",M,f"模特穿着长裤和靴子，上身只穿卫衣。模特双手举着衣架上的咖啡色马甲放在胸前，这件的前襟敞开，翻开那一面朝着镜头，露出一整片{F}；{E}。视觉中心是手里马甲的绒","整片内里","This is the inside of the vest, all long fleece"),
 kr(2,"2.5-4.5秒",M,f"咖啡色马甲已经穿在身上，{O}。{OPEN}；{FACE}。视觉中心是两边的绒","整片加绒","put it on, and it's thick on both sides"),
 kr(3,"4.5-6秒","特写，翻开的前襟",f"视觉中心是{F}。{O}，镜头左边那片前襟翻开着，翻开那一面朝着镜头；模特一只手手掌平平地按进{F}里，按下去陷进去，松手又鼓回来","绒厚","press it, it's so soft and thick"),
 kr(4,"6-7.5秒","特写，腰部到下摆",f"视觉中心是橙色拉绳。{O}；镜头左边下摆的斜拉链口袋在画面中间，口袋拉链拉着，橙色拉绳垂在外面；模特的手不碰口袋","橙色拉绳口袋","orange pulls on both pockets"),
 kr(5,"7.5-9.5秒","中近景，头顶到腰",f"{UP}；{FACE}。视觉中心是立起来的立领","立领挡风","zip it up, wind stays out"),
 kr(6,"9.5-12秒","全身",FULLT.replace(TALK,E),"上身效果","easy to wear with jeans, boots, anything really"),
 kr(7,"12-15秒",M,f"{UPD}。{HB}，说完笑着点一下头，视频结束。视觉中心是手里的军绿色款","还有其他颜色","I've got the brown, here's the green, pick your color below."),
],"黑色","深蓝色牛仔长裤","棕色徒步靴",ZUP,hard=True),"咖啡色","军绿色")
for a,b in (("外面穿咖啡色马甲","从第二个镜头开始外面穿咖啡色马甲"),("军绿色款只在模特手里的衣架上，拉链拉着；","第一个镜头手里举的就是这件咖啡色马甲，后面一直穿在身上；军绿色款只在最后一个镜头出现，在模特手里的衣架上，拉链拉着；")):
    assert C.count(a)==1,a; C=C.replace(a,b)
X="，特写镜头里看不到脸，口播接着说不停"; assert X in C  # 三条声音行一字不差：这半句挪到约束
C=C.replace(X,"").replace("中间没有停顿；","中间没有停顿，特写镜头里看不到脸，口播接着说不停；",1)
def single(p): return p.replace("场景一：","场景：").replace("| 序号 | 时间 | 场景 |","| 序号 | 时间 |").replace("秒 | 场景一 |","秒 |")
os.makedirs("/tmp/out",exist_ok=True); vs=set()
for n,x in ((671,A),(672,B),(673,C)):
    x=lock_wear(x); x=single(x) if n==673 else x
    vs.add(next(l for l in x.split("\n") if l.startswith("声音：")))
    open(f"/tmp/out/{n}.txt","w",encoding="utf-8").write(x+"\n"); print(n,len(x))
assert len(vs)==1,"三条声音行不一样"
