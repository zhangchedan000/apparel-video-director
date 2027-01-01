# 灯芯绒翻领按扣夹克（新款首批）：650/651 一镜到底，652 分段硬切单场景（用户 2027-01-01 发）；三条声音行一字不差；公用部分读 方案512-514.py
import os
HERE=os.path.dirname(os.path.abspath(__file__)); __file__=os.path.join(HERE,"方案650-652.py")
exec(open(os.path.join(HERE,"方案512-514.py"),encoding="utf-8").read().split("A=build(")[0])
unverified("双手一拉按扣全开（650）；摸灯芯绒、理翻领、点四口袋、手插侧袋（650–652）")
END="说完笑着点一下头的那一刻，视频结束。视觉中心是模特身上的夹克"
ON="夹克按扣全部扣着"; OFF="夹克按扣全部解开，前襟自然垂着"
P4="模特用镜头左边那只手的食指依次点一下胸口两个翻盖口袋，再点一下两侧腰部的两个斜插口袋，袋盖都扣着"
COL="模特双手的拇指食指各捏住翻领的一个领尖，往下轻轻一拉，把翻领理平"
TOUCH="模特用镜头右边那只手的手掌贴在镜头左边胸口袋下面的灯芯绒上，顺着竖条从上往下摸一下"
HAND="模特双手从两侧插进腰部的两个斜插口袋里，停一下"
def jk(t,scene,rows,top,pants,shoe,start,snap,hard=False):
    cols="| 序号 | 时间 | 景别 | 画面动作 | 展示的卖点 | 口播原文 |" if hard else "| 序号 | 时间 | 景别 | 机位/运镜 | 画面动作 | 展示的卖点 | 口播原文 |"
    sc=["场景："+scene+LIGHT,CUT.replace("全片分段硬切，","全片分段硬切，都在同一个地方拍，")] if hard else ["场景："+scene+LIGHT+VC+CAM]
    pace="模特动作流畅利落，没有慢动作，一个镜头做完马上硬切下一个；口播从第一个字到最后一个字连着说，中间没有停顿，特写镜头里看不到脸，口播接着说不停；" if hard else FAST
    return "\n".join([t,TOP,"参考图：@=模特；@=米色夹克正面，严格按照参考图上衣服的细节生成"]+sc+[
    f"模特：就是模特参考图里的这个男人，长相不变。模特上身穿一件宽松的{top}长袖圆领卫衣，外面穿米色夹克，{start}；下身穿{pants}，裤腿盖到脚踝，脚上穿{shoe}。",
    "产品：米色灯芯绒夹克：整件是竖条灯芯绒，条纹一道道清楚；同色灯芯绒翻领；前面从上到下一排五颗黑色圆按扣；胸口左右各一个翻盖口袋，每个袋盖上一颗黑色圆按扣；两侧腰部各一个斜插口袋；袖口和下摆是同色灯芯绒宽边；长度到胯部。",
    "道具：无。",f"声音：{HOST}，音量适中，全片音量不变；{MIC}；美式英语口播，语速偏快，约1.3倍语速；全片只有模特一个人在说话；无背景音乐。","分镜脚本：",cols]+rows+[
    "约束：整体动作节奏是正常速度的1.1到1.2倍，"+pace+snap+"全片只有模特一个人，长相不变；全片只有模特一个人在说话，所有台词都是模特说的；模特身上的夹克全程是米色，和参考图一样不变形；整件夹克只有胸口两个翻盖口袋和腰部两个斜插口袋；画面干净，夹克表面只有灯芯绒竖条和黑色按扣。"])
