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
def PROD(c): return f"产品：{c}立领棉马甲：哑光面料，横向一道道绗线鼓包，又厚又蓬，立领，前面一条拉链，拉链只有一个拉链头，两侧腰部各一个斜开的拉链口袋，长度到胯部，没有袖子；两片前襟翻开那一面是黑色亮面的绗线内衬，有一个内贴袋，位置和参考图一样。"
def CON(k, op, hood, top): return "约束："+FAST+op+f"全片只有模特一个人，长相不变；全片只有模特一个人在说话，所有台词都是模特说的；马甲全程是{k}款，和参考图一样不变形；全片出现的字只有马甲上本来有的。"
def wear(top, k, zip_, P, S, hood): return f"模特：就是模特参考图里的这个男人，长相不变。模特上身穿一件{top}素面加厚长袖圆领卫衣，宽松，卫衣面料厚实，肚子前面的布面平平整整，袖子到手腕；卫衣外面套着{k}款马甲，{zip_}；模特下身穿{P}，脚上穿{S}。"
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
CHEST="模特两只手握拳放在胸前，两个手肘一起往后打开，停一下再收回"; unverified("扩胸")
CIRCLE="模特两只手臂伸直，从前往后画一个大圈，再放回身体两边"; unverified("甩臂转肩")
HANDS="模特双手插进两侧腰部的拉链口袋，停一下再拿出来"
PRESS="模特用镜头右边那只手的手掌按一下胸前的一道鼓包，松开后鼓包马上弹回来"; unverified("按鼓包")
FLIPV="模特用镜头右边那只手捏住镜头右边那片前襟的边缘往外翻开一个手掌宽，露出翻开那一面的黑色亮面绗线内衬；然后把前襟放回去"; unverified("翻马甲前襟")
POCKV="镜头推近到镜头左边那个腰部口袋，口袋拉链拉着，横向的绗线鼓包清楚，模特的手不碰口袋"
O="拉链敞开"
OPENV=OPENST.replace("外套","马甲")
FLIPL="模特用镜头左边那只手捏住镜头左边那片前襟的边缘往外翻开一个手掌宽，露出翻开那一面的黑色亮面绗线内衬；然后把前襟放回去"

PINCH="模特用镜头右边那只手的拇指食指捏住马甲下摆的边，轻轻捏一下再松开，看得出马甲有一指厚"; unverified("捏下摆看厚度")
REF="参考图：@=模特；@=黑色马甲正面，是这件马甲穿在外面的样子，黑色立领、横向绗线鼓包、腰部两个斜开拉链口袋；@=黑色马甲翻开内衬，是同一件马甲把前襟翻开后看到的那一面，黑色亮面绗线内衬"

P,S="卡其色工装裤","棕色工装靴"; Z="马甲拉链拉在胸口"
REF="参考图：@=模特；@=黑色马甲正面；@=黑色马甲内衬，严格按照参考图上衣服的细节生成"
WALK="模特双手插进两侧腰部口袋，往镜头这边走三步再站定，马甲下摆一直停在胯部"; unverified("插兜走过来（马甲）")
TIE="模特弯腰，用两只手把镜头左边那只靴子的鞋带拉紧，再站直"; unverified("弯腰系鞋带（马甲）")
SITB="模特坐到身后的木长椅上，再站起来站稳，马甲胸前的鼓包跟着轻轻弯一下"; unverified("坐下站起（马甲）")
Z="拉链拉在胸口"

P,S="深蓝色直筒牛仔裤","棕色工装靴"
A=build("方案461-冬季集市热可可摊旁-黑色棉马甲-15秒",REF,
 "冬天的白天，户外冬季集市的热可可摊旁，木摊上摆着保温桶和一摞纸杯，摊顶挂着一串彩灯，地上有脚印和化开的雪水；光线明亮，太阳从镜头左边斜着照过来。",
 wear("墨绿色","黑色",Z,P,S,""),"黑色","黑色",voice("三十岁左右","声音爽快"),[
 row(1,"全身","手持，往后退两步",f"模特穿着{P}和{S}，马甲{Z}。{WALK}；{TALK}。视觉中心是马甲的版型","版型","Walk around all day and this vest stays right where it should"),
 row(2,M,"手持，轻轻晃",f"{UNZIP}；{FACE}。视觉中心是拉开的前襟","一拉到底","unzip it and look at the lining inside"),
 row(3,M,"手持，往前走近",f"{O}。{FLIPV}；{FACE}。视觉中心是黑色亮面内衬","内衬","smooth quilted lining on the right side"),
 row(4,M,"手持，轻轻晃",f"{O}。{FLIPL}；{FACE}。视觉中心是黑色亮面内衬","内贴袋","and the left side has an inner pocket for your phone"),
 row(5,M,"手持，往后退一步",f"{UP('胸口')}；{FACE}。视觉中心是胸前的鼓包","保暖","zip it back up and the puffy panels lock the warmth in"),
 row(6,"近景，胸口","手持，往前走近",f"{Z}。胸前一道道横向绗线鼓包又厚又蓬；{FACE}，说完笑着点一下头的那一刻，视频结束。视觉中心是胸前的鼓包","下单","Black goes with every hoodie, tap the cart and grab one."),
], "拉开以后"+OPENV+"；", "")

