# 六色多口袋加绒马甲：双面穿卖点首拍（用户 12-27 确认两面都能穿）；公用部分读 方案518-520.py
import os
HERE=os.path.dirname(os.path.abspath(__file__)); __file__=os.path.join(HERE,"方案554-556.py")
exec(open(os.path.join(HERE,"方案518-520.py"),encoding="utf-8").read().split('G="军绿色摇粒绒"')[0])
FAST=fixed("快节奏"); CAM=fixed("运镜"); EYE="模特眼睛看着镜头；"+FACE
FR=action("双面马甲绒面朝外，翻右边前襟露光面（未验证 12-27）"); FL=action("双面马甲绒面朝外，翻左边前襟露光面（未验证 12-27）")
T=["0-2.5秒","2.5-5秒","5-7.5秒","7.5-10秒","10-12.5秒","12.5-15秒"]
SIDE="模特往镜头左边侧过身，再转回正面"; END="说完笑着点一下头的那一刻，视频结束。视觉中心是模特身上的马甲"
def row(n,shot,cam,act,sell,vo): return f"| {n} | {T[n-1]} | {shot} | {cam} | {act} | {sell} | {{{vo}}} |"
def sr(n,t,shot,act,sell,vo): return f"| {n} | {t} | 场景一 | {shot} | {act} | {sell} | {{{vo}}} |"
def bd(t,c,scene,voice,rows,top,pants,shoe,zipc,start,side,hard=False,extra=""):
    f=c+"摇粒绒"; v2="，特写镜头里看不到脸，口播接着说不停" if hard else ""
    cols="| 序号 | 时间 | 场景 | 景别 | 画面动作 | 展示的卖点 | 口播原文 |" if hard else "| 序号 | 时间 | 景别 | 机位/运镜 | 画面动作 | 展示的卖点 | 口播原文 |"
    pace="模特动作流畅利落，没有慢动作，一个镜头做完马上硬切下一个；口播从第一个字到最后一个字连着说，中间没有停顿；" if hard else FAST
    sc=["场景："+scene+LIGHT,CUT.replace("全片分段硬切，","全片分段硬切，都在同一个地方拍，")] if hard else ["场景："+scene+LIGHT+VC+CAM]
    return "\n".join([t,TOP,f"参考图：@=模特；@={c}马甲正面；@=马甲内里，严格按照参考图上衣服的细节生成"]+sc+[
    f"模特：就是模特参考图里的这个男人，长相不变。模特上身穿一件宽松的{top}长袖圆领卫衣，外面穿{c}双面马甲，{start}；下身穿{pants}，裤腿盖到脚踝，脚上穿{shoe}。",
    f"产品：{c}双面加绒马甲，两面都能穿在外面：立领，前面一条拉链，没有袖子，长度到胯部；光面是哑光面料，镜头左边胸口一块刺绣标，下面一个竖拉链口袋，镜头右边胸口一个小拉链口袋，下摆两侧各一个斜拉链口袋，位置都和参考图一样；绒面是一整片{f}，又软又厚，下摆两侧各一个拉链口袋。",
    "道具：无。",f"声音：{voice}，音量适中，全片音量不变；{MIC}；美式英语口播，语速偏快，约1.3倍语速{v2}；全片只有模特一个人在说话；无背景音乐。","分镜脚本：",cols]+rows+[
    "约束：整体动作节奏是正常速度的1.1到1.2倍，"+pace+zipc+f"领口两边的拉链顶端平平地收住；全片只有模特一个人，长相不变；全片只有模特一个人在说话，所有台词都是模特说的；马甲两面全程都是{c}，和参考图一样不变形；{side}；{extra}全片出现的字只有光面胸口刺绣标上的字。"])
