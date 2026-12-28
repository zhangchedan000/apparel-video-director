# 黑色立领棉马甲：587/588 一镜到底，589 分段硬切单场景（用户 12-28 发）；这款首次用“第一秒就是卖点”框架；公用部分读 方案554-556.py
import os
HERE=os.path.dirname(os.path.abspath(__file__)); __file__=os.path.join(HERE,"方案587-589.py")
exec(open(os.path.join(HERE,"方案554-556.py"),encoding="utf-8").read().split('def bd(')[0])
unverified("棉马甲：按胸前鼓包、指内袋、捏立领、双手插口袋（587–589）")
O="马甲拉链敞开"; Z="马甲拉链拉在下巴"; LN="平整的黑色亮面内衬"
PUFF="模特一只手的手掌按进胸前的横向鼓包里，按下去陷进去，松手马上鼓回来"
RI=f"模特用镜头右边那只手捏住镜头右边那片前襟的边缘往外翻开一个手掌宽，翻开的那一面是{LN}，上面有一个横着开口的内袋；另一只手的食指点一下内袋的开口；然后把前襟放回去"
LI=f"模特用镜头左边那只手捏住镜头左边那片前襟的边缘往外翻开一个手掌宽，翻开的那一面是{LN}；另一只手的手掌在内衬上从上往下摸一下；然后把前襟放回去"
def bd2(t,scene,voice,rows,top,pants,shoe,zipc,start,hard=False):
    v2="，特写镜头里看不到脸，口播接着说不停" if hard else ""
    cols="| 序号 | 时间 | 场景 | 景别 | 画面动作 | 展示的卖点 | 口播原文 |" if hard else "| 序号 | 时间 | 景别 | 机位/运镜 | 画面动作 | 展示的卖点 | 口播原文 |"
    pace="模特动作流畅利落，没有慢动作，一个镜头做完马上硬切下一个；口播从第一个字到最后一个字连着说，中间没有停顿；" if hard else FAST
    sc=["场景："+scene+LIGHT,CUT.replace("全片分段硬切，","全片分段硬切，都在同一个地方拍，")] if hard else ["场景："+scene+LIGHT+VC+CAM]
    return "\n".join([t,TOP,"参考图：@=模特；@=黑色马甲正面；@=马甲内里，严格按照参考图上衣服的细节生成"]+sc+[
    f"模特：就是模特参考图里的这个男人，长相不变。模特上身穿一件宽松的{top}长袖圆领卫衣，外面穿黑色立领棉马甲，{start}；下身穿{pants}，裤腿盖到脚踝，脚上穿{shoe}。",
    f"产品：黑色立领棉马甲：哑光面料，一道道横向绗线，绗线之间是又厚又蓬的鼓包；高立领也是鼓的；前面一条拉链，拉链只有一个拉链头；没有袖子，长度到胯部；两侧腰部各一个斜开的拉链口袋，位置和参考图一样；两片前襟翻开那一面是{LN}，镜头右边那片上有一个横着开口的内袋。",
    "道具：无。",f"声音：{voice}，音量适中，全片音量不变；{MIC}；美式英语口播，语速偏快，约1.3倍语速{v2}；全片只有模特一个人在说话；无背景音乐。","分镜脚本：",cols]+rows+[
    "约束：整体动作节奏是正常速度的1.1到1.2倍，"+pace+zipc+"领口两边的拉链顶端平平地收住；全片只有模特一个人，长相不变；全片只有模特一个人在说话，所有台词都是模特说的；模特身上的马甲全程是黑色，和参考图一样不变形；马甲外面是一整片纯黑色哑光面料。"])
