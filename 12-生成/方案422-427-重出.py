import re
import sys, os; sys.path.insert(0, os.path.dirname(__file__))
from 拼提示词 import *
TOP="画质：用相机拍摄的真实视频，4K高清画质，细节丰富；模特无美颜、无滤镜，脸部皮肤和衣服面料的纹理真实清晰。"
VC=fixed("视觉中心"); CAM=fixed("运镜"); QC=fixed("画质约束"); FAST=fixed("快节奏"); MIC=fixed("隐藏麦"); OPENST=fixed("敞开拉链状态")
R=action("CLAW 翻前襟"); L=action("CLAW 翻左边前襟（未验证 12-10，照 CLAW 翻前襟镜像）")
UNZIP=action("拉开外套"); HOOD=action("戴帽子"); UP=lambda to: action("拉上外套").replace("[胸口 / 下巴]", to)
ARMS="模特双臂一起举过头顶，手掌朝前，停一下再放下，外套下摆只往上提一点，卫衣一直盖住腰"
POCK=action("看外套侧袋"); SIDE=action("侧身看版型")
T=["0-2.5秒","2.5-5秒","5-7.5秒","7.5-10秒","10-12.5秒","12.5-15秒"]
HEAD="| 序号 | 时间 | 景别 | 机位/运镜 | 画面动作 | 展示的卖点 | 口播原文 |"
FACE="模特的脸一直在画面里，对着镜头说话"; TALK="模特眼睛看着镜头，张嘴对着镜头说话"
def PROD(c): return f"产品：{c}连帽外套：哑光面料，胸口一个白色小Logo，位置和参考图一样，前面一条挡风门襟盖住拉链，拉链只有一个拉链头，高立领，帽子两边各一个黑色调节扣，两侧腰部各一条竖着的细拉链口袋，长度到胯部；两片前襟翻开那一面是一整片黑色和深棕色竖条纹交替的短绒毛，毛长一到两厘米，又密又软，有一层柔和的丝光；镜头右边那片前襟翻开那一面有一条竖着的红色拉链暗袋；后背那一面是米色小菱形暗纹布，下沿一条红白条纹织带。"
def CON(k, op, hood, top): return "约束："+FAST+op+f"全片只有模特一个人，长相不变；全片只有模特一个人在说话，所有台词都是模特说的；外套全程是{k}款，和参考图一样不变形；前襟翻开那一面的短绒毛、后背那一面的米色小菱形暗纹布和红白条纹织带都只长在外套上；卫衣全程是{top}素面圆领卫衣，领口一圈圆领，胸口平平整整一整片{top}；{hood}；红色暗袋在镜头右边那片前襟翻开那一面，拉链一直拉着；全片出现的字只有外套胸口的Logo。"
def wear(top, k, zip_, P, S, hood): return f"模特：就是模特参考图里的这个男人，长相不变。模特上身穿一件{top}素面加厚长袖圆领卫衣，宽松，卫衣面料厚实，肚子前面的布面平平整整，袖子到手腕；卫衣外面套着{k}款外套，{zip_}，帽子{hood}；模特下身穿{P}，脚上穿{S}。"
def voice(age, tone): return f"声音：{age}的美国男人，{tone}，音量适中，全片音量不变；{MIC}；美式英语口播，语速偏快；全片只有模特一个人在说话；无背景音乐。"
def row(n, shot, cam, act, sell, line=None): return f"| {n} | {T[n-1]} | {shot} | {cam} | {act} | {sell} | "+("{"+line+"}" if line else "无")+" |"
def build(title, ref, scene, w, c, k, v, rows, op, hood):
    top=re.search(r"穿一件(.+?)素面", w).group(1)
    return "\n".join([title, TOP, ref, "场景："+scene+VC+CAM, w, PROD(c), "道具：无。", v, "分镜脚本：", HEAD]+rows+[CON(k, op, hood, top)])
O="拉链敞开"; M="中景，头顶到大腿"

