import sys, os; sys.path.insert(0, os.path.dirname(__file__))
from 拼提示词 import *
VC=fixed("视觉中心"); CAM=fixed("运镜"); QC=fixed("画质约束"); FAST=fixed("快节奏"); MIC=fixed("隐藏麦"); OPENST=fixed("敞开拉链状态")
R=action("CLAW 翻前襟"); L=action("CLAW 翻左边前襟（未验证 12-10，照 CLAW 翻前襟镜像）")
UNZIP=action("拉开外套"); HOOD=action("戴帽子"); UP=lambda to: action("拉上外套").replace("[胸口 / 下巴]", to)
ARMS="模特双臂一起举过头顶，手掌朝前，停一下再放下，外套下摆只往上提一点，卫衣一直盖住腰"
POCK=action("看外套侧袋"); SIDE=action("侧身看版型")
T=["0-2.5秒","2.5-5秒","5-7.5秒","7.5-10秒","10-12.5秒","12.5-15秒"]
HEAD="| 序号 | 时间 | 景别 | 机位/运镜 | 画面动作 | 展示的卖点 | 口播原文 |"
FACE="模特的脸一直在画面里，对着镜头说话"; TALK="模特眼睛看着镜头，张嘴对着镜头说话"
def PROD(c): return f"产品：{c}连帽外套：哑光面料，胸口一个白色小Logo，位置和参考图一样，前面一条挡风门襟盖住拉链，拉链只有一个拉链头，高立领，帽子两边各一个黑色调节扣，两侧腰部各一条竖着的细拉链口袋，长度到胯部；两片前襟翻开那一面是一整片黑色和深棕色竖条纹交替的短绒毛，毛长一到两厘米，又密又软，有一层柔和的丝光；镜头右边那片前襟翻开那一面有一条竖着的红色拉链暗袋。"
def CON(k, op, hood): return "约束："+QC+FAST+op+f"全片只有模特一个人，长相不变；全片只有模特一个人在说话，所有台词都是模特说的；外套全程是{k}款，和参考图一样不变形；{hood}；红色暗袋在镜头右边那片前襟翻开那一面，拉链一直拉着；全片出现的字只有外套胸口的Logo。"
def wear(top, k, zip_, P, S, hood): return f"模特：就是模特参考图里的这个男人，长相不变。模特上身穿一件{top}素面加厚长袖圆领卫衣，宽松，卫衣面料厚实，肚子前面的布面平平整整，袖子到手腕；卫衣外面套着{k}款外套，{zip_}，帽子{hood}；模特下身穿{P}，脚上穿{S}。"
def voice(age, tone): return f"声音：{age}的美国男人，{tone}，音量适中，全片音量不变；{MIC}；美式英语口播，语速偏快；全片只有模特一个人在说话；无背景音乐。"
def row(n, shot, cam, act, sell, line=None): return f"| {n} | {T[n-1]} | {shot} | {cam} | {act} | {sell} | "+("{"+line+"}" if line else "无")+" |"
def build(title, ref, scene, w, c, k, v, rows, op, hood): return "\n".join([title, ref, "场景："+scene+VC+CAM, w, PROD(c), "道具：无。", v, "分镜脚本：", HEAD]+rows+[CON(k, op, hood)])
O="拉链敞开"; M="中景，头顶到大腿"

SPIN="模特双手垂在身体两边，原地慢慢转一整圈，给镜头看外套的侧面和背面，再转回正面"; unverified("原地转一圈")
JOGJ="模特原地小跑四步，两条腿轮流抬起，外套下摆跟着轻轻晃，再站稳"; unverified("原地小跑（外套）")
LUNGEJ="模特把镜头左边那条腿往前迈出一大步，弯膝成弓步，后腿伸直，停一下再收回站直，外套下摆跟着轻轻动"; unverified("弓步（外套）")

P,S="卡其色工装裤","白色运动鞋"; Z="拉链拉在胸口"
A=build("方案425-雪后汽车展厅-蓝色款毛里外套-15秒","参考图：@=模特；@=蓝色款；@=蓝色款短绒毛和红色暗袋",
 "冬天的上午，明亮的汽车展厅里停着红色和黄色的车，光亮的白色地面，天花板挂着红绿相间的圣诞彩带，大玻璃窗外是白雪和蓝天；展厅灯光明亮，画面颜色饱满。",
 wear("墨绿色","蓝色",OPENST,P,S,"搭在背后"),"藏蓝色","蓝色",voice("三十五岁左右","声音沉稳自信"),[
 row(1,"全身","手持，轻轻晃",f"模特穿着{P}和{S}，外套{O}。{SPIN}；{TALK}。视觉中心是外套的背面和侧面","版型","Spin around and this navy shell looks clean from every side"),
 row(2,"中景","手持，往前走近",f"{R}；{FACE}","暗袋","open it and there's striped plush and a red zip pocket"),
 row(3,"中景","手持，轻轻晃",f"{L}；{FACE}","两边都是绒毛","the left side is lined just as thick and soft"),
 row(4,M,"手持，轻轻晃",f"{UP('胸口')}；{FACE}。视觉中心是拉好的外套前片","挡风门襟","zip it to the chest and the storm flap covers the zipper"),
 row(5,"近景，胸口","手持，往前走近",f"{Z}。挡风门襟盖住拉链，胸口的白色Logo清楚。视觉中心是挡风门襟","挡风门襟"),
 row(6,"全身","手持，往后退两步",f"{Z}。{TALK}，说完笑着点一下头的那一刻，视频结束。视觉中心是模特胸口的外套","下单","Navy is the one guys keep coming back for, see it below."),
], "拉上以前"+OPENST+"；", "帽子一直搭在背后")

