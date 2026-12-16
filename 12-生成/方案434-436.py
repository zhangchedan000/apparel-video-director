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
def CON(k, op, hood, top): return "约束："+FAST+op+f"全片只有模特一个人，长相不变；全片只有模特一个人在说话，所有台词都是模特说的；外套全程是{k}款，和参考图一样不变形；{hood}；红色暗袋在镜头右边那片前襟翻开那一面，拉链一直拉着；全片出现的字只有外套胸口的Logo。"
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

HUG="模特两只手臂在胸前交叉，两只手分别抱住对侧的肩膀，停一下再放下"; unverified("抱臂")
REACH="模特抬起镜头右边那只手臂往上伸直，手掌碰到身边货架最高一层的边，停一下再放下，外套下摆只往上提一点，卫衣一直盖住腰"; unverified("伸手够高处")
CHEST="模特两只手握拳放在胸前，两个手肘一起往后打开，停一下再收回"; unverified("扩胸")

P,S="卡其色工装裤","棕色工装靴"; Z="拉链拉在下巴"
A=build("方案434-雪后公园雪橇坡-黑色款毛里外套-15秒","参考图：@=模特；@=黑色款；@=黑色款前襟短绒毛和红色暗袋",
 "雪后晴朗的冬天上午，天空湛蓝，公园里一个滑雪橇的小坡底下，坡上铺满白雪，远处是挂雪的松树，模特说话时呼出白气；阳光很足，照在模特正面，画面明亮。",
 wear("宝蓝色","黑色",Z,P,S,"搭在背后"),"黑色","黑色",voice("三十岁左右","声音干脆有精神"),[
 row(1,M,"手持，轻轻晃",f"模特穿着{P}和{S}，外套{Z}。{HUG}；{FACE}。视觉中心是肩膀和后背","肩背不紧","Hug your shoulders and feel it, no tightness across the back"),
 row(2,M,"手持，轻轻晃",f"{UNZIP}；{FACE}。视觉中心是拉开的前襟","一拉到底","now unzip it all the way down and look at this lining"),
 row(3,"中景","手持，往前走近",f"{R}；{FACE}","暗袋","dense striped plush plus a hidden red zip pocket on the right"),
 row(4,"中景","手持，轻轻晃",f"{L}；{FACE}","两边都是绒毛","the left side has the same soft, thick plush all the way down"),
 row(5,"近景，领口","手持，轻轻晃",f"{O}。高立领和挡风门襟的边清楚，帽子搭在背后。视觉中心是高立领","高立领"),
 row(6,"全身","手持，往后退两步",f"{O}。{TALK}，说完笑着点一下头的那一刻，视频结束。视觉中心是模特胸口的外套","下单","Black works with any outfit, so grab one before the cold hits."),
], "拉开以后"+OPENST+"；", "帽子一直搭在背后")

P,S="黑色工装裤","黄色工装靴"; H="帽子戴着"
B=build("方案435-五金建材店-蓝色款毛里外套-15秒","参考图：@=模特；@=蓝色款；@=蓝色款短绒毛和红色暗袋",
 "冬天的白天，一家五金建材店，模特身边是一排高货架，货架上摆着橙色的电钻盒子和一摞摞木板，白色灯管照得店里很亮，画面明亮。",
 wear("白色","蓝色",OPENST,P,S,"一开始搭在背后"),"藏蓝色","蓝色",voice("四十岁左右","声音踏实有劲"),[
 row(1,"全身","手持，轻轻晃",f"模特穿着{P}和{S}，外套{O}，帽子搭在背后。{REACH}；{TALK}。视觉中心是抬起的肩膀和袖子","肩膀伸得开","Reach for the top shelf and the shoulders never bind or pull"),
 row(2,"中景","手持，往前走近",f"{L}；{FACE}","短绒毛","flip the left side and it's lined with dense striped plush"),
 row(3,"中景","手持，轻轻晃",f"{R}；{FACE}","暗袋","the right side even hides a red zip pocket for cash and cards"),
 row(4,"近景，腰部","手持，轻轻晃",f"{O}。{POCK}。视觉中心是腰部拉链口袋","拉链侧袋"),
 row(5,M,"手持，往后退一步",f"{O}。{HOOD}；{FACE}。视觉中心是戴好的帽子","帽子","hood up and the toggles let you snug it in fast"),
 row(6,M,"手持，轻轻晃",f"{H}，{O}。{FACE}，说完笑着点一下头的那一刻，视频结束。视觉中心是模特胸口的外套","下单","Navy is built for long cold workdays, pick one up below."),
], "", "帽子戴上以后一直戴着")

P,S="浅蓝色直筒牛仔裤","白色运动鞋"; Z="拉链拉在胸口"
C=build("方案436-机场到达大厅-黑色款毛里外套-15秒","参考图：@=模特；@=黑色款；@=黑色款两片前襟短绒毛",
 "冬天的白天，机场到达大厅，一整面落地窗外是白雪和蓝天，白色地面亮得反光，大厅里很亮，画面明亮。",
 wear("酒红色","黑色",OPENST,P,S,"搭在背后"),"黑色","黑色",voice("三十五岁左右","声音沉稳利落"),[
 row(1,M,"手持，轻轻晃",f"模特穿着{P}和{S}，外套{O}。{CHEST}；{FACE}。视觉中心是打开的肩膀","肩膀不紧","Open up your chest and the shoulders move freely, nothing feels tight"),
 row(2,"中景","手持，往前走近",f"{R}；{FACE}","暗袋","the right side has striped plush and a red zip pocket"),
 row(3,"中景","手持，轻轻晃",f"{L}；{FACE}","两边都是绒毛","and the left side is just as thick and soft to the touch"),
 row(4,M,"手持，往后退一步",f"{UP('胸口')}；{FACE}。视觉中心是立起来的高领","高立领","zip it to the chest and the tall collar stands up clean"),
 row(5,"近景，胸口","手持，往前走近",f"{Z}。挡风门襟盖住拉链，胸口的白色Logo清楚。视觉中心是胸口的Logo","Logo"),
 row(6,"全身","手持，往后退两步",f"{Z}。{TALK}，说完笑着点一下头的那一刻，视频结束。视觉中心是模特胸口的外套","下单","Black looks sharp for travel or work, check it out below."),
], "拉上以前"+OPENST+"；", "帽子一直搭在背后")
os.makedirs("/tmp/out",exist_ok=True)
for n,x in zip(range(434,437),[A,B,C]): open(f"/tmp/out/{n}.txt","w",encoding="utf-8").write(x+"\n"); print(n,len(x))
open("/tmp/out/434-436.txt","w",encoding="utf-8").write("\n\n\n".join([A,B,C])+"\n")
