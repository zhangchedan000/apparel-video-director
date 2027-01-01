# 黑色机能连帽外套（新款首批）：656/657 一镜到底，658 分段硬切单场景（用户 2027-01-01 发）；三条声音行一字不差；公用部分读 方案512-514.py
import os, re
HERE=os.path.dirname(os.path.abspath(__file__)); __file__=os.path.join(HERE,"方案656-658.py")
exec(open(os.path.join(HERE,"方案512-514.py"),encoding="utf-8").read().split("A=build(")[0])
unverified("拉开斜口袋伸手、点魔术贴、拉松紧袖口、拉黑色帽绳（656–658）")
HOOD=action("戴帽子")
END="说完笑着点一下头的那一刻，视频结束。视觉中心是模特身上的外套"
Z="外套拉链拉在领口，帽子搭在背后"; ZH="外套拉链拉在领口，帽子戴着"
OPENP="模特用镜头左边那只手捏住镜头左边斜口袋顶端的织带拉片，把口袋拉链往下拉开"
CUFF="模特用镜头左边那只手的拇指食指捏住另一只袖子的松紧袖口，往外拉开一指宽，松手弹回去贴住手腕"
PATCH="模特把镜头右边那条手臂稍微往前转，上臂外侧朝着镜头，另一只手的食指点一下上臂的黑色方形魔术贴"
def jk(t,scene,rows,top,pants,shoe,hood,hard=False):
    cols="| 序号 | 时间 | 景别 | 画面动作 | 展示的卖点 | 口播原文 |" if hard else "| 序号 | 时间 | 景别 | 机位/运镜 | 画面动作 | 展示的卖点 | 口播原文 |"
    sc=["场景："+scene+LIGHT,CUT.replace("全片分段硬切，","全片分段硬切，都在同一个地方拍，")] if hard else ["场景："+scene+LIGHT+VC+CAM]
    pace="模特动作流畅利落，没有慢动作，一个镜头做完马上硬切下一个；口播从第一个字到最后一个字连着说，中间没有停顿，特写镜头里看不到脸，口播接着说不停；" if hard else FAST
    return "\n".join([t,TOP,"参考图：@=模特；@=黑色外套正面，严格按照参考图上衣服的细节生成"]+sc+[
    f"模特：就是模特参考图里的这个男人，长相不变。模特上身穿一件宽松的{top}长袖圆领卫衣，外面穿黑色款连帽外套，拉链拉在领口，帽子搭在背后；下身穿{pants}，裤腿盖到脚踝，脚上穿{shoe}。",
    "产品：黑色连帽外套：哑光面料，版型宽松；帽子连着高立领，帽口两边各一根黑色细帽绳，绳上各一块棕色小皮扣；前面一条宽门襟盖住拉链；胸口两边各一条很长的斜拉链大口袋，从胸口斜到腰部，拉链头上挂着黑色织带拉片；镜头右边袖子上臂一块黑色方形魔术贴，下面一个黑色小D形环；袖口是松紧收口；下摆两侧各一根黑色松紧绳；长度到胯部；位置都和参考图一样。",
    "道具：无。",f"声音：{HOST}，音量适中，全片音量不变；{MIC}；美式英语口播，语速偏快，约1.3倍语速；全片只有模特一个人在说话；无背景音乐。","分镜脚本：",cols]+rows+[
    "约束：整体动作节奏是正常速度的1.1到1.2倍，"+pace+f"外套拉链全程拉在领口，宽门襟一直盖着拉链；{hood}；全片只有模特一个人，长相不变；全片只有模特一个人在说话，所有台词都是模特说的；模特身上的外套全程是黑色，和参考图一样不变形；整件外套只有胸口两边这两条斜拉链口袋；画面干净，外套表面是干净的黑色面料。"])