def kr(n,t,shot,act,sell,vo): return f"| {n} | {t} | {shot} | {act} | {sell} | {{{vo}}} |"
E_="模特眼睛看着镜头；"+FACE
A=jk("方案650-小镇街边红色复古皮卡-拉开按扣开头-米色灯芯绒夹克-15秒","晴朗的白天，小镇街边，后面停着一辆红色复古皮卡，旁边是一排蓝色和绿色的木房子，人行道上有几片落叶；",[
 row(1,M,"手持，轻轻晃",f"模特穿着长裤和靴子，{ON}。模特双手各抓住一片前襟的上端，同时往两边一拉，一排黑色按扣从上到下全部弹开，前襟敞开；{FACE}。视觉中心是弹开的按扣","按扣好开","Watch this, one pull and every snap pops open"),
 row(2,M,"手持，轻轻晃",f"{OFF}。{P4}；{FACE}。视觉中心是夹克上的口袋","四个口袋","now you've got one, two, three, four pockets on it"),
 row(3,"中近景，头顶到胸口","手持，往前走近",f"{OFF}。{COL}；{FACE}。视觉中心是翻领","经典翻领","classic collar, so it looks sharp without even trying"),
 row(4,"中景","手持，轻轻晃",f"{OFF}。{TOUCH}；{FACE}。视觉中心是灯芯绒竖条","灯芯绒质感","and feel this corduroy, you can see every single line"),
 row(5,"全身","手持，往后退两步",f"{OFF}。{SIDE}；{TALK}。视觉中心是模特身上的夹克","敞开扣上都能穿","wear it open over a sweatshirt, or snap it up"),
 row(6,"全身","手持，轻轻晃",f"{OFF}。{TALK}，{END}","下单","Need an easy everyday jacket? Grab this one, link's below."),
],"黑色","深蓝色牛仔长裤","棕色工装靴","按扣一开始全部扣着","按扣拉开以后一直全部解开；")
B=jk("方案651-秋天公园蓝色自行车-摸灯芯绒开头-米色灯芯绒夹克-15秒","晴朗的白天，秋天的公园，后面停着一辆蓝色自行车，旁边一张红色长椅，小路上铺着黄色和橙色的落叶；",[
 row(1,"中景","手持，轻轻晃",f"模特穿着长裤和靴子，{ON}。{TOUCH}；{FACE}。视觉中心是灯芯绒竖条","灯芯绒质感","Look at this corduroy, that texture is what makes it"),
 row(2,"中近景，头顶到胸口","手持，往前走近",f"{ON}。{COL}；{FACE}。视觉中心是翻领","经典翻领","then you've got this clean, classic collar up top"),
 row(3,M,"手持，往后退一步",f"{ON}。{P4}；{FACE}。视觉中心是夹克上的口袋","四个口袋","one, two, three, four pockets, so nothing gets left behind"),
 row(4,M,"手持，轻轻晃",f"{ON}。{HAND}；{FACE}。视觉中心是腰部口袋","手插侧袋","and these side ones are right where your hands go"),
 row(5,"全身","手持，往后退两步",f"{ON}，双手垂在身体两侧。{SIDE}；{TALK}。视觉中心是模特身上的夹克","百搭","looks good with jeans, work pants, whatever you've got on"),
 row(6,"全身","手持，轻轻晃",f"{ON}。{TALK}，{END}","下单","Going for a walk this weekend? Get yours right here."),
],"墨绿色","黑色工装长裤","棕色徒步靴","按扣全部扣着","按扣全程全部扣着；")
C=jk("方案652-理发店-灯芯绒特写开头-米色灯芯绒夹克-15秒","白天，复古理发店里面，蓝绿色的墙，旁边一把红色皮椅，木架上整齐摆着红、黄、蓝色的瓶子，木地板上有磨痕；",[
 kr(1,"0-2秒","特写，胸口下面",f"视觉中心是灯芯绒竖条。模特穿着长裤和靴子，{ON}；镜头左边胸口袋下面的灯芯绒在画面中间，竖条一道道清楚，模特用食指指腹顺着竖条从上往下划一下","灯芯绒质感","See these lines? That's corduroy, and it looks great"),
 kr(2,"2-4秒","特写，前面的按扣",f"视觉中心是黑色按扣。{ON}，前面中间两颗黑色圆按扣在画面中间；模特的手不碰按扣","黑色按扣","black snaps all the way down the front"),
 kr(3,"4-6.5秒",M,f"{ON}。{P4}；{E_}。视觉中心是夹克上的口袋","四个口袋","you get one, two, three, four pockets"),
 kr(4,"6.5-8秒","中近景，头顶到胸口",f"{ON}。{COL}；{E_}。视觉中心是翻领","经典翻领","a collar that sits nice and flat"),
 kr(5,"8-10秒",M,f"{ON}。{HAND}；{E_}。视觉中心是腰部口袋","手插侧袋","and side pockets for your hands"),
 kr(6,"10-12秒","全身",f"{ON}，双手垂在身体两侧。{SIDE}；{E_}。视觉中心是模特身上的夹克","百搭","dress it up, or just wear it with jeans"),
 kr(7,"12-15秒",M,f"{ON}。{E_}，{END}","下单","It's an easy jacket to wear, tap below and get yours."),
],"藏蓝色","深灰色牛仔长裤","黑色马丁靴","按扣全部扣着","按扣全程全部扣着；",hard=True)
os.makedirs("/tmp/out",exist_ok=True); vs=set()
for n,x in ((650,A),(651,B),(652,C)):
    if n==652:  # lock_wear 按“场景”列数列，先补一列再去掉
        x=x.replace("| 序号 | 时间 | 景别 |","| 序号 | 时间 | 场景 | 景别 |"); import re
        x=re.sub(r"(?m)^(\| \d+ \| [^|]+秒) \|",r"\1 | 场景一 |",x)
    x=lock_wear(x).replace("| 序号 | 时间 | 场景 |","| 序号 | 时间 |").replace("秒 | 场景一 |","秒 |").replace("头顶到胸口 | 模特穿着藏蓝色卫衣和深灰色牛仔长裤，","头顶到胸口 | 模特穿着藏蓝色卫衣，")
    vs.add(next(l for l in x.split("\n") if l.startswith("声音：")))
    open(f"/tmp/out/{n}.txt","w",encoding="utf-8").write(x+"\n"); print(n,len(x))
assert len(vs)==1,"三条声音行不一样"
