# 新产品 黑色圆领羊羔绒内里卫衣：551/552 一镜到底，553 分段硬切单场景（用户 12-26 发）
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from 拼提示词 import *
MIC=fixed("隐藏麦"); FAST=fixed("快节奏"); CAM=fixed("运镜")
VC=fixed("视觉中心").replace("；画面下面四分之一拍到的只是腿、靴子或地面","")
FACE="模特的脸一直在画面里，对着镜头说话"; EYE="模特眼睛看着镜头；"+FACE; TALK="模特眼睛看着镜头，张嘴对着镜头说话"
TOP="画质：用相机拍摄的真实视频，4K高清画质，细节丰富；模特无美颜、无滤镜，脸部皮肤和衣服面料的纹理真实清晰。"
LIGHT="光线明亮，光从拍摄的人身后斜着照过来，照亮模特和衣服；不管镜头怎么动、从哪个角度拍，镜头都不对着太阳、灯和窗户，光一直照在模特和衣服上，画面里没有光晕。"
F="奶黄色羊羔绒"
unverified("翻下摆按绒、拉领口露绒、拉袖口、抚平正面、手举翻开下摆的同款（卫衣专用，551–553 首用）")
def HEM(t): return f"模特双手捏住卫衣下摆的罗纹边，往上翻开一个手掌高，翻开的那一面是一整片{F}，{t}T恤盖住肚子；一只手手掌按进{F}里，抓两下"
DOWNH="模特把下摆放回去，罗纹边贴在胯部"
NECK=f"模特用拇指食指捏住罗纹领口的前面，往外拉开两指宽，领口露出一圈{F}，再松手弹回去"
CUFF="模特用拇指食指捏住镜头左边那只袖子的罗纹袖口，往外拉开一指宽，松手弹回去贴住手腕"
PINCH="模特一只手的手掌在胸口的面料上从上往下摸一下，黑色面料干净平整"
SMOOTH="模特双手手掌从胸口往下抚平卫衣正面，黑色面料干净平整"
SIDE="模特往镜头左边侧过身，再转回正面"
M="中景，头顶到大腿"; END="说完笑着点一下头的那一刻，视频结束。视觉中心是模特身上的卫衣"
T=["0-2.5秒","2.5-5秒","5-7.5秒","7.5-10秒","10-12.5秒","12.5-15秒"]
def row(n,shot,cam,act,sell,vo): return f"| {n} | {T[n-1]} | {shot} | {cam} | {act} | {sell} | {{{vo}}} |"
def hrow(n,t,shot,act,sell,vo): return f"| {n} | {t} | {shot} | {act} | {sell} | {{{vo}}} |"
def build(t,scene,voice,rows,tee,pants,shoe,hard=False,extra=""):
    v2="，特写镜头里看不到脸，口播接着说不停" if hard else ""
    cols="| 序号 | 时间 | 景别 | 画面动作 | 展示的卖点 | 口播原文 |" if hard else "| 序号 | 时间 | 景别 | 机位/运镜 | 画面动作 | 展示的卖点 | 口播原文 |"
    pace="模特动作流畅利落，没有慢动作，一个镜头做完马上硬切下一个；口播从第一个字到最后一个字连着说，中间没有停顿；" if hard else FAST
    sc=["场景："+scene+LIGHT,"镜头：全片分段硬切，都在同一个地方拍，每个镜头机位固定、平视，不推不拉，像真人拿着相机拍的，带一点自然的手持感；每个镜头只展示一件事；"+VC] if hard else ["场景："+scene+LIGHT+VC+CAM]
    return "\n".join([t,TOP,"参考图：@=模特；@=黑色卫衣正面；@=卫衣内里，严格按照参考图上衣服的细节生成"]+sc+[
    f"模特：就是模特参考图里的这个男人，长相不变。模特上身贴身穿{tee}长袖T恤，外面穿黑色圆领卫衣；下身穿{pants}，裤腿盖到脚踝，脚上穿{shoe}。",
    f"产品：黑色圆领卫衣：套头款，纯黑色面料，正面干净；领口、袖口、下摆都是黑色罗纹收口，长度到胯部；衣身翻开那一面是一整片{F}，又密又软，领口往外拉开能看到一圈{F}。",
    "道具：无。",
    f"声音：{voice}，音量适中，全片音量不变；{MIC}；美式英语口播，语速偏快，约1.3倍语速{v2}；全片只有模特一个人在说话；无背景音乐。",
    "分镜脚本：",cols]+rows+[
    "约束：整体动作节奏是正常速度的1.1到1.2倍，"+pace+f"全片只有模特一个人，长相不变；每个镜头里模特穿的都是同一套：{tee}长袖T恤、黑色圆领卫衣、{pants}、{shoe}，从第一个镜头到最后一个镜头颜色和款式不变；全片只有模特一个人在说话，所有台词都是模特说的；卫衣外面全程是黑色，衣身翻开那一面全程是{F}，和参考图一样不变形；{extra}画面干净，卫衣正面是纯黑色。"])