SPIN="模特双手垂在身体两边，原地慢慢转一整圈，给镜头看外套的侧面和背面，再转回正面"; unverified("原地转一圈")
JOGJ="模特原地小跑四步，两条腿轮流抬起，外套下摆跟着轻轻晃，再站稳"; unverified("原地小跑（外套）")
LUNGEJ="模特把镜头左边那条腿往前迈出一大步，弯膝成弓步，后腿伸直，停一下再收回站直，外套下摆跟着轻轻动"; unverified("弓步（外套）")

P,S="深蓝色直筒牛仔裤","棕色工装靴"
A=build("方案422-雪后公园长椅-黑色款毛里外套-15秒","参考图：@=模特；@=黑色款；@=黑色款前襟短绒毛和红色暗袋",
 "雪后晴朗的冬天上午，天空湛蓝，城市公园里一排绿色木长椅，长椅上积着薄雪，远处一座红色凉亭和挂雪的松树，模特说话时呼出白气；阳光很足，照在模特正面，画面明亮。",
 wear("橙色","黑色",OPENST,P,S,"搭在背后"),"黑色","黑色",voice("三十多岁","声音干脆利落"),[
 row(1,M,"手持，轻轻晃",f"模特穿着{P}和{S}，外套{O}。{ARMS}；{FACE}。视觉中心是抬起的肩膀和袖子","活动不卡","Reach up high and this jacket moves right with you, no tight spots"),
 row(2,"中景","手持，往前走近",f"{R}；{FACE}","暗袋","open the right side, striped plush and a red zip pocket"),
 row(3,"中景","手持，轻轻晃",f"{L}；{FACE}","两边都是绒毛","the left side has the same thick, soft striped plush"),
 row(4,"近景，胸口","手持，轻轻晃",f"{O}。胸口的白色Logo和高立领清楚。视觉中心是胸口的Logo","Logo和高领"),
 row(5,"全身","手持，往后退两步",f"{O}。模特站稳，双手垂在身体两边；{TALK}。视觉中心是外套的长度","哑光面料","matte shell, tall collar, and it sits right at the hip"),
 row(6,"全身","手持，轻轻晃",f"{O}。{TALK}，说完笑着点一下头的那一刻，视频结束。视觉中心是模特胸口的外套","下单","If you only buy one warm jacket this winter, make it this one."),
], "", "帽子一直搭在背后")

P,S="黑色直筒牛仔裤","白色运动鞋"; Z="拉链拉在下巴"
B=build("方案423-家居店圣诞装饰区-蓝色款毛里外套-15秒","参考图：@=模特；@=蓝色款；@=蓝色款前襟条纹短绒毛",
 "冬天的白天，一家家居店的圣诞装饰区，货架上摆着红色和金色的圣诞彩球和几个花环，白色地面；店里灯光很亮，画面明亮。",
 wear("红色","蓝色",Z,P,S,"搭在背后"),"藏蓝色","蓝色",voice("四十岁左右","声音温厚有磁性"),[
 row(1,M,"手持，轻轻晃",f"模特穿着{P}和{S}，外套{Z}。{UNZIP}；{FACE}。视觉中心是拉开的前襟","一拉到底","Unzip this navy jacket all the way and check out what's inside"),
 row(2,"中景","手持，往前走近",f"{L}；{FACE}","短绒毛","the left panel is fully lined with dense, soft striped plush"),
 row(3,"中景","手持，轻轻晃",f"{R}；{FACE}","暗袋","and the right side hides a red zip pocket for your cards"),
 row(4,"近景，腰部","手持，轻轻晃",f"{O}。{POCK}。视觉中心是腰部拉链口袋","拉链侧袋"),
 row(5,"全身","手持，往后退两步",f"{O}。{SIDE}；{TALK}。视觉中心是外套侧面的版型","到胯版型","two zip hand pockets outside, and the length stops right at the hip"),
 row(6,M,"手持，往前走近",f"{O}。{FACE}，说完笑着点一下头的那一刻，视频结束。视觉中心是模特胸口的外套","下单","Navy looks sharp with everything, so treat yourself to one today."),
], "拉开以后"+OPENST+"；", "帽子一直搭在背后")