def kr(n,t,shot,act,sell,vo): return f"| {n} | {t} | {shot} | {act} | {sell} | {{{vo}}} |"
E_="模特眼睛看着镜头；"+FACE
A=jk("方案656-滑板公园彩色墙-拉开斜口袋开头-黑色机能连帽外套-15秒","晴朗的白天，城市滑板公园，后面一面红、黄、蓝色大色块的墙，旁边靠着两块橙色和绿色的滑板，水泥地上有轮子印；",[
 row(1,M,"手持，轻轻晃",f"模特穿着长裤和靴子，{Z}。{OPENP}，再把这只手整个伸进口袋里，停一下；{FACE}。视觉中心是拉开的斜口袋","大口袋","Look how big this pocket is, my whole hand's in there"),
 row(2,M,"手持，轻轻晃",f"{Z}。模特把手拿出来，把这条口袋拉链往上拉好；再用食指点一下镜头右边那条斜拉链口袋；{FACE}。视觉中心是镜头右边的斜口袋","两边都有","and you get another one right here on the other side"),
 row(3,"中景","手持，往前走近",f"{Z}，两条口袋拉链都拉着。{PATCH}；{FACE}。视觉中心是袖子上的魔术贴","袖子魔术贴","there's a patch panel up on the sleeve, looks tactical"),
 row(4,"中景","手持，轻轻晃",f"{Z}。{CUFF}；{FACE}。视觉中心是松紧袖口","松紧袖口","stretchy cuffs, so your sleeves stay where you want them"),
 row(5,"全身","手持，往后退两步",f"{Z}。{SIDE}；{TALK}。视觉中心是模特身上的外套","宽松版型","loose fit, so layering up is easy"),
 row(6,"全身","手持，轻轻晃",f"{Z}。{TALK}，{END}","下单","Want a jacket with real pockets? Grab it, link's below."),
],"酒红色","深蓝色牛仔长裤","棕色工装靴","帽子一直搭在背后")
B=jk("方案657-山脚停车场橙色露营车-戴帽拉帽绳开头-黑色机能连帽外套-15秒","晴朗的白天，山脚下的停车场，后面停着一辆橙色露营车，旁边摆着一把蓝色折叠椅，远处是绿色的山坡，地上有碎石和脚印；",[
 row(1,M,"手持，轻轻晃",f"模特穿着长裤和靴子，{Z}。{HOOD}，再用两只手各捏住一根黑色帽绳往下拉两指长，帽口收紧；{FACE}。视觉中心是戴好的帽子","帽子能收紧","Hood up, pull the cords, and it fits right around you"),
 row(2,"中近景，头顶到胸口","手持，往前走近",f"{ZH}。模特用拇指食指捏起镜头左边帽绳上的棕色小皮扣，停一下再放下；{FACE}。视觉中心是棕色小皮扣","棕色皮扣","these little brown tabs are such a nice touch"),
 row(3,M,"手持，往后退一步",f"{ZH}。模特用食指依次点一下胸口两边的两条斜拉链口袋，口袋拉链都拉着；{FACE}。视觉中心是斜拉链口袋","两个大口袋","two long zip pockets, one here and one right here"),
 row(4,"中景","手持，轻轻晃",f"{ZH}。{CUFF}；{FACE}。视觉中心是松紧袖口","松紧袖口","the cuffs stretch, then snap back to your wrist"),
 row(5,"全身","手持，往后退两步",f"{ZH}。{SIDE}；{TALK}。视觉中心是模特身上的外套","宽松版型","it's roomy, and it looks good from every side"),
 row(6,"全身","手持，轻轻晃",f"{ZH}。{TALK}，{END}","下单","Heading out this weekend? Get this jacket right here."),
],"芥末黄色","深灰色牛仔长裤","棕色徒步靴","帽子戴上以后一直戴着")
C=jk("方案658-户外用品店-斜口袋特写开头-黑色机能连帽外套-15秒","白天，户外用品店里面，木板墙上整齐挂满红、黄、蓝、绿色的登山绳和纯色背包，旁边一张木凳，木地板上有磨痕；",[
 kr(1,"0-2秒","特写，胸口到腰部",f"视觉中心是斜拉链口袋。模特穿着长裤和运动鞋，{Z}。{OPENP}，长长的袋口打开","大口袋","Pull this zipper and look how long it goes"),
 kr(2,"2-4秒",M,f"{Z}，镜头左边斜口袋的拉链已经拉开。模特把镜头左边那只手整个伸进这个口袋里，停一下；{E_}。视觉中心是斜口袋","能装","your whole hand fits, with room to spare"),
 kr(3,"4-5.5秒","特写，胸口上面",f"视觉中心是棕色小皮扣。{Z}，两条口袋拉链都拉着。两根黑色帽绳垂在胸口两边，绳上的棕色小皮扣在画面中间","棕色皮扣","brown tabs on the hood cords"),
 kr(4,"5.5-7.5秒","特写，袖子上臂",f"视觉中心是黑色方形魔术贴。{Z}。镜头右边袖子上臂的魔术贴和下面的D形环在画面中间，模特的手不碰袖子","袖子魔术贴","a patch panel and a ring on the sleeve"),
 kr(5,"7.5-9.5秒","中景",f"{Z}。{CUFF}；{E_}。视觉中心是松紧袖口","松紧袖口","stretchy cuffs that hold their place"),
 kr(6,"9.5-12秒","全身",f"{Z}。{SIDE}；{E_}。视觉中心是模特身上的外套","百搭","clean, simple, and it goes with any jeans"),
 kr(7,"12-15秒",M,f"{Z}。{E_}，{END}","下单","All black, lots of details, tap below and get yours."),
],"墨绿色","浅蓝色牛仔长裤","白色运动鞋","帽子一直搭在背后",hard=True)
os.makedirs("/tmp/out",exist_ok=True); vs=set()
for n,x in ((656,A),(657,B),(658,C)):
    if n==658:
        x=x.replace("| 序号 | 时间 | 景别 |","| 序号 | 时间 | 场景 | 景别 |"); x=re.sub(r"(?m)^(\| \d+ \| [^|]+秒) \|",r"\1 | 场景一 |",x)
    x=lock_wear(x).replace("| 序号 | 时间 | 场景 |","| 序号 | 时间 |").replace("秒 | 场景一 |","秒 |")
    vs.add(next(l for l in x.split("\n") if l.startswith("声音：")))
    open(f"/tmp/out/{n}.txt","w",encoding="utf-8").write(x+"\n"); print(n,len(x))
assert len(vs)==1,"三条声音行不一样"
