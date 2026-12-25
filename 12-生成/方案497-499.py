# 军绿多口袋加绒马甲：458 爆款骨架不动，每条只换一样（用户 12-22 15:08 发）
# 497 换开头=内里；498 换开头=装手机（库里实测写法：写简单、道具不写手机、一镜做完）；499 动作同458，换说话对象（干活的人）
import sys, os; sys.path.insert(0, os.path.dirname(__file__))
from 拼提示词 import *
MIC=fixed("隐藏麦"); FAST=fixed("快节奏"); CAM=fixed("运镜")
VC=fixed("视觉中心").replace("；画面下面四分之一拍到的只是腿、靴子或地面","")
FACE="模特的脸一直在画面里，对着镜头说话"; TALK="模特眼睛看着镜头，张嘴对着镜头说话"
TOP="画质：用相机拍摄的真实视频，4K高清画质，细节丰富；模特无美颜、无滤镜，脸部皮肤和衣服面料的纹理真实清晰。"
LIGHT="光线明亮，光从拍摄的人身后斜着照过来，照亮模特和衣服；不管镜头怎么动、从哪个角度拍，镜头都不对着太阳、灯和窗户，光一直照在模特和衣服上，画面里没有光晕。"
DOCK="冬天的白天，湖边的木码头，栏杆上靠着两根钓竿，木板上放着一个红色钓具箱，湖面结了一层薄冰，木板上有脚印；"
SITE="冬天的白天，一处盖房子的工地边上，停着一辆红色皮卡，后斗上放着一个蓝色工具箱，旁边立着两个橙色路锥，地上有车辙和脚印；"
F="军绿色摇粒绒"
R=action("翻前襟看绒（四色）").replace("米色绒",F)
L=action("翻左边前襟看绒（四色）（未验证 12-10，镜像）").replace("米色绒",F)
UP=action("拉上外套").replace("[胸口 / 下巴]","下巴")
PT="模特用镜头左边那只手的食指依次点一下胸口两个小拉链口袋，再点一下下摆两侧的两个斜拉链口袋，口袋拉链都拉着"
PHONE=action("装手机（马甲下摆口袋，未验证 12-22，照外套侧袋整包改，口袋一开始是拉开的）")
T=["0-2.5秒","2.5-5秒","5-7.5秒","7.5-10秒","10-12.5秒","12.5-15秒"]
M="中景，头顶到大腿"; O="马甲拉链敞开"; UPD="马甲拉链拉在下巴"
def row(n,shot,cam,act,sell,vo): return f"| {n} | {T[n-1]} | {shot} | {cam} | {act} | {sell} | "+("{"+vo+"}" if vo else "无")+" |"
COL="立领立起来贴着下巴，立领翻过来那一面的摇粒绒露出一点。视觉中心是立领"
END="说完笑着点一下头的那一刻，视频结束。视觉中心是模特身上的马甲"
def build(t,scene,prop,rows,top,pants,shoe,extra=""):
    return "\n".join([t,TOP,"参考图：@=模特；@=军绿色马甲正面；@=马甲内里，严格按照参考图上衣服的细节生成","场景："+scene+LIGHT+VC+CAM,
    f"模特：就是模特参考图里的这个男人，长相不变。模特上身穿一件宽松的{top}长袖圆领卫衣，外面穿军绿色马甲，拉链敞开；下身穿{pants}，裤腿盖到脚踝，脚上穿{shoe}。",
    f"产品：军绿色多口袋加绒马甲：哑光面料，立领，前面一条拉链，拉链只有一个拉链头，没有袖子，长度到胯部；镜头左边胸口一块刺绣标，下面一个竖拉链口袋，镜头右边胸口一个小拉链口袋，下摆两侧各一个斜拉链口袋，位置都和参考图一样；两片前襟翻过来的那一面是一整片{F}，又软又厚，立领翻过来的那一面也是摇粒绒，两片前襟翻过来那一面的下摆各有一个拉链内袋。",
    "道具："+prop,
    f"声音：四十岁左右的美国男人，声音沉稳，音量适中，全片音量不变；{MIC}；美式英语口播，语速偏快，约1.3倍语速；全片只有模特一个人在说话；无背景音乐。",
    "分镜脚本：","| 序号 | 时间 | 景别 | 机位/运镜 | 画面动作 | 展示的卖点 | 口播原文 |"]+rows+[
    "约束：整体动作节奏是正常速度的1.1到1.2倍，"+FAST+extra+"拉上以前马甲前面的拉链完全敞开，整条前拉链只有一个拉链头，停在下摆底端；领口两边的拉链顶端平平地收住；全片只有模特一个人，长相不变；全片只有模特一个人在说话，所有台词都是模特说的；马甲全程是军绿色，和参考图一样不变形；全片出现的字只有马甲胸口刺绣标上的字。"])