P,S="黑色运动长裤","黄色徒步靴"; H="帽子戴着"
C=build("方案424-雪地露营地-黑色款毛里外套-15秒","参考图：@=模特；@=黑色款；@=两片前襟短绒毛细节",
 "雪后晴朗的冬天上午，天空湛蓝，雪地露营地，松林边搭着一顶橙色帐篷，旁边一张木头野餐桌，地上是白雪，模特说话时呼出白气；阳光很足，照在模特正面，画面明亮。",
 wear("天蓝色","黑色",OPENST,P,S,"一开始搭在背后"),"黑色","黑色",voice("三十岁左右","声音爽朗有精神"),[
 row(1,M,"手持，轻轻晃",f"模特穿着{P}和{S}，外套{O}，帽子搭在背后。{HOOD}；{FACE}。视觉中心是戴好的帽子","帽子","Pull the hood up and the side toggles let you snug it right in"),
 row(2,"中景","手持，往前走近",f"{H}。{L}；{FACE}","绒毛","flip the left side and it's thick striped plush inside"),
 row(3,"中景","手持",f"{H}。{R}；{FACE}","暗袋","plus a red zip pocket tucked into the right panel"),
 row(4,"全身","手持，往后退两步",f"{H}，{O}。模特站稳，双手垂在身体两边；{TALK}。视觉中心是外套的长度和高立领","到胯版型","the tall collar and hip length keep the cold off your neck and back"),
 row(5,"近景，帽子","手持，往前走近",f"{H}，{O}。帽子两边的黑色调节扣清楚，帽子边贴着脸。视觉中心是调节扣","调节扣"),
 row(6,"全身","手持，往后退两步",f"{H}，{O}。{TALK}，说完笑着点一下头的那一刻，视频结束。视觉中心是模特胸口的外套","下单","Built for cold mornings outside, grab yours before it sells out."),
], "", "帽子戴上以后一直戴着")
P,S="卡其色工装裤","白色运动鞋"; Z="拉链拉在胸口"
A2=build("方案425-雪后汽车展厅-蓝色款毛里外套-15秒","参考图：@=模特；@=蓝色款；@=蓝色款短绒毛和红色暗袋",
 "冬天的上午，汽车展厅，白色地面亮得反光，旁边停着一辆红色的车，大玻璃窗外是白雪和蓝天；展厅灯光很亮，画面明亮。",
 wear("墨绿色","蓝色",OPENST,P,S,"搭在背后"),"藏蓝色","蓝色",voice("三十五岁左右","声音沉稳自信"),[
 row(1,"全身","手持，轻轻晃",f"模特穿着{P}和{S}，外套{O}。{SPIN}；{TALK}。视觉中心是外套的背面和侧面","版型","Spin around and this navy shell looks clean from every side"),
 row(2,"中景","手持，往前走近",f"{R}；{FACE}","暗袋","open it and there's striped plush and a red zip pocket"),
 row(3,"中景","手持，轻轻晃",f"{L}；{FACE}","两边都是绒毛","the left side is lined just as thick and soft"),
 row(4,M,"手持，轻轻晃",f"{UP('胸口')}；{FACE}。视觉中心是拉好的外套前片","挡风门襟","zip it to the chest and the storm flap covers the zipper"),
 row(5,"近景，胸口","手持，往前走近",f"{Z}。挡风门襟盖住拉链，胸口的白色Logo清楚。视觉中心是挡风门襟","挡风门襟"),
 row(6,"全身","手持，往后退两步",f"{Z}。{TALK}，说完笑着点一下头的那一刻，视频结束。视觉中心是模特胸口的外套","下单","Navy is the one guys keep coming back for, see it below."),
], "拉上以前"+OPENST+"；", "帽子一直搭在背后")

