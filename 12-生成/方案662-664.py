# 毛绒连帽外套（新款首批，毛绒在外面）：662/663 一镜到底，664 分段硬切单场景（用户 2027-01-02 发）；三条声音行一字不差；公用部分读 方案512-514.py
import os, re
HERE=os.path.dirname(os.path.abspath(__file__)); __file__=os.path.join(HERE,"方案662-664.py")
exec(open(os.path.join(HERE,"方案512-514.py"),encoding="utf-8").read().split("A=build(")[0])
unverified("按外面的毛绒、手插毛绒大口袋、捏棕色拉片拉上、摸帽子的绒（662–664）")
HOOD=action("戴帽子"); W="深灰色长毛绒"
END="说完笑着点一下头的那一刻，视频结束。视觉中心是模特身上的外套"
Z0="外套拉链拉在胸口，帽子搭在背后"; Z="外套拉链拉在领口，帽子搭在背后"; ZH="外套拉链拉在领口，帽子戴着"
HAND="模特双手从两侧插进腰部前面的两个毛绒大口袋里，停一下"
def jk(t,scene,rows,top,pants,shoe,start,zipc,hard=False):
    cols="| 序号 | 时间 | 景别 | 画面动作 | 展示的卖点 | 口播原文 |" if hard else "| 序号 | 时间 | 景别 | 机位/运镜 | 画面动作 | 展示的卖点 | 口播原文 |"
    sc=["场景："+scene+LIGHT,CUT.replace("全片分段硬切，","全片分段硬切，都在同一个地方拍，")] if hard else ["场景："+scene+LIGHT+VC+CAM]
    pace="模特动作流畅利落，没有慢动作，一个镜头做完马上硬切下一个；口播从第一个字到最后一个字连着说，中间没有停顿，特写镜头里看不到脸，口播接着说不停；" if hard else FAST
    return "\n".join([t,TOP,"参考图：@=模特；@=深灰色外套正面，严格按照参考图上衣服的细节生成"]+sc+[
    f"模特：就是模特参考图里的这个男人，长相不变。模特上身穿一件宽松的{top}长袖圆领卫衣，外面穿深灰色款连帽外套，{start}，帽子搭在背后；下身穿{pants}，裤腿盖到脚踝，脚上穿{shoe}。",
    f"产品：深灰色毛绒连帽外套：整件外面都是{W}，一道道竖着的绒条，蓬松有厚度，又密又软；帽子里外都是同样的毛绒；前面一条黑色拉链，拉链只有一个银色拉链头，挂着一条棕色皮拉片；镜头右边胸口一条竖拉链口袋，也挂着棕色皮拉片；腰部前面左右各一个毛绒大口袋，手从两侧伸进去；袖口和下摆是同样的毛绒；长度到胯部；位置都和参考图一样。",
    "道具：无。",f"声音：{HOST}，音量适中，全片音量不变；{MIC}；美式英语口播，语速偏快，约1.3倍语速；全片只有模特一个人在说话；无背景音乐。","分镜脚本：",cols]+rows+[
    "约束：整体动作节奏是正常速度的1.1到1.2倍，"+pace+f"{zipc}；帽子戴上以后一直戴着；胸口口袋的拉链一直拉着；全片只有模特一个人，长相不变；全片只有模特一个人在说话，所有台词都是模特说的；模特身上的外套全程是深灰色，和参考图一样不变形；毛绒的长短和绒条从头到尾一样；全片出现的字只有棕色皮拉片上的小字。"])