A=build("方案551-红色谷仓门前-翻下摆露绒开头-黑色羊羔绒内里卫衣-15秒","冬天晴朗的白天，红色谷仓门前，旁边堆着几捆金黄色干草，地上有残雪和脚印；","五十岁左右的美国男人，声音低沉有劲",[
 row(1,M,"手持，轻轻晃",f"模特穿着长裤和靴子。{HEM('酒红色')}；{FACE}。视觉中心是翻开的{F}","羊羔绒内里","Plain black sweatshirt, right? Now look at the inside"),
 row(2,"中近景，头顶到腰","手持，往前走近",f"{DOWNH}；{NECK}；{FACE}。视觉中心是领口的{F}","领口露绒","that's soft sherpa, you can see it right at the collar"),
 row(3,"中近景，头顶到腰","手持，轻轻晃",f"{CUFF}；{FACE}。视觉中心是罗纹袖口","罗纹袖口","and these ribbed cuffs keep the cold air out"),
 row(4,M,"手持，往后退一步",f"{SMOOTH}；{FACE}。视觉中心是卫衣正面","纯黑百搭","outside it's clean and simple, goes with anything"),
 row(5,"全身","手持，往后退两步",f"{SIDE}；{TALK}。视觉中心是模特身上的卫衣","版型","warm, but it doesn't look puffy at all"),
 row(6,"全身","手持，轻轻晃",f"{TALK}，{END}","下单","If you work outside all winter, get this one, link's below."),
],"酒红色","深蓝色牛仔长裤","棕色工装靴")
B=build("方案552-湖边皮划艇栈道-拉领口露绒开头-黑色羊羔绒内里卫衣-15秒","冬天晴朗的白天，湖边木栈道，旁边放着一条黄色和一条蓝色的皮划艇，木板上有水印和脚印；","四十岁左右的美国男人，声音爽朗",[
 row(1,"中近景，头顶到腰","手持，轻轻晃",f"模特穿着长裤和靴子。{NECK}；{FACE}。视觉中心是领口的{F}","领口露绒","See that at the collar? This sweatshirt is lined with sherpa"),
 row(2,M,"手持，往后退一步",f"{HEM('藏蓝色')}；{FACE}。视觉中心是翻开的{F}","羊羔绒内里","flip it up, thick and soft, front and back"),
 row(3,M,"手持，轻轻晃",f"{DOWNH}；{PINCH}；{FACE}。视觉中心是胸口的面料","纯黑面料","and the outside stays smooth, plain black"),
 row(4,"中近景，头顶到腰","手持，往前走近",f"{CUFF}；{FACE}。视觉中心是罗纹袖口","罗纹袖口","the cuffs sit snug, so no cold wind sneaks in"),
 row(5,"全身","手持，往后退两步",f"{SIDE}；{TALK}。视觉中心是模特身上的卫衣","版型","some days that's all you need, no big heavy coat"),
 row(6,"全身","手持，轻轻晃",f"{TALK}，{END}","下单","Hate bulky jackets? Go grab this one right here."),
],"藏蓝色","深灰色牛仔长裤","棕色徒步靴")
W="模特穿着黑色卫衣和浅蓝色牛仔长裤，"
C=build("方案553-薄荷绿洗衣房-手举翻开下摆开头-黑色羊羔绒内里卫衣-15秒","冬天的白天，自助洗衣房里，一排薄荷绿色的洗衣机，前面放着一个黄色洗衣篮，白色地砖上有几个脚印；","三十五岁左右的美国男人，声音爽快有劲",[
 hrow(1,"0-2.5秒",M,f"模特穿着黑色卫衣、浅蓝色牛仔长裤和运动鞋，双手捏着另一件同款黑色卫衣的下摆举到胸前，下摆往外翻开，一整圈{F}朝着镜头；{EYE}。视觉中心是翻开的{F}","羊羔绒内里","This is the inside of the sweatshirt I'm wearing right now"),
 hrow(2,"2.5-4秒","特写，翻开的下摆",f"视觉中心是{F}。模特身上卫衣的下摆往上翻开着，翻开那一面朝着镜头，墨绿色T恤盖住肚子；模特一只手手掌按进{F}里，按下去陷进去，松手又鼓回来","绒厚","it's sherpa, thick and super soft"),
 hrow(3,"4-5.5秒","特写，领口",f"视觉中心是领口。{NECK}","领口露绒","goes all the way up to the collar"),
 hrow(4,"5.5-7秒","特写，下摆",f"视觉中心是罗纹下摆。卫衣下摆贴在胯部，黑色罗纹清楚","罗纹下摆","ribbed hem holds the heat in"),
 hrow(5,"7-9.5秒",M,f"{W}{SMOOTH[2:]}；{EYE}。视觉中心是卫衣正面","纯黑百搭","no logo, just clean black, so wear it with whatever"),
 hrow(6,"9.5-12秒","全身",f"{W}{SIDE[2:]}；{EYE}。视觉中心是模特身上的卫衣","版型","cozy inside, and still sharp enough to go out"),
 hrow(7,"12-15秒",M,f"{W}{EYE}，{END}","下单","One sweatshirt for the whole winter, tap below and get yours."),
],"墨绿色","浅蓝色牛仔长裤","白色运动鞋",hard=True,extra="另一件同款卫衣只在第一个镜头的模特手里；")
os.makedirs("/tmp/out",exist_ok=True)
for n,x in ((551,A),(552,B),(553,C)): open(f"/tmp/out/{n}.txt","w",encoding="utf-8").write(x+"\n"); print(n,len(x))