ZC="拉上以前马甲前面的拉链完全敞开，整条前拉链只有一个拉链头，停在下摆底端；"
A=bd2("方案587-雪后河边红色拱桥-按鼓包开头-黑色立领棉马甲-15秒","冬天晴朗的白天，雪后的河边，后面是一座红色木拱桥，桥边立着黄色路牌杆，地上有残雪和脚印；".replace("桥边立着黄色路牌杆","岸边停着一条蓝色小木船"),"五十岁左右的美国男人，声音低沉有劲",[
 row(1,"中近景，头顶到腰","手持，轻轻晃",f"模特穿着长裤和靴子，{O}。{PUFF}；{FACE}。视觉中心是胸前的鼓包","蓬松厚实","Press it, let go, see how fast that pops right back"),
 row(2,"中景","手持，往前走近",f"{O}。{RI}；{FACE}。视觉中心是内袋","内袋","open it up, smooth lining and an inside pocket right here"),
 row(3,"中景","手持，轻轻晃",f"{O}。{LI}；{FACE}","顺滑内衬","other side's smooth too, so it slides on easy"),
 row(4,M,"手持，往后退一步",f"{UP}；{FACE}。视觉中心是立起来的立领","立领挡风","zip it to the chin and the wind stays out"),
 row(5,M,"手持，轻轻晃",f"{Z}。模特两只手同时插进两侧腰部的口袋里，停在里面；{FACE}。视觉中心是腰部口袋","口袋暖手","hands in the pockets, and they warm right up"),
 row(6,"全身","手持，往后退两步",f"{Z}，模特两只手插在口袋里。{TALK}，{END}","下单","Cold mornings by the river? Grab this vest right here."),
],"酒红色","深蓝色牛仔长裤","棕色工装靴",ZC+"两侧腰部口袋的拉链从一开始就是拉开的；","拉链一开始敞开")
B=bd2("方案588-街边黄色餐车-拉到下巴开头-黑色立领棉马甲-15秒","冬天晴朗的白天，街边，后面停着一辆黄色餐车，旁边摆着蓝色桌椅和一把红色遮阳伞，人行道上有残雪和脚印；","四十岁左右的美国男人，声音爽朗",[
 row(1,M,"手持，轻轻晃",f"模特穿着长裤和靴子，{UP}；{FACE}。视觉中心是立起来的立领","立领挡风","Zip this all the way up, and your neck's covered"),
 row(2,"中近景，头顶到胸口","手持，往前走近",f"{Z}。模特用一只手的拇指食指捏一下立起来的立领，立领陷下去，松手马上鼓回来；{FACE}。视觉中心是立领","立领厚实","this collar stands up on its own, nice and thick"),
 row(3,"中近景，头顶到腰","手持，轻轻晃",f"{Z}。{PUFF}；{FACE}。视觉中心是胸前的鼓包","蓬松厚实","and it's puffy all over, press it and it bounces back"),
 row(4,M,"手持，往后退一步",f"{Z}。模特用食指依次点一下两侧腰部的两个斜拉链口袋，口袋拉链都拉着；{FACE}。视觉中心是腰部拉链口袋","拉链口袋","two zip pockets for your phone and your keys"),
 row(5,"全身","手持，往后退两步",f"{Z}。{SIDE}；{TALK}。视觉中心是模特身上的马甲","不臃肿","warm, but you can still move your arms"),
 row(6,"全身","手持，轻轻晃",f"{Z}。{TALK}，{END}","下单","Need something warm without the bulk? Get yours, link's below."),
],"墨绿色","深灰色牛仔长裤","棕色徒步靴","整条前拉链只有一个拉链头，拉到下巴以后一直停在下巴；","拉链头一开始在下摆底端").replace("；@=马甲内里，","，").replace(f"；两片前襟翻开那一面是{LN}，镜头右边那片上有一个横着开口的内袋。","。")
C=bd2("方案589-木工车间-内袋特写开头-黑色立领棉马甲-15秒","冬天的白天，木工车间里面，木板墙上整齐挂满红、黄、蓝色手柄的工具，前面一张木工作台，台面上有木屑和几块木板；","三十五岁左右的美国男人，声音爽快有劲",[
 sr(1,"0-2.5秒","特写，翻开的前襟",f"视觉中心是内袋。模特穿着长裤和靴子，{O}，镜头右边那片前襟翻开着，翻开那一面朝着镜头，是{LN}；模特一只手的食指指着横着开口的内袋","隐藏内袋","Didn't expect this, there's a pocket hidden on the inside"),
 sr(2,"2.5-4.5秒","特写，胸前",f"视觉中心是胸前的鼓包。{O}；{PUFF}","蓬松厚实","outside it's thick and puffy, and it springs right back"),
 sr(3,"4.5-6.5秒","特写，腰部口袋",f"视觉中心是腰部口袋。{O}。镜头左边腰部的斜拉链口袋在画面中间，口袋拉链拉着，模特的手不碰口袋","拉链口袋","zip pockets on both sides too"),
 sr(4,"6.5-9秒","中近景，头顶到腰",f"{UP}；{EYE}。视觉中心是立起来的立领","立领挡风","zip it up, and that tall collar blocks the wind"),
 sr(5,"9-12秒","全身",f"{Z}。{SIDE}；{EYE}。视觉中心是模特身上的马甲","手臂活动自如","no sleeves, so your arms are free to work"),
 sr(6,"12-15秒",M,f"{Z}。{EYE}，{END}","下单","Throw it over any sweatshirt you've got, tap below and get one today."),
],"芥末黄色","黑色工装长裤","黑色马丁靴",ZC,"拉链一开始敞开",hard=True)
os.makedirs("/tmp/out",exist_ok=True)
for n,x in ((587,A),(588,B),(589,C)):
    x=lock_wear(x)
    if n==589: x=x.replace("| 序号 | 时间 | 场景 |","| 序号 | 时间 |").replace("秒 | 场景一 |","秒 |")
    open(f"/tmp/out/{n}.txt","w",encoding="utf-8").write(x+"\n"); print(n,len(x))