def kr(n,t,shot,act,sell,vo): return f"| {n} | {t} | {shot} | {act} | {sell} | {{{vo}}} |"
E_="模特眼睛看着镜头；"+FACE
A=jk("方案662-雪后林间红色小木屋-手按毛绒开头-深灰色毛绒连帽外套-15秒","冬天晴朗的白天，雪后的林间，后面是一座红色小木屋，旁边整齐码着木柴，一把蓝色雪铲插在雪堆里，雪地上有脚印；",[
 row(1,"中景","手持，轻轻晃",f"模特穿着长裤和靴子，{Z0}。模特一只手手掌平平地按进镜头左边胸口的{W}里，抓两下，松手以后毛绒鼓回来；{FACE}。视觉中心是胸口的毛绒","绒厚","Look how thick this is, my hand sinks right in"),
 row(2,M,"手持，轻轻晃",f"{Z0}。{HAND}；{FACE}。视觉中心是前面的大口袋","大口袋","and these front pockets are huge, both hands fit easy"),
 row(3,"中近景，头顶到腰","手持，往前走近",f"帽子搭在背后，模特用镜头左边那只手捏住棕色皮拉片，把拉链从胸口往上拉到领口；{FACE}。视觉中心是棕色皮拉片","棕色皮拉片","grab this brown tab, and zip it right up"),
 row(4,M,"手持，往后退一步",f"{Z}。{HOOD}；{FACE}。视觉中心是戴好的帽子","毛绒帽子","the hood's the same fluffy stuff, all the way around"),
 row(5,"全身","手持，往后退两步",f"{ZH}。{SIDE}；{TALK}。视觉中心是模特身上的外套","上身效果","it's like wearing a blanket, but it still looks good"),
 row(6,"全身","手持，轻轻晃",f"{ZH}。{TALK}，{END}","下单","Staying at the cabin? Grab this one, link's below."),
],"酒红色","深蓝色牛仔长裤","棕色工装靴","拉链一开始拉在胸口","外套拉链一开始拉在胸口，往上拉好以后一直拉在领口")
B=jk("方案663-雪后森林公园黄色越野车-戴毛绒帽子开头-深灰色毛绒连帽外套-15秒","冬天晴朗的白天，雪后的森林公园，后面停着一辆黄色越野车，旁边一张红色野餐桌，雪地上有车辙和脚印；",[
 row(1,M,"手持，轻轻晃",f"模特穿着长裤和靴子，{Z}。{HOOD}，毛绒帽口围住脸的四周；{FACE}。视觉中心是戴好的毛绒帽子","毛绒帽子","Put this hood on, and it's fluffy all around your head"),
 row(2,"中近景，头顶到胸口","手持，往前走近",f"{ZH}。模特双手手掌贴在帽子两侧的毛绒上，按两下；{FACE}。视觉中心是帽子上的毛绒","绒软","touch it, it's so soft you won't take it off"),
 row(3,"中近景，头顶到腰","手持，轻轻晃",f"{ZH}。模特用食指点一下镜头右边胸口的竖拉链口袋，口袋拉链拉着，棕色皮拉片垂在外面；{FACE}。视觉中心是胸口口袋","胸口拉链口袋","there's a zip pocket up here for your keys"),
 row(4,M,"手持，往后退一步",f"{ZH}。{HAND}；{FACE}。视觉中心是前面的大口袋","大口袋","and two big ones down here for your hands"),
 row(5,"全身","手持，往后退两步",f"{ZH}，双手垂在身体两侧。{SIDE}；{TALK}。视觉中心是模特身上的外套","宽松版型","roomy fit, so a sweatshirt goes right under it"),
 row(6,"全身","手持，轻轻晃",f"{ZH}。{TALK}，{END}","下单","Cold day out in the woods? Get yours right here."),
],"芥末黄色","黑色工装长裤","棕色徒步靴","拉链拉在领口","外套拉链全程拉在领口")
C=jk("方案664-毛线店-按绒条特写开头-深灰色毛绒连帽外套-15秒","冬天的白天，毛线店里面，木架上整齐摆满红、黄、蓝、绿、橙色的毛线团，旁边一张木凳，木地板上有磨痕；",[
 kr(1,"0-2秒","特写，胸口",f"视觉中心是竖着的绒条。模特穿着长裤和运动鞋，{Z}；镜头左边胸口的{W}在画面中间，模特四根手指按进绒条里，按下去陷进去，松手又鼓回来","绒厚有纹路","See these ridges? That's all thick, fluffy fleece"),
 kr(2,"2-4秒","特写，领口下面",f"视觉中心是棕色皮拉片。{Z}。银色拉链头和棕色皮拉片在画面中间，周围是{W}；模特的手不碰拉链","棕色皮拉片","brown pull tabs, such a nice little detail"),
 kr(3,"4-6秒",M,f"{Z}。{HOOD}；{E_}。视觉中心是戴好的毛绒帽子","毛绒帽子","hood goes up, soft all the way around"),
 kr(4,"6-7.5秒","特写，镜头右边胸口",f"视觉中心是胸口口袋。{ZH}。镜头右边胸口的竖拉链口袋在画面中间，口袋拉链拉着，棕色皮拉片垂在外面","胸口拉链口袋","zip pocket on the chest"),
 kr(5,"7.5-9.5秒",M,f"{ZH}。{HAND}；{E_}。视觉中心是前面的大口袋","大口袋","big front pockets, just put your hands in"),
 kr(6,"9.5-12秒","全身",f"{ZH}，双手垂在身体两侧。{SIDE}；{E_}。视觉中心是模特身上的外套","百搭","wear it with jeans and you're all set"),
 kr(7,"12-15秒",M,f"{ZH}。{E_}，{END}","下单","Your new favorite jacket this winter, tap below and get yours."),
],"藏蓝色","浅蓝色牛仔长裤","白色运动鞋","拉链拉在领口","外套拉链全程拉在领口",hard=True)
os.makedirs("/tmp/out",exist_ok=True); vs=set()
for n,x in ((662,A),(663,B),(664,C)):
    if n==664:
        x=x.replace("| 序号 | 时间 | 景别 |","| 序号 | 时间 | 场景 | 景别 |"); x=re.sub(r"(?m)^(\| \d+ \| [^|]+秒) \|",r"\1 | 场景一 |",x)
    x=lock_wear(x).replace("| 序号 | 时间 | 场景 |","| 序号 | 时间 |").replace("秒 | 场景一 |","秒 |")
    vs.add(next(l for l in x.split("\n") if l.startswith("声音：")))
    open(f"/tmp/out/{n}.txt","w",encoding="utf-8").write(x+"\n"); print(n,len(x))
assert len(vs)==1,"三条声音行不一样"