A=build("方案497-湖边木码头-内里开头-军绿色多口袋加绒马甲-15秒",DOCK,"无。",[
 row(1,M,"手持，轻轻晃",f"模特穿长裤和靴子，马甲敞开。{R}；{FACE}。视觉中心是绒","加绒","Open this vest up and it's thick soft fleece all the way down"),
 row(2,"中景","手持，往前走近",f"{O}。{L}；{FACE}","两边都有绒、内袋","this side too, with zip pockets inside for your phone"),
 row(3,M,"手持，往后退一步",f"{O}。{PT}；{FACE}。视觉中心是马甲上的口袋","四个外口袋","then one, two, three, four more on the outside"),
 row(4,M,"手持，轻轻晃",f"{UP}；{FACE}。视觉中心是立起来的立领","立领","zip it to the chin and the fleece collar blocks the wind"),
 row(5,"近景，领口","手持，往前走近",f"{UPD}。{COL}","立领加绒",None),
 row(6,"全身","手持，往后退两步",f"{UPD}。{TALK}，{END}","下单","Great for fishing, hunting or just every day, grab one in my shop."),
],"酒红色","深蓝色牛仔长裤","棕色工装靴")
B=build("方案498-湖边木码头-装手机开头-军绿色多口袋加绒马甲-15秒",DOCK,"无。",[
 row(1,M,"手持，轻轻晃",f"模特穿着长裤和靴子，马甲敞开。镜头右边下摆口袋的拉链一开始是拉开的，袋口里面露出的是黑色口袋布。{PHONE}；{FACE}。视觉中心是口袋","口袋能装","Phone goes in, zip it shut, and it's not falling in the lake"),
 row(2,M,"手持，轻轻晃",f"{O}。模特用食指依次点一下胸口两个小拉链口袋，再点一下镜头左边下摆的斜拉链口袋，口袋拉链都拉着；{FACE}。视觉中心是马甲上的口袋","多口袋","and there's three more zip pockets for everything else"),
 row(3,"中景","手持，往前走近",f"{O}。{R}；{FACE}","加绒","inside it's all thick soft fleece"),
 row(4,"中景","手持，轻轻晃",f"{O}。{L}；{FACE}","两边都有绒、内袋","both sides, and you get inner zip pockets too"),
 row(5,M,"手持，往后退一步",f"{UP}；{FACE}。视觉中心是立起来的立领","立领","zip it to the chin when the wind picks up"),
 row(6,"全身","手持，往后退两步",f"{UPD}。{TALK}，{END}","下单","Load it up and head out, you can get this vest right here."),
],"芥末黄色","黑色工装长裤","棕色徒步靴",extra="马甲口袋里面是黑色口袋布；")
C=build("方案499-工地皮卡旁-对干活的人说-军绿色多口袋加绒马甲-15秒",SITE,"无。",[
 row(1,M,"手持，轻轻晃",f"模特穿着长裤和靴子，{O}。{PT}；{FACE}。视觉中心是马甲上的口袋","多口袋","If you work outside, count these, one, two, three, four zip pockets"),
 row(2,"中景","手持，往前走近",f"{O}。{R}；{FACE}","加绒","thick soft fleece inside for those cold early mornings"),
 row(3,"中景","手持，轻轻晃",f"{O}。{L}；{FACE}","两边都有绒、内袋","this side too, with zip pockets for your wallet"),
 row(4,M,"手持，往后退一步",f"{UP}；{FACE}。视觉中心是立起来的立领","立领","zip it up, the collar covers your neck and your arms stay free"),
 row(5,"近景，领口","手持，往前走近",f"{UPD}。{COL}","立领加绒",None),
 row(6,"全身","手持，往后退两步",f"{UPD}。{TALK}，{END}","下单","Made for the job site and the drive back home, get yours below."),
],"藏蓝色","深灰色工装长裤","黑色工装靴")
os.makedirs("/tmp/out",exist_ok=True)
for n,x in ((497,A),(498,B),(499,C)): open(f"/tmp/out/{n}.txt","w",encoding="utf-8").write(x+"\n"); print(n,len(x))
