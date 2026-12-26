# 军绿多口袋加绒马甲：458 骨架，换开头+场景+说话对象（用户 12-23 发）
import sys, os; sys.path.insert(0, os.path.dirname(__file__))
from 拼提示词 import *
MIC=fixed("隐藏麦"); FAST=fixed("快节奏"); CAM=fixed("运镜")
VC=fixed("视觉中心").replace("；画面下面四分之一拍到的只是腿、靴子或地面","")
FACE="模特的脸一直在画面里，对着镜头说话"; TALK="模特眼睛看着镜头，张嘴对着镜头说话"
TOP="画质：用相机拍摄的真实视频，4K高清画质，细节丰富；模特无美颜、无滤镜，脸部皮肤和衣服面料的纹理真实清晰。"
LIGHT="光线明亮，光从拍摄的人身后斜着照过来，照亮模特和衣服；不管镜头怎么动、从哪个角度拍，镜头都不对着太阳、灯和窗户，光一直照在模特和衣服上，画面里没有光晕。"
F="军绿色摇粒绒"
R=action("翻前襟看绒（四色）").replace("米色绒",F)
L=action("翻左边前襟看绒（四色）（未验证 12-10，镜像）").replace("米色绒",F)
UP=action("拉上外套").replace("[胸口 / 下巴]","下巴")
PT="模特用镜头左边那只手的食指依次点一下胸口两个小拉链口袋，再点一下下摆两侧的两个斜拉链口袋，口袋拉链都拉着"
PHONE=action("装手机（马甲下摆口袋，未验证 12-22，照外套侧袋整包改，口袋一开始是拉开的）")
T0=["0-2.5秒","2.5-5秒","5-7.5秒","7.5-10秒","10-12.5秒","12.5-15秒"]
M="中景，头顶到大腿"; O="马甲拉链敞开"; UPD="马甲拉链拉在下巴"
T=T0
def row(n,shot,cam,act,sell,vo): return f"| {n} | {T[n-1]} | {shot} | {cam} | {act} | {sell} | "+("{"+vo+"}" if vo else "无")+" |"
COL="立领立起来贴着下巴，立领翻过来那一面的摇粒绒露出一点。视觉中心是立领"
END="说完笑着点一下头的那一刻，视频结束。视觉中心是模特身上的马甲"
ZIP="拉上以前马甲前面的拉链完全敞开，整条前拉链只有一个拉链头，停在下摆底端；"
def build(t,scene,voice,rows,top,pants,shoe,extra="",zipc=ZIP):
    return "\n".join([t,TOP,"参考图：@=模特；@=军绿色马甲正面；@=马甲内里，严格按照参考图上衣服的细节生成","场景："+scene+LIGHT+VC+CAM,
    f"模特：就是模特参考图里的这个男人，长相不变。模特上身穿一件宽松的{top}长袖圆领卫衣，外面穿军绿色马甲，拉链敞开；下身穿{pants}，裤腿盖到脚踝，脚上穿{shoe}。",
    f"产品：军绿色多口袋加绒马甲：哑光面料，立领，前面一条拉链，拉链只有一个拉链头，没有袖子，长度到胯部；镜头左边胸口一块刺绣标，下面一个竖拉链口袋，镜头右边胸口一个小拉链口袋，下摆两侧各一个斜拉链口袋，位置都和参考图一样；两片前襟翻过来的那一面是一整片{F}，又软又厚，立领翻过来的那一面也是摇粒绒，两片前襟翻过来那一面的下摆各有一个拉链内袋。",
    "道具：无。",
    f"声音：{voice}，音量适中，全片音量不变；{MIC}；美式英语口播，语速偏快，约1.3倍语速；全片只有模特一个人在说话；无背景音乐。",
    "分镜脚本：","| 序号 | 时间 | 景别 | 机位/运镜 | 画面动作 | 展示的卖点 | 口播原文 |"]+rows+[
    "约束：整体动作节奏是正常速度的1.1到1.2倍，"+FAST+extra+zipc+"领口两边的拉链顶端平平地收住；全片只有模特一个人，长相不变；全片只有模特一个人在说话，所有台词都是模特说的；马甲全程是军绿色，和参考图一样不变形；全片出现的字只有马甲胸口刺绣标上的字。"])
