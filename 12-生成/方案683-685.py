# 米白拼藏蓝冲锋衣（新款首批）：683/684 一镜到底，685 分段硬切单场景（用户 2027-01-02 发）；三条声音行一字不差；公用部分读 方案512-514.py
import os, re
HERE=os.path.dirname(os.path.abspath(__file__)); __file__=os.path.join(HERE,"方案683-685.py")
exec(open(os.path.join(HERE,"方案512-514.py"),encoding="utf-8").read().split("A=build(")[0])
unverified("拉开 / 拉上袖子口袋、撕开粘紧魔术贴袖口、捏帽子调节扣、捏高立领（683–685）")
HOOD=action("戴帽子")
END="说完笑着点一下头的那一刻，视频结束。视觉中心是模特身上的外套"
Z="外套拉链拉在领口，帽子搭在背后"; ZH="外套拉链拉在领口，帽子戴着"
CUFF="模特用镜头左边那只手捏住另一只袖口的米白色搭扣，把魔术贴撕开，再拉紧粘回去"
def jk(t,scene,rows,top,pants,shoe,hood,pk,hard=False):
    cols="| 序号 | 时间 | 景别 | 画面动作 | 展示的卖点 | 口播原文 |" if hard else "| 序号 | 时间 | 景别 | 机位/运镜 | 画面动作 | 展示的卖点 | 口播原文 |"
    sc=["场景："+scene+LIGHT,CUT.replace("全片分段硬切，","全片分段硬切，都在同一个地方拍，")] if hard else ["场景："+scene+LIGHT+VC+CAM]
    pace="模特动作流畅利落，没有慢动作，一个镜头做完马上硬切下一个；口播从第一个字到最后一个字连着说，中间没有停顿，特写镜头里看不到脸，口播接着说不停；" if hard else FAST
    return "\n".join([t,TOP,"参考图：@=模特；@=米白拼藏蓝外套正面，严格按照参考图上衣服的细节生成"]+sc+[
    f"模特：就是模特参考图里的这个男人，长相不变。模特上身穿一件宽松的{top}长袖圆领卫衣，外面穿米白拼藏蓝连帽外套，拉链拉在领口，帽子搭在背后；下身穿{pants}，裤腿盖到脚踝，脚上穿{shoe}。",
    "产品：米白拼藏蓝连帽外套：哑光面料，主体米白色，胸口上方到两侧、小臂、下摆两个角是藏蓝色拼块；高立领连着帽子，帽子两边各一个黑色调节扣；前面一条米白色宽门襟盖住拉链，下摆一颗黑色按扣；镜头右边袖子上臂一个竖拉链口袋，外面一圈亮黄色，挂着黄色拉片；两侧腰部各一个竖拉链口袋，也挂着黄色拉片；袖口是黑色魔术贴加米白色搭扣；镜头右边小臂有黄色DO-THINK字样；长度到胯部；位置都和参考图一样。",
    "道具：无。",f"声音：{HOST}，音量适中，全片音量不变；{MIC}；美式英语口播，语速偏快，约1.3倍语速；全片只有模特一个人在说话；无背景音乐。","分镜脚本：",cols]+rows+[
    "约束：整体动作节奏是正常速度的1.1到1.2倍，"+pace+f"外套拉链全程拉在领口，宽门襟一直盖着拉链；{hood}；{pk}；全片只有模特一个人，长相不变；全片只有模特一个人在说话，所有台词都是模特说的；模特身上的外套全程是米白拼藏蓝，拼块的位置和参考图一样不变形；黄色袖子口袋整件只有一个，一直在镜头右边那只袖子的上臂；全片出现的字只有镜头右边小臂上的DO-THINK。"])