P,S="卡其色工装裤","黑色马丁靴"
B=build("方案462-自助洗车房-黑色棉马甲-15秒",REF,
 "冬天的白天，一间自助洗车房，墙上挂着高压水枪，地上有一摊摊水迹，旁边停着一辆刚洗完的车；店里灯光明亮，门外的光从镜头右边照进来。",
 wear("酒红色","黑色",Z,P,S,""),"黑色","黑色",voice("三十五岁左右","声音踏实"),[
 row(1,"全身","手持，轻轻晃",f"模特穿着{P}和{S}，马甲{Z}。{TIE}；站直后{TALK}。视觉中心是马甲的下摆","贴身不翘","Bend down to tie your boots and the vest moves right with you"),
 row(2,M,"手持，往前走近",f"{Z}。{PINCH}；{FACE}。视觉中心是马甲下摆","厚度","pinch the hem and you can feel how thick the fill is"),
 row(3,"全身","手持，往后退两步",f"{Z}。{SIDE}；{TALK}。视觉中心是马甲侧面的版型","版型","from the side it's a clean cut that stops at the hip"),
 row(4,M,"手持，往前走近",f"{UP('下巴')}；{FACE}。视觉中心是立起来的立领","立领","zip it to the chin and the stand collar blocks the wind"),
 row(5,"近景，领口","手持，轻轻晃","拉链拉在下巴。立领立起来贴着下巴，拉链拉到顶。视觉中心是立领","立领挡风"),
 row(6,"全身","手持，往后退两步",f"拉链拉在下巴。{TALK}，说完笑着点一下头的那一刻，视频结束。视觉中心是模特胸口的马甲","下单","Warm, light and easy to layer, get this black vest today."),
], "", "")

P,S="黑色工装裤","棕色徒步靴"
C=build("方案463-社区活动中心门口长椅-黑色棉马甲-15秒",REF,
 "冬天的白天，社区活动中心门口，门边一张木长椅，墙上贴着社区活动海报，台阶上撒着融雪盐，有几个脚印；光线明亮，太阳从镜头左边斜着照过来。",
 wear("芥末黄色","黑色",OPENV,P,S,""),"黑色","黑色",voice("二十多岁","声音轻快"),[
 row(1,"全身","手持，轻轻晃",f"模特穿着{P}和{S}，马甲{O}。{SITB}；{TALK}。视觉中心是胸前的鼓包","不堆不顶","Sit down, stand up, and the panels never bunch up on you"),
 row(2,M,"手持，往前走近",f"{O}。{PRESS}；{FACE}。视觉中心是胸前的鼓包","厚实回弹","press the puffer and it springs right back"),
 row(3,M,"手持，轻轻晃",f"{O}。{FLIPV}；{FACE}。视觉中心是黑色亮面内衬","内衬","flip the right side open and there's a smooth quilted lining inside"),
 row(4,M,"手持，轻轻晃",f"{O}。{FLIPL}；{FACE}。视觉中心是黑色亮面内衬","内贴袋","and the left side has an inner pocket for your keys and cards"),
 row(5,"近景，腰部","手持，往前走近",f"{O}。{POCKV}。视觉中心是腰部拉链口袋","拉链口袋"),
 row(6,"全身","手持，往后退两步",f"{O}。{TALK}，说完笑着点一下头的那一刻，视频结束。视觉中心是模特胸口的马甲","下单","It layers over anything you own, so pick up the black one below."),
], "", "")
os.makedirs("/tmp/out",exist_ok=True)
for n,x in zip(range(461,464),[A,B,C]): open(f"/tmp/out/{n}.txt","w",encoding="utf-8").write(x+"\n"); print(n,len(x))
open("/tmp/out/461-463.txt","w",encoding="utf-8").write("\n\n\n".join([A,B,C])+"\n")