OPEN=action("同时撑开两片前襟（未验证 12-23，军绿马甲；458 成片里模特自己多做的动作）")
DOWN=action("拉开外套")
CHEST=action("拉开再拉上胸口竖拉链口袋（未验证 12-23，军绿马甲）")
A=build("方案506-雪地皮卡车尾-撑开前襟开头-军绿色多口袋加绒马甲-15秒","冬天晴朗的白天，雪地边停着一辆红色旧皮卡，后斗板放下来，后斗里放着一个蓝色冰钓桶和两根钓竿，雪地上有车辙和脚印；","五十岁左右的美国男人，声音低沉有劲",[
 row(1,M,"手持，轻轻晃",f"模特穿着长裤和靴子，{O}。{OPEN}；{FACE}。视觉中心是两边的绒","整片加绒","Look inside this vest, thick soft fleece on both sides"),
 row(2,"中景","手持，往前走近",f"{O}。{R}；{FACE}","绒厚","press right into it, that's real warmth on the ice"),
 row(3,"中景","手持，轻轻晃",f"{O}。{L}；{FACE}","两边都有绒、内袋","this side has a zip pocket inside for your phone"),
 row(4,M,"手持，往后退一步",f"{O}。{PT}；{FACE}。视觉中心是马甲上的口袋","四个外口袋","plus one, two, three, four zip pockets outside"),
 row(5,M,"手持，轻轻晃",f"{UP}；{FACE}。视觉中心是立起来的立领","立领","zip it to the chin, wind stays out"),
 row(6,"全身","手持，往后退两步",f"{UPD}。{TALK}，{END}","下单","Ice fishing, hunting, whatever you're into, grab one in my shop."),
],"黑色","深蓝色牛仔长裤","棕色雪地靴")
B=build("方案507-乡村五金店门口-拉开胸袋开头-军绿色多口袋加绒马甲-15秒","冬天晴朗的白天，乡村五金店门口，红色木板门面，门边靠着两把黄色雪铲，木台阶上放着一个蓝色工具箱，地上有残雪和脚印；","三十五岁左右的美国男人，声音爽快",[
 row(1,"中近景，头顶到腰","手持，轻轻晃",f"模特穿着长裤和靴子，{O}。{CHEST}；{FACE}。视觉中心是竖口袋","口袋能用","This chest pocket really opens, so your keys stay put"),
 row(2,M,"手持，往后退一步",f"{O}。模特用食指依次点一下镜头右边胸口的小拉链口袋、下摆两侧的两个斜拉链口袋，口袋拉链都拉着；{FACE}。视觉中心是马甲上的口袋","多口袋","and there's three more, here, here and here"),
 row(3,"中景","手持，往前走近",f"{O}。{R}；{FACE}","加绒","flip it open and it's all thick soft fleece"),
 row(4,"中景","手持，轻轻晃",f"{O}。{L}；{FACE}","两边都有绒、内袋","other side too, with an inner zip pocket for your wallet"),
 row(5,M,"手持，轻轻晃",f"{UP}；{FACE}。视觉中心是立起来的立领","立领","zip it up, warm neck, and your arms move free"),
 row(6,"全身","手持，往后退两步",f"{UPD}。{TALK}，{END}","下单","If you carry a lot every day, get this vest below."),
],"酒红色","深灰色工装长裤","棕色工装靴",extra="马甲口袋里面是黑色口袋布；")
C=build("方案508-后院柴火堆旁-拉到下巴开头-军绿色多口袋加绒马甲-15秒","冬天晴朗的白天，自家后院，一座黄色木屋，墙边整齐码着一堆劈好的木柴，旁边停着一辆红色手推车，地上有木屑和残雪；","四十五岁左右的美国男人，声音温和厚实",[
 row(1,"中近景，头顶到腰","手持，轻轻晃",f"模特穿着长裤和靴子，马甲拉链一开始是敞开的。{UP}，立领立起来；{FACE}。视觉中心是立起来的立领","立领挡风","Wind picks up, zip this vest to the chin, done"),
 row(2,M,"手持，往后退一步",f"{UPD}。{DOWN}；{FACE}。视觉中心是露出来的摇粒绒","拉开露绒","now open it up, the whole inside is fleece"),
 row(3,"中景","手持，往前走近",f"{O}。{R}；{FACE}","加绒","thick, soft, and it goes all the way down"),
 row(4,"中景","手持，轻轻晃",f"{O}。{L}；{FACE}","两边都有绒、内袋","same on this side, plus a zip pocket for your phone"),
 row(5,M,"手持，往后退一步",f"{O}。{PT}；{FACE}。视觉中心是马甲上的口袋","四个外口袋","and one, two, three, four pockets outside"),
 row(6,"全身","手持，往后退两步",f"{O}。{TALK}，{END}","下单","Perfect for yard work all winter, tap below and get yours."),
],"藏蓝色","黑色工装长裤","黑色马丁靴",zipc="马甲敞开的时候前面的拉链完全分开，整条前拉链只有一个拉链头，停在下摆底端；")
os.makedirs("/tmp/out",exist_ok=True)
for n,x in ((506,A),(507,B),(508,C)): open(f"/tmp/out/{n}.txt","w",encoding="utf-8").write(lock_wear(x)+"\n"); print(n,len(x))
