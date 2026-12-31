# 黑色加绒工装裤（新款，直筒+大侧袋）：626/627 一镜到底，628 分段硬切单场景（用户 12-31 发）；公用部分读 方案515-517.py
import os, re
HERE=os.path.dirname(os.path.abspath(__file__)); __file__=os.path.join(HERE,"方案626-628.py")
exec(open(os.path.join(HERE,"方案515-517.py"),encoding="utf-8").read().split("A=build(")[0])
unverified("工装裤：掀侧袋盖伸手、拍侧袋、拉腰头弹回、翻直筒裤脚（626–628）")
F="奶白色短绒"
END="说完笑着点一下头的那一刻，视频结束。视觉中心是模特腿上的裤子"
PINCH=PINCH.replace("斜条压纹清楚可见","哑光面料平整")
FLIPZ=f"模特弯腰，双手拇指食指捏住镜头左边那条裤腿的直筒裤脚边，往外往上翻卷到小腿中间，看到裤腿里面的{F}和下面的黑色秋裤；手掌贴着{F}从上往下摸两下；再把裤脚翻回去，盖住靴口"
FLAP="模特稍微侧身，镜头右边那条大腿的外侧朝着镜头；镜头右边那只手掀开大腿外侧大口袋的盖子，把整只手伸进口袋里，停一下"
WAIST="模特双手拇指勾住裤腰两侧，往外拉开两指宽，松手弹回去贴住腰，两根抽绳垂在前面"
def bw(t,scene,voice,rows,top,shoe,hard=False):
    v2="，特写镜头里看不到脸，口播接着说不停" if hard else ""
    cols="| 序号 | 时间 | 景别 | 画面动作 | 展示的卖点 | 口播原文 |" if hard else "| 序号 | 时间 | 景别 | 机位/运镜 | 画面动作 | 展示的卖点 | 口播原文 |"
    pace="模特动作流畅利落，没有慢动作，一个镜头做完马上硬切下一个；口播从第一个字到最后一个字连着说，中间没有停顿；" if hard else FAST
    sc=["场景："+scene+LIGHT,CUT.replace("全片分段硬切，","全片分段硬切，都在同一个地方拍，")] if hard else ["场景："+scene+LIGHT+VC+CAM]
    return "\n".join([t,TOP,"参考图：@=模特；@=黑色裤子正面；@=裤子内里，严格按照参考图上衣服的细节生成"]+sc+[
    f"模特：就是模特参考图里的这个男人，长相不变。模特上身穿一件宽松的{top}长袖圆领卫衣，卫衣下摆塞进裤腰里；下身先穿黑色贴身薄秋裤，外面穿黑色款加绒工装长裤，裤腿盖到脚踝，脚上穿{shoe}。",
    f"产品：黑色加绒工装裤：哑光面料，直筒宽松，裤脚是平的直边；松紧腰头，两根黑色抽绳，绳头是银色金属；两侧胯部各一个斜插口袋；两条大腿外侧各一个带盖的大口袋，口袋中间一条竖带，镜头右边那条腿的袋盖上有一块白色小标，位置和参考图一样；裤脚翻开那一面是一整层{F}，又密又软。",
    "道具：无。",f"声音：{voice}，音量适中，全片音量不变；{MIC}；美式英语口播，语速偏快，约1.3倍语速{v2}；全片只有模特一个人在说话；无背景音乐。","分镜脚本：",cols]+rows+[
    "约束：整体动作节奏是正常速度的1.1到1.2倍，"+pace+"全片只有模特一个人，长相不变；全片只有模特一个人在说话，所有台词都是模特说的；模特腿上的裤子全程是黑色长裤，和参考图一样不变形；除了手伸进口袋的时候，大腿外侧大口袋的盖子都盖着；全片出现的字只有袋盖小标上的NEW SPORT。"])