g="军绿色摇粒绒"; OUT="马甲绒面朝外，拉链敞开"; IN="马甲光面朝外，拉链敞开"; INZ="马甲光面朝外，拉链拉在下巴"
A=bd("方案554-复古理发店门口-一切镜头换面开头-军绿色双面加绒马甲-15秒","军绿色","冬天晴朗的白天，复古理发店门口，蓝色木门，门边摆着一把红色皮椅，地上有残雪和脚印；","四十岁左右的美国男人，声音爽朗",[
 sr(1,"0-2秒",M,f"模特穿着长裤和靴子，{OUT}，外面是一整片{g}；模特一只手的手掌在胸前的绒上按两下；{EYE}。视觉中心是马甲外面的绒","绒面能穿","This is one vest, not two, fleece on the outside"),
 sr(2,"2-4秒",M,f"{IN}，模特站在同一个位置、同样的站姿；{EYE}。视觉中心是模特身上的马甲","光面也能穿","now flip it, clean and smooth"),
 sr(3,"4-6.5秒",M,f"{IN}。{PT}；{EYE}。视觉中心是光面上的口袋","四个外口袋","this side gives you one, two, three, four zip pockets"),
 sr(4,"6.5-8秒","特写，胸前的绒",f"视觉中心是{g}。{OUT}；模特一只手手掌按进胸前的{g}里，按下去陷进去，松手又鼓回来","绒厚","that side's all thick, soft fleece"),
 sr(5,"8-10秒","中近景，头顶到腰",f"{UP}，马甲光面朝外；{EYE}。视觉中心是立起来的立领","立领挡风","zip it up when the wind kicks in"),
 sr(6,"10-12秒","全身",f"{INZ}。{SIDE}；{EYE}。视觉中心是模特身上的马甲","版型","work on Friday, fire pit on Saturday"),
 sr(7,"12-15秒",M,f"{INZ}。{EYE}，{END}","下单","Two looks, one price, six colors, tap below and get yours."),
],"酒红色","深蓝色牛仔长裤","棕色工装靴","马甲敞开的时候前面的拉链完全敞开，整条前拉链只有一个拉链头，停在下摆底端；","拉链敞开","第1、4段绒面朝外，其他几段光面朝外",hard=True)
n_="深蓝色摇粒绒"
B=bd("方案555-雪后葡萄园-绒面朝外翻开露光面开头-深蓝色双面加绒马甲-15秒","深蓝色","冬天晴朗的白天，雪后的葡萄园，一排排葡萄架，旁边停着一辆红色拖拉机，地上放着两个蓝色木桶，地上有残雪和脚印；","五十岁左右的美国男人，声音低沉有劲",[
 row(1,"中景","手持，轻轻晃",f"模特穿着长裤和靴子，{OUT}。{FR}；{FACE}。视觉中心是翻开的光面","双面穿","Fleece on the outside, and look, a whole other side in here"),
 row(2,"中景","手持，往前走近",f"{OUT}。{FL}；{FACE}","另一面有口袋","smooth shell with zip pockets, so wear it either way"),
 row(3,"中近景，头顶到腰","手持，轻轻晃",f"{OUT}。模特一只手的手掌按进胸前的{n_}里，按下去陷进去，松手又鼓回来；{FACE}。视觉中心是{n_}","绒厚","this side is thick, soft, and really warm"),
 row(4,M,"手持，往后退一步",f"{OUT}。模特用食指依次点一下绒面下摆两侧的两个拉链口袋，口袋拉链都拉着；{FACE}。视觉中心是绒面上的口袋","绒面也有口袋","and there are zip pockets on the fleece side too"),
 row(5,"全身","手持，往后退两步",f"{OUT}。{SIDE}；{TALK}。视觉中心是模特身上的马甲","手臂活动自如","no sleeves, so your arms move free all day"),
 row(6,"全身","手持，轻轻晃",f"{OUT}。{TALK}，{END}","下单","It's like getting two vests, grab one in my shop."),
],"芥末黄色","黑色工装长裤","棕色徒步靴","马甲前面的拉链全程完全敞开，整条前拉链只有一个拉链头，停在下摆底端；","绒面朝外，拉链敞开","全程绒面朝外")
b="黑色摇粒绒"
HB="模特双手举着衣架上的另一件同款黑色马甲放在胸前，这件绒面朝外，露出一整片黑色摇粒绒"
C=bd("方案556-球馆更衣室-两面并排看开头-黑色双面加绒马甲-15秒","黑色","冬天的白天，球馆更衣室里，一整排红、黄、蓝色的储物柜，前面一条木长凳，橡胶地垫上有水印；","三十五岁左右的美国男人，声音爽快有劲",[
 sr(1,"0-2.5秒",M,f"模特穿着长裤和运动鞋，身上的{IN}。{HB}；{EYE}。视觉中心是手里那件的绒面","双面穿","Same exact vest, just flipped inside out, you can wear both sides"),
 sr(2,"2.5-4秒","特写，翻开的前襟",f"视觉中心是{b}。{IN}，镜头左边那片前襟翻开着，翻开那一面朝着镜头；模特一只手手掌平平地按进{b}里，按下去陷进去，松手又鼓回来","绒厚","this side is thick fleece"),
 sr(3,"4-5.5秒","特写，下摆口袋",f"视觉中心是斜拉链口袋。{IN}。镜头左边下摆的斜拉链口袋在画面中间，口袋拉链拉着，模特的手不碰口袋","光面口袋","this side's a clean shell"),
 sr(4,"5.5-8秒",M,f"{IN}。{PT}；{EYE}。视觉中心是光面上的口袋","四个外口袋","with one, two, three, four zip pockets"),
 sr(5,"8-10秒","中近景，头顶到腰",f"{UP}，马甲光面朝外；{EYE}。视觉中心是立起来的立领","立领挡风","zip it to the chin on cold days"),
 sr(6,"10-12秒","全身",f"{INZ}。{SIDE}；{EYE}。视觉中心是模特身上的马甲","版型","fits easy over a hoodie or sweatshirt"),
 sr(7,"12-15秒",M,f"{INZ}。{HB}；{EYE}，说完笑着点一下头，视频结束。视觉中心是手里那件的绒面","下单","Pay for one, wear it two ways, go get yours right here."),
],"墨绿色","深灰色牛仔长裤","白色运动鞋",ZUP,"光面朝外，拉链敞开","模特身上那件全程光面朝外",hard=True,extra="另一件绒面朝外的同款只在模特手里的衣架上，拉链敞开；")
os.makedirs("/tmp/out",exist_ok=True)
for n,x in ((554,A),(555,B),(556,C)): x=lock_wear(x).replace("| 序号 | 时间 | 场景 |","| 序号 | 时间 |").replace("秒 | 场景一 |","秒 |"); open(f"/tmp/out/{n}.txt","w",encoding="utf-8").write(x+"\n"); print(n,len(x))
