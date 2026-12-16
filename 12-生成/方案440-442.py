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

CIRCLE="模特两只手臂伸直，从前往后画一个大圈，再放回身体两边，外套下摆只往上提一点，卫衣一直盖住腰"; unverified("甩臂转肩")
WHEEL="模特两只手臂往前伸直，两只手握拳放在胸前一臂远的地方，像握着方向盘，停一下再放下"; unverified("双臂前伸")
BACK="模特两只手在背后交握，往后往上抬起一点，肩膀打开，停一下再放下"; unverified("背后交握")

P,S="卡其色工装裤","棕色工装靴"; Z="拉链拉在下巴"
A=build("方案440-雪后小区停车场-蓝色款毛里外套-15秒","参考图：@=模特；@=蓝色款；@=蓝色款前襟短绒毛和红色暗袋",
 "雪后晴朗的冬天上午，天空湛蓝，小区的停车场，旁边停着一辆红色皮卡，路边堆着扫开的白雪，模特说话时呼出白气；阳光很足，照在模特正面，画面明亮。",
 wear("白色","蓝色",OPENST,P,S,"搭在背后"),"藏蓝色","蓝色",voice("三十多岁","声音爽朗有劲"),[
 row(1,"全身","手持，轻轻晃",f"模特穿着{P}和{S}，外套{O}。{CIRCLE}；{TALK}。视觉中心是转动的肩膀","肩膀灵活","Swing your arms all the way around and the shoulders never feel tight"),
 row(2,"中景","手持，往前走近",f"{R}；{FACE}","暗袋","open the right side to striped plush and a red zip pocket"),
 row(3,"中景","手持，轻轻晃",f"{L}；{FACE}","两边都是绒毛","the left side is lined the same, soft and dense"),
 row(4,M,"手持，轻轻晃",f"{UP('下巴')}；{FACE}。视觉中心是立起来的高领","高立领","zip it to the chin and that tall collar blocks the wind"),
 row(5,"近景，领口","手持，往前走近",f"{Z}。高立领立起来贴着下巴，挡风门襟盖住拉链。视觉中心是高立领","挡风门襟"),
 row(6,"全身","手持，往后退两步",f"{Z}。{TALK}，说完笑着点一下头的那一刻，视频结束。视觉中心是模特胸口的外套","下单","Navy is easy to wear every single day, check it out in my shop."),
], "拉上以前"+OPENST+"；", "帽子一直搭在背后")

P,S="黑色运动长裤","白色运动鞋"; Z="拉链拉在胸口"
B=build("方案441-滑雪场雪具租赁店-黑色款毛里外套-15秒","参考图：@=模特；@=黑色款；@=黑色款两片前襟短绒毛",
 "冬天的白天，滑雪场的雪具租赁店，墙上挂着一排红色、黄色、蓝色的雪板，木头柜台，大窗户外是雪道；店里灯光很亮，画面明亮。",
 wear("墨绿色","黑色",Z,P,S,"搭在背后"),"黑色","黑色",voice("二十多岁","声音轻快有朝气"),[
 row(1,M,"手持，轻轻晃",f"模特穿着{P}和{S}，外套{Z}。{WHEEL}；{FACE}。视觉中心是伸出去的手臂和肩膀","后背不绷","Reach forward like you're driving and the back never pulls tight"),
 row(2,M,"手持，轻轻晃",f"{UNZIP}；{FACE}。视觉中心是拉开的前襟","一拉到底","unzip it all the way and check out the lining"),
 row(3,"中景","手持，往前走近",f"{L}；{FACE}","短绒毛","the left side is covered in thick striped plush"),
 row(4,"中景","手持，轻轻晃",f"{R}；{FACE}","暗袋","and the right side adds a red zip pocket for your pass and cash"),
 row(5,"近景，腰部","手持，轻轻晃",f"{O}。{POCK}。视觉中心是腰部拉链口袋","拉链侧袋"),
 row(6,"全身","手持，往后退两步",f"{O}。模特双手插进两侧腰部口袋，{TALK}，说完笑着点一下头的那一刻，视频结束。视觉中心是模特胸口的外套","下单","Black goes from the slopes to the city, so grab one today."),
], "拉开以后"+OPENST+"；", "帽子一直搭在背后")

P,S="深蓝色直筒牛仔裤","黄色徒步靴"; H="帽子戴着"
C=build("方案442-雪后橄榄球场看台-蓝色款毛里外套-15秒","参考图：@=模特；@=蓝色款；@=蓝色款短绒毛内里",
 "雪后晴朗的冬天下午，天空湛蓝，高中橄榄球场的看台边，一排排红色座椅，球场草坪上盖着白雪，模特说话时呼出白气；阳光很足，照在模特正面，画面明亮。",
 wear("芥末黄色","蓝色",OPENST,P,S,"一开始搭在背后"),"藏蓝色","蓝色",voice("三十五岁左右","声音温厚稳重"),[
 row(1,M,"手持，轻轻晃",f"模特穿着{P}和{S}，外套{O}，帽子搭在背后。{BACK}；{FACE}。视觉中心是打开的肩膀","肩膀不紧","Clasp your hands behind you and the shoulders open right up"),
 row(2,"中景","手持，往前走近",f"{R}；{FACE}","暗袋","flip the right side, soft striped plush and a hidden red pocket"),
 row(3,"中景","手持，轻轻晃",f"{L}；{FACE}","两边都是绒毛","and the left panel has the same warm plush all the way down"),
 row(4,"近景，胸口","手持，轻轻晃",f"{O}，帽子搭在背后。胸口的白色Logo和高立领清楚。视觉中心是胸口的Logo","Logo"),
 row(5,M,"手持，往后退一步",f"{O}。{HOOD}；{FACE}。视觉中心是戴好的帽子","帽子","hood up and the toggles keep it snug when the wind picks up"),
 row(6,"全身","手持，往后退两步",f"{H}，{O}。{TALK}，说完笑着点一下头的那一刻，视频结束。视觉中心是模特胸口的外套","下单","This navy jacket is game day ready, order it before kickoff."),
], "", "帽子戴上以后一直戴着")
os.makedirs("/tmp/out",exist_ok=True)
for n,x in zip(range(440,443),[A,B,C]): open(f"/tmp/out/{n}.txt","w",encoding="utf-8").write(x+"\n"); print(n,len(x))
open("/tmp/out/440-442.txt","w",encoding="utf-8").write("\n\n\n".join([A,B,C])+"\n")