def kr(n,t,shot,act,sell,vo): return f"| {n} | {t} | {shot} | {act} | {sell} | {v(vo)} |"
A=bw("方案626-雪后伐木场红色卡车-踩木箱按绒开头-黑色加绒工装裤-15秒","冬天晴朗的白天，雪后的伐木场，后面停着一辆红色卡车，旁边码着圆木，模特身旁放着一个黄色木箱，地上有残雪和车辙；","五十岁左右的美国男人，声音低沉有劲",[
 row(1,"中景，头顶到靴子","手持，轻轻晃",f"模特穿着黑色长裤和靴子，镜头左边那只脚踩在木箱上，这条裤腿的裤脚已经翻开到小腿中间，{F}朝着镜头；模特一只手手掌按进{F}里，抓两下；{FACE}。视觉中心是翻开的{F}","绒厚","Look inside these cargo pants, that's all thick soft fleece"),
 row(2,"中景，头顶到靴子","手持，往前走近",f"模特把裤脚翻回去，直筒裤脚盖住靴口，脚放回地上站直；{FACE}。视觉中心是裤脚","直筒裤脚","fold it down, and nobody can tell it's there"),
 row(3,M,"手持，往后退一步",f"模特两只手的手掌同时在两条大腿外侧的大口袋上拍两下；{FACE}。视觉中心是大腿外侧的大口袋","大侧袋","big cargo pockets on both sides, plenty of room"),
 row(4,M,"手持，轻轻晃",f"{WAIST}；{FACE}。视觉中心是裤腰","松紧腰","stretchy waist, so they sit easy all day"),
 row(5,"全身","手持，往后退两步",FULL,"版型","straight leg, loose fit, so you can really move"),
 row(6,"全身","手持，轻轻晃",f"{TALK}，{END}","下单","Working outside this winter? Get a pair of these, link's below."),
],"酒红色","棕色工装靴")
B=bw("方案627-雪后工地黄色挖掘机-手伸进侧袋开头-黑色加绒工装裤-15秒","冬天晴朗的白天，雪后的工地边，后面停着一台黄色挖掘机，旁边立着几个橙色路锥，地上有车辙和残雪；","四十五岁左右的美国男人，声音沉稳带笑",[
 row(1,M,"手持，轻轻晃",f"模特穿着黑色长裤和靴子站着。{FLAP}；{FACE}。视觉中心是大腿外侧的大口袋","大侧袋","My whole hand fits in here, that's how big this pocket is"),
 row(2,M,"手持，轻轻晃",f"模特把手拿出来，袋盖盖回去，转回正面；用食指依次点一下两侧胯部的两个斜插口袋；{FACE}。视觉中心是斜插口袋","斜插口袋","plus two more pockets right up here by your hips"),
 row(3,"近景，膝盖到靴子","手持，往前走近",f"{FLIPZ}。视觉中心是翻开的{F}","加绒",None),
 row(4,M,"手持，往后退一步",f"{PINCH}；{FACE}。视觉中心是捏起的面料","里绒外哑光","soft fleece on the inside, and a smooth sturdy fabric on the outside"),
 row(5,"全身","手持，往后退两步",FULL,"版型","straight leg, so they go right over your boots"),
 row(6,"全身","手持，轻轻晃",f"{TALK}，{END}","下单","Got a cold job site? Grab a pair of these right here."),
],"芥末黄色","棕色徒步靴")
E="模特眼睛看着镜头；"+FACE
C=bw("方案628-五金店-裤脚按绒特写开头-黑色加绒工装裤-15秒","冬天的白天，五金店里面，木板墙上整齐挂满红、黄、蓝色手柄的工具，旁边一张木凳，水泥地上有几道拖车印；","三十五岁左右的美国男人，声音爽快有劲",[
 kr(1,"0-2.5秒","特写，小腿到靴子",f"视觉中心是翻开的{F}。模特穿着黑色长裤和靴子，坐在木凳上，镜头左边那条裤腿的裤脚已经翻开到小腿中间，{F}朝着镜头；模特一只手手掌平平地按进{F}里，按下去陷进去，松手又鼓回来","绒厚","Press on that, it's thick fleece, and it's really soft"),
 kr(2,"2.5-4.5秒","特写，大腿外侧","视觉中心是大口袋。模特站着，裤脚已经翻回原样；镜头右边那条大腿外侧的大口袋在画面中间，袋盖盖着，袋盖上的白色小标清楚；模特的手不碰口袋","大侧袋和小标","big cargo pocket, with a clean little patch"),
 kr(3,"4.5-7秒",M,f"{FLAP}；{E}。视觉中心是大腿外侧的大口袋","口袋能装","lift the flap, and your whole hand goes in"),
 kr(4,"7-9秒","特写，腰头",f"视觉中心是腰头。{WAIST}","松紧腰","elastic waist, with a drawstring to snug it up"),
 kr(5,"9-12秒","全身",FULL.replace(TALK,E),"版型","wear them to work, or just out running errands"),
 kr(6,"12-15秒","全身",f"{E}，{END}","下单","Warm inside, tough looking outside, tap below and get yours today."),
],"墨绿色","黑色马丁靴",hard=True)
os.makedirs("/tmp/out",exist_ok=True)
for n,x in ((626,A),(627,B),(628,C)):
    x=x.replace("| 序号 | 时间 | 景别 | 画面动作","| 序号 | 时间 | 场景 | 景别 | 画面动作") if n==628 else x
    if n==628: x=re.sub(r"(?m)^(\| \d \| [\d.\-]+秒) \| ",r"\1 | 场景一 | ",x)
    x=lock_wear(x).replace("模特站直，模特往","模特站直，往")
    if n==628: x=x.replace("| 时间 | 场景 |","| 时间 |").replace("秒 | 场景一 |","秒 |")
    open(f"/tmp/out/{n}.txt","w",encoding="utf-8").write(x+"\n"); print(n,len(x))