P,S="浅蓝色直筒牛仔裤","棕色工装靴"; H="帽子戴着"
B=build("方案426-美式餐车餐厅-黑色款毛里外套-15秒","参考图：@=模特；@=黑色款；@=黑色款前襟条纹短绒毛",
 "冬天的上午，一家明亮的美式餐车餐厅，红色皮面卡座，薄荷绿的柜台和高脚凳，黑白格子地面，窗户上贴着雪花和圣诞花环，窗外是白雪；店里灯光明亮，画面颜色饱满。",
 wear("白色","黑色",OPENST,P,S,"一开始搭在背后"),"黑色","黑色",voice("二十多岁","声音轻快有劲"),[
 row(1,"全身","手持，轻轻晃",f"模特穿着{P}和{S}，外套{O}，帽子搭在背后。{JOGJ}；{TALK}。视觉中心是外套的肩膀和下摆","轻便","Jog in place and this warm jacket never feels heavy"),
 row(2,"中景","手持，往前走近",f"{L}；{FACE}","短绒毛","flip the left panel and it's lined with dense striped plush"),
 row(3,"中景","手持，轻轻晃",f"{R}；{FACE}","暗袋","and the right side has a red zip pocket for your wallet"),
 row(4,"全身","手持，往后退两步",f"{O}，帽子搭在背后。模特站稳，双手垂在身体两边；{TALK}。视觉中心是外套的长度","到胯版型","matte black shell and a clean fit at the hip"),
 row(5,M,"手持，往前走近",f"{O}。{HOOD}；{FACE}。视觉中心是戴好的帽子","帽子","hood up and the toggles snug it against the wind"),
 row(6,M,"手持，轻轻晃",f"{H}，{O}。{FACE}，说完笑着点一下头的那一刻，视频结束。视觉中心是模特胸口的外套","下单","Black goes with all your jeans, order it now."),
], "", "帽子戴上以后一直戴着")

P,S="黑色运动长裤","红色运动鞋"
C=build("方案427-雪后大学校园-蓝色款毛里外套-15秒","参考图：@=模特；@=蓝色款；@=蓝色款两片前襟短绒毛",
 "雪后晴朗的冬天下午，天空湛蓝，大学校园里一栋红砖教学楼，白色窗框，路灯柱上挂着紫色和金色的校旗，楼前的松树上缠着彩灯，草坪上盖着白雪，模特说话时呼出白气；阳光照在模特正面，画面明亮，颜色饱满。",
 wear("白色","蓝色",OPENST,P,S,"搭在背后"),"藏蓝色","蓝色",voice("三十岁左右","声音明朗有精神"),[
 row(1,"全身","手持，轻轻晃",f"模特穿着{P}和{S}，外套{O}。{LUNGEJ}；{TALK}。视觉中心是外套的下摆","活动自如","Lunge forward and the jacket moves right with you, nothing pulls tight"),
 row(2,"中景","手持，往前走近",f"{R}；{FACE}","暗袋","the right side opens to striped plush and a red zip pocket"),
 row(3,"中景","手持，轻轻晃",f"{L}；{FACE}","两边都是绒毛","and the left side is the same soft, thick striped plush"),
 row(4,"近景，腰部","手持，轻轻晃",f"{O}。{POCK}。视觉中心是腰部拉链口袋","拉链侧袋"),
 row(5,"全身","手持，往后退两步",f"{O}。{SIDE}；{TALK}。视觉中心是外套侧面的版型","到胯版型","two zip hand pockets and a length that covers your lower back"),
 row(6,M,"手持，往前走近",f"{O}。{FACE}，说完笑着点一下头的那一刻，视频结束。视觉中心是模特胸口的外套","下单","Navy works for every day of the week, pick one up now."),
], "", "帽子一直搭在背后")
os.makedirs("/tmp/out",exist_ok=True)
for n,x in zip(range(425,428),[A,B,C]): open(f"/tmp/out/{n}.txt","w",encoding="utf-8").write(x+"\n"); print(n,len(x))
open("/tmp/out/425-427.txt","w",encoding="utf-8").write("\n\n\n".join([A,B,C])+"\n")
