# 红棕色长绒内里马甲：548/549 一镜到底，550 分段硬切单场景（用户 12-26 发）；公用部分读 方案509-511.py
import os
HERE=os.path.dirname(os.path.abspath(__file__)); __file__=os.path.join(HERE,"方案548-550.py")
exec(open(os.path.join(HERE,"方案509-511.py"),encoding="utf-8").read().split("A=build(")[0])
unverified("点两根橙色拉绳特写（550 开头）")
FULLT=f"{UPD}。{SIDE}；{TALK}。视觉中心是模特身上的马甲"
A=build("方案548-河边老磨坊-翻前襟按绒开头-红棕色长绒马甲-15秒","冬天晴朗的白天，河边的老磨坊，后面一架红色木水车，旁边一扇黄色木门，地上有残雪和脚印；","五十岁左右的美国男人，声音低沉有劲",[
 row(1,"中景","手持，轻轻晃",f"模特穿着长裤和靴子，{O}。{R}；{FACE}。视觉中心是{F}","绒厚","Watch my hand, it sinks right into this fleece"),
 row(2,"中景","手持，往前走近",f"{O}。{L}；{FACE}","两边都有绒","same on this side, thick all the way down"),
 row(3,M,"手持，往后退一步",f"{O}。{PT}；{FACE}。视觉中心是口袋上的橙色拉绳","橙色拉绳口袋","two zip pockets, and these orange pulls are easy to grab"),
 row(4,M,"手持，轻轻晃",f"{UP}；{FACE}。视觉中心是立起来的立领","立领挡风","zip it to the chin and the wind stays out"),
 row(5,"全身","手持，往后退两步",FULLT,"手臂活动自如","no sleeves, so your arms move free"),
 row(6,"全身","手持，轻轻晃",f"{UPD}。{TALK}，{END}","下单","Weekends by the river or up in the hills, grab this vest below."),
],"藏蓝色","黑色工装长裤","棕色徒步靴",ZUP)
B=build("方案549-薄荷绿拖车旁-撑开前襟开头-红棕色长绒马甲-15秒","冬天晴朗的白天，草地上停着一辆薄荷绿色的复古旅行拖车，旁边摆着两把橙色折叠椅，草地上有残雪和脚印；","四十岁左右的美国男人，声音爽朗",[
 row(1,M,"手持，轻轻晃",f"模特穿着长裤和靴子，{O}。{OPEN}；{FACE}。视觉中心是两边的绒","整片加绒","Open it up, and it's like wearing a blanket"),
 row(2,"中景","手持，往前走近",f"{O}。{R}；{FACE}","绒厚","thick, fluffy fleece, press it and it springs right back"),
 row(3,M,"手持，往后退一步",f"{O}。{PT}；{FACE}。视觉中心是口袋上的橙色拉绳","橙色拉绳口袋","zip pockets here and here for your keys and phone"),
 row(4,M,"手持，轻轻晃",f"{UP}；{FACE}。视觉中心是立起来的立领","立领挡风","cold morning? zip it up and your neck's covered"),
 row(5,"全身","手持，往后退两步",FULLT,"版型","warm, but not bulky when you drive"),
 row(6,"全身","手持，轻轻晃",f"{UPD}。{TALK}，{END}","下单","Road trip coming up? Take this vest with you, link's below."),
],"墨绿色","深蓝色牛仔长裤","棕色工装靴",ZUP)
S="场景一"
C=build("方案550-木工房-橙色拉绳特写开头-红棕色长绒马甲-15秒",[
 "场景一：冬天的白天，木工房里面，木墙上整齐挂着红、黄、蓝色把手的工具，前面一张木工作台，台面和地上有木屑；"+LIGHT,
 "镜头：全片分段硬切，都在同一个地方拍，每个镜头机位固定、平视，不推不拉，像真人拿着相机拍的，带一点自然的手持感；每个镜头只展示一件事；"+VC],"三十五岁左右的美国男人，声音爽快有劲",[
 hrow(1,S,"特写，腰部到下摆",f"视觉中心是两根橙色拉绳。模特穿着长裤和靴子，{O}；下摆两侧的两个斜拉链口袋都在画面里，口袋拉链都拉着，橙色拉绳垂在外面；模特用食指依次点一下两根橙色拉绳","橙色拉绳口袋","See these orange pulls? Easy to grab even with gloves"),
 hrow(2,S,M,f"{O}。{R}；{FACE}。视觉中心是{F}","整片加绒","inside, the whole vest is lined with thick fleece"),
 hrow(3,S,"特写，翻开的前襟",f"视觉中心是{F}。{O}，镜头左边那片前襟翻开着，翻开那一面朝着镜头；模特一只手手掌平平地按进{F}里，按下去陷进去，松手又鼓回来","绒厚","and it's this soft"),
 hrow(4,S,"特写，腰部方标",f"视觉中心是纯黑色方标。{O}。镜头左边腰部的方标在画面中间，周围红棕色面料的纹理清楚","方标和面料","clean black patch here"),
 hrow(5,S,"中近景，头顶到腰",f"{UP}；{FACE}。视觉中心是立起来的立领","立领挡风","zip it all the way up and your neck stays warm"),
 hrow(6,S,"全身",FULLT,"手臂活动自如","your arms stay free for the job"),
 hrow(7,S,M,f"{UPD}。{TALK}，{END}","下单","Cold garage, warm vest, simple as that, go grab one right here."),
],"黑色","深灰色牛仔长裤","黑色马丁靴",ZUP,hard=True)
def single(p): return p.replace("场景一：","场景：").replace("| 序号 | 时间 | 场景 |","| 序号 | 时间 |").replace("秒 | 场景一 |","秒 |")
os.makedirs("/tmp/out",exist_ok=True)
for n,x in ((548,A),(549,B),(550,C)):
    x=x.replace(TALK,"模特眼睛看着镜头；"+FACE) if n==550 else x
    x=lock_wear(x); x=single(x) if n==550 else x
    open(f"/tmp/out/{n}.txt","w",encoding="utf-8").write(x+"\n"); print(n,len(x))