P,S="浅蓝色直筒牛仔裤","棕色工装靴"; H="帽子戴着"
B2=build("方案426-美式餐车餐厅-黑色款毛里外套-15秒","参考图：@=模特；@=黑色款；@=黑色款前襟条纹短绒毛",
 "冬天的上午，一家美式餐厅，红色皮面卡座，白色柜台和高脚凳，窗户上挂着一个圣诞花环，窗外是白雪；阳光从窗户照进来，店里很亮，画面明亮。",
 wear("白色","黑色",OPENST,P,S,"一开始搭在背后"),"黑色","黑色",voice("二十多岁","声音轻快有劲"),[
 row(1,"全身","手持，轻轻晃",f"模特穿着{P}和{S}，外套{O}，帽子搭在背后。{JOGJ}；{TALK}。视觉中心是外套的肩膀和下摆","轻便","Jog in place and this warm jacket never feels heavy"),
 row(2,"中景","手持，往前走近",f"{L}；{FACE}","短绒毛","flip the left panel and it's lined with dense striped plush"),
 row(3,"中景","手持，轻轻晃",f"{R}；{FACE}","暗袋","and the right side has a red zip pocket for your wallet"),
 row(4,"全身","手持，往后退两步",f"{O}，帽子搭在背后。模特站稳，双手垂在身体两边；{TALK}。视觉中心是外套的长度","到胯版型","matte black shell and a clean fit at the hip"),
 row(5,M,"手持，往前走近",f"{O}。{HOOD}；{FACE}。视觉中心是戴好的帽子","帽子","hood up and the toggles snug it against the wind"),
 row(6,M,"手持，轻轻晃",f"{H}，{O}。{FACE}，说完笑着点一下头的那一刻，视频结束。视觉中心是模特胸口的外套","下单","Black goes with all your jeans, order it now."),
], "", "帽子戴上以后一直戴着")

P,S="黑色运动长裤","红色运动鞋"
C2=build("方案427-雪后大学校园-蓝色款毛里外套-15秒","参考图：@=模特；@=蓝色款；@=蓝色款两片前襟短绒毛",
 "雪后晴朗的冬天下午，天空湛蓝，大学校园里一栋红砖教学楼，楼前扫出一条小路，两边是积雪和挂雪的松树，模特说话时呼出白气；阳光很足，照在模特正面，画面明亮。",
 wear("白色","蓝色",OPENST,P,S,"搭在背后"),"藏蓝色","蓝色",voice("三十岁左右","声音明朗有精神"),[
 row(1,"全身","手持，轻轻晃",f"模特穿着{P}和{S}，外套{O}。{LUNGEJ}；{TALK}。视觉中心是外套的下摆","活动自如","Lunge forward and the jacket moves right with you, nothing pulls tight"),
 row(2,"中景","手持，往前走近",f"{R}；{FACE}","暗袋","the right side opens to striped plush and a red zip pocket"),
 row(3,"中景","手持，轻轻晃",f"{L}；{FACE}","两边都是绒毛","and the left side is the same soft, thick striped plush"),
 row(4,"近景，胸口","手持，往前走近",f"{O}。挡风门襟的边和胸口的白色Logo清楚。视觉中心是胸口的Logo","Logo和门襟"),
 row(5,"全身","手持，往后退两步",f"{O}。模特往前迈一步站稳；{TALK}。视觉中心是外套的长度","到胯版型","two zip hand pockets and a length that covers your lower back"),
 row(6,"全身","手持，轻轻晃",f"{O}。模特双手插进两侧腰部口袋，{TALK}，说完笑着点一下头的那一刻，视频结束。视觉中心是模特胸口的外套","下单","Navy works for every day of the week, pick one up now."),
], "", "帽子一直搭在背后")
os.makedirs("/tmp/out",exist_ok=True)
for n,x in zip(range(422,428),[A,B,C,A2,B2,C2]): open(f"/tmp/out/{n}r.txt","w",encoding="utf-8").write(x+"\n"); print(n,len(x))
open("/tmp/out/422-427r.txt","w",encoding="utf-8").write("\n\n\n".join([A,B,C,A2,B2,C2])+"\n")