def kr(n,t,shot,act,sell,vo): return f"| {n} | {t} | {shot} | {act} | {sell} | {{{vo}}} |"
E_="模特眼睛看着镜头；"+FACE
A=jk("方案683-山间步道红色木桥-拉开黄色袖袋开头-米白拼藏蓝冲锋衣-15秒","晴朗的白天，山间步道，后面是一座红色木桥，旁边是绿色的松树，远处是青山，路上有碎石和落叶；",[
 row(1,"中景","手持，轻轻晃",f"模特穿着长裤和靴子，{Z}。模特把镜头右边那条手臂稍微往前转，上臂外侧朝着镜头，另一只手捏住袖子口袋的黄色拉片，把口袋拉链往下拉开；{FACE}。视觉中心是黄色袖子口袋","黄色袖袋","See this yellow zipper? It's a pocket, right on the sleeve"),
 row(2,"中景","手持，往前走近",f"{Z}。模特捏着黄色拉片，把袖子口袋的拉链往上拉好，用手掌在口袋上拍一下；{FACE}。视觉中心是拉好的袖子口袋","袖袋能拉上","zip it shut, and whatever's in there stays put"),
 row(3,M,"手持，往后退一步",f"{Z}。模特用食指依次点一下两侧腰部的两个拉链口袋，口袋拉链都拉着；{FACE}。视觉中心是腰部口袋的黄色拉片","腰部口袋","two more zip pockets down here, same bright yellow pulls"),
 row(4,"中景","手持，轻轻晃",f"{Z}。{CUFF}；{FACE}。视觉中心是袖口","魔术贴袖口","cuffs open and close, so you get the right fit"),
 row(5,"全身","手持，往后退两步",f"{Z}，双手垂在身体两侧。{SIDE}；{TALK}。视觉中心是模特身上的外套","拼色","and this color combo looks good from every angle"),
 row(6,"全身","手持，轻轻晃",f"{Z}。{TALK}，{END}","下单","Hitting the trail this weekend? Grab this one, link's below."),
],"酒红色","黑色工装长裤","棕色徒步靴","帽子一直搭在背后","腰部口袋的拉链一直拉着；袖子口袋拉上以后一直拉着")
B=jk("方案684-湖边码头彩色皮划艇-戴帽收紧开头-米白拼藏蓝冲锋衣-15秒","晴朗的白天，湖边码头，后面木架上整齐摆着一排红、黄、绿色的皮划艇，远处是湖水和青山，木栈道上有水印；",[
 row(1,M,"手持，轻轻晃",f"模特穿着长裤和靴子，{Z}。{HOOD}，再用两只手各捏住帽子一边的黑色调节扣拉紧，帽口收紧；{FACE}。视觉中心是戴好的帽子","帽子能收紧","Pull the hood on, tighten it here, and it stays put"),
 row(2,"中近景，头顶到胸口","手持，往前走近",f"{ZH}。模特用一只手的拇指食指捏住立起来的高立领的边，轻轻往上提一下，再松开；{FACE}。视觉中心是高立领","高立领","this collar's tall, so it covers your neck"),
 row(3,"中景","手持，轻轻晃",f"{ZH}。模特把镜头右边那条手臂稍微往前转，上臂外侧朝着镜头，另一只手的食指点一下黄色袖子口袋，口袋拉链拉着；{FACE}。视觉中心是黄色袖子口袋","黄色袖袋","there's a yellow zip pocket right up on the sleeve"),
 row(4,M,"手持，往后退一步",f"{ZH}。模特双手从两侧插进腰部的两个口袋里，停一下；{FACE}。视觉中心是腰部口袋","腰部口袋","and two more down here, just right for your hands"),
 row(5,"全身","手持，往后退两步",f"{ZH}，双手垂在身体两侧。{SIDE}；{TALK}。视觉中心是模特身上的外套","版型","easy fit, so you can paddle, hike, whatever you like"),
 row(6,"全身","手持，轻轻晃",f"{ZH}。{TALK}，{END}","下单","Want a jacket that stands out? Get yours right here."),
],"墨绿色","深灰色牛仔长裤","黑色徒步靴","帽子戴上以后一直戴着","腰部口袋的拉链从一开始就是拉开的，袖子口袋的拉链一直拉着")
C=jk("方案685-攀岩馆-魔术贴袖口特写开头-米白拼藏蓝冲锋衣-15秒","白天，攀岩馆里面，浅灰色攀岩墙上装满红、黄、蓝、绿色的岩点，墙边放着一卷橙色绳子，蓝色地垫上有几道脚印；",[
 kr(1,"0-2秒","特写，镜头右边的袖口",f"视觉中心是袖口。模特穿着长裤和靴子，{Z}。模特一只手捏住袖口的米白色搭扣，把魔术贴撕开，再拉紧粘回去","魔术贴袖口","Open the cuff, stick it down, nice and tight"),
 kr(2,"2-4秒","特写，袖子上臂",f"视觉中心是黄色袖子口袋。{Z}。镜头右边袖子上臂的竖拉链口袋在画面中间，外面一圈亮黄色，口袋拉链拉着，黄色拉片垂着；模特的手不碰袖子","黄色袖袋","love this yellow pocket on the sleeve"),
 kr(3,"4-5.5秒","特写，腰部口袋",f"视觉中心是腰部口袋。{Z}。镜头左边腰部的竖拉链口袋在画面中间，口袋拉链拉着，黄色拉片垂着；模特的手不碰口袋","腰部口袋","same yellow pulls down here"),
 kr(4,"5.5-8秒",M,f"{Z}。{HOOD}，再用两只手各捏住帽子一边的黑色调节扣拉紧；{E_}。视觉中心是戴好的帽子","帽子能收紧","hood goes up, and you can tighten both sides"),
 kr(5,"8-10秒","全身",f"{ZH}，模特正面站着，双手垂在身体两侧；{E_}。视觉中心是外套上的拼色","拼色","cream and navy, they look really clean together"),
 kr(6,"10-12秒","全身",f"{ZH}。{SIDE}；{E_}。视觉中心是模特身上的外套","上身效果","looks just as good from the side"),
 kr(7,"12-15秒",M,f"{ZH}。{E_}，{END}","下单","Ready for your next trip outside? Tap below and get yours."),
],"黑色","黑色工装长裤","棕色工装靴","帽子戴上以后一直戴着","袖子口袋和腰部口袋的拉链一直拉着",hard=True)
os.makedirs("/tmp/out",exist_ok=True); vs=set()
for n,x in ((683,A),(684,B),(685,C)):
    if n==685:
        x=x.replace("| 序号 | 时间 | 景别 |","| 序号 | 时间 | 场景 | 景别 |"); x=re.sub(r"(?m)^(\| \d+ \| [^|]+秒) \|",r"\1 | 场景一 |",x)
    x=lock_wear(x).replace("| 序号 | 时间 | 场景 |","| 序号 | 时间 |").replace("秒 | 场景一 |","秒 |")
    vs.add(next(l for l in x.split("\n") if l.startswith("声音：")))
    open(f"/tmp/out/{n}.txt","w",encoding="utf-8").write(x+"\n"); print(n,len(x))
assert len(vs)==1,"三条声音行不一样"
