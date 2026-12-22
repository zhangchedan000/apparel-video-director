# 双斜拉链抓绒卫衣：三条同一套卖点，开头不同（用户 12-22 15:20）
import sys, os; sys.path.insert(0, os.path.dirname(__file__))
from 拼提示词 import *
MIC=fixed("隐藏麦"); FAST=fixed("快节奏"); CAM=fixed("运镜")
VC=fixed("视觉中心").replace("；画面下面四分之一拍到的只是腿、靴子或地面","")
FACE="模特的脸一直在画面里，对着镜头说话"; TALK="模特眼睛看着镜头，张嘴对着镜头说话"
TOP="画质：用相机拍摄的真实视频，4K高清画质，细节丰富；模特无美颜、无滤镜，脸部皮肤和衣服面料的纹理真实清晰。"
LIGHT="光线明亮，光从拍摄的人身后斜着照过来，照亮模特和衣服；不管镜头怎么动、从哪个角度拍，镜头都不对着太阳、灯和窗户，光一直照在模特和衣服上，画面里没有光晕。"
T=["0-2.5秒","2.5-5秒","5-7.5秒","7.5-10秒","10-12.5秒","12.5-15秒"]
for u in ("指着数两条斜拉链","拍袖袋","捏抓绒","双臂前伸（卫衣）"): unverified(u)
N="近景，头顶到胸口"; W="中近景，头顶到腰"; M="中景，头顶到大腿"
ZIPS=(N,"模特抬起一只手，食指指一下镜头左边那条斜拉链，再用另一只手的食指指一下镜头右边那条，指尖离拉链两指宽；然后两只手放下，下巴微微抬起","两条斜拉链","双斜拉链")
SLEEVE=(W,"模特把镜头右边那只手臂转向镜头，另一只手的手掌拍一下这只袖子上臂的黑色拉链口袋，口袋拉链拉着，再把手放下","黑色拉链袖袋","袖袋")
FLEECE=(N,"模特用拇指食指捏起胸口正中间的抓绒面料，轻轻搓一下再松开，抓绒又厚又软，松手马上恢复平整","抓绒面料","厚实抓绒")
ARMS=(M,"模特双臂一起往前伸直，停一下，再收回放到身体两边，卫衣下摆一直盖住腰","伸直的手臂和肩膀","肩膀不紧")
CUFF=(W,"模特把镜头左边那只手臂抬到胸前，袖口正对镜头；另一只手的拇指食指捏住袖口往外拉开一指宽，松手后袖口弹回贴住手腕，手臂再放下","袖口","收口不灌风")
CAMS=["手持，轻轻晃","手持，往前走近","手持，轻轻晃","手持，往后退一步","手持，往前走近","手持，往后退两步"]
OPEN1=(N,action("拉开一条斜拉链（未验证 12-22，双斜拉链抓绒卫衣）"),"松开的领口","斜拉链能拉开")
CLOSE1=(N,action("拉回一条斜拉链（未验证 12-22，双斜拉链抓绒卫衣）")+"，左右两条斜拉链对称","左右对称的两条斜拉链","双斜拉链、立领")
def build(no,place,color,scene,pants,shoe,v,order,vos,cta,tee="",state="两条斜拉链全程拉好；"):
    rows=[]
    for i,(a,vo) in enumerate(zip(order,vos)):
        pre=f"模特穿着{pants}和{shoe}。" if i==0 else ""
        rows.append(f"| {i+1} | {T[i]} | {a[0]} | {CAMS[i]} | {pre}{a[1]}；{FACE}。视觉中心是{a[2]} | {a[3]} | "+"{"+vo+"} |")
    rows.append(f"| 6 | {T[5]} | 全身 | {CAMS[5]} | {TALK}，说完笑着点一下头的那一刻，视频结束。视觉中心是模特身上的卫衣 | 下单 | "+"{"+cta+"} |")
    return "\n".join([f"方案{no}-{place}-{color}双斜拉链抓绒卫衣-15秒",TOP,
     f"参考图：@=模特；@={color}卫衣正面，严格按照参考图上衣服的细节生成","场景："+scene+LIGHT+VC+CAM,
     f"模特：就是模特参考图里的这个男人，长相不变。模特上身穿{color}款抓绒卫衣{tee}，下身穿{pants}，裤腿盖到脚踝，脚上穿{shoe}。",
     f"产品：{color}抓绒卫衣，套头穿：立领，领口左右各一条黑色斜拉链，从领口上沿斜着往下到胸口上方，左右对称，两个拉链头都停在最上面；两条拉链中间是一整片平整的抓绒，胸口一条弧形缝线把两条拉链的底端连起来；镜头右边袖子上臂有一块黑色拼接，上面一条竖着的拉链口袋；袖口和下摆是同色收口，长度到胯部。",
     "道具：无。",f"声音：{v[0]}的美国男人，{v[1]}，音量适中，全片音量不变；{MIC}；美式英语口播，语速偏快，约1.3倍语速；全片只有模特一个人在说话；无背景音乐。",
     "分镜脚本：","| 序号 | 时间 | 景别 | 机位/运镜 | 画面动作 | 展示的卖点 | 口播原文 |"]+rows+[
     "约束：整体动作节奏是正常速度的1.1到1.2倍，"+FAST+f"{state}全片只有模特一个人，长相不变；全片只有模特一个人在说话，所有台词都是模特说的；抓绒卫衣从头到尾是{color}款，和参考图一样不变形。"])
A=build(500,"户外射箭场","灰色","冬天晴朗的白天，户外射箭场，后面草捆上立着一排红、黄、蓝色圆环的箭靶，旁边木架上挂着两把弓，地上有残雪和脚印；",
 "卡其色工装长裤","棕色工装靴",("三十五岁左右","声音爽快有劲"),[ZIPS,SLEEVE,FLEECE,ARMS,CUFF],
 ["One zipper, two zippers. You don't see that on a sweatshirt","plus you get a zip pocket right on the sleeve","it's all thick, soft fleece, front to back","you can move in it and nothing pulls","and snug cuffs keep the cold out"],
 "Throw it on by itself or under a coat, get yours below.")
B=build(501,"露营地","军绿色","冬天晴朗的白天，松树林边的露营地，一顶橙色帐篷，旁边一把红色折叠椅和一个蓝色保温箱，地上有残雪和脚印；",
 "黑色工装长裤","棕色徒步靴",("四十岁左右","声音沉稳爽朗"),[SLEEVE,ZIPS,FLEECE,ARMS,CUFF],
 ["This sweatshirt has a zip pocket right here on the sleeve","and two angled zippers on the collar that open up when you're warm","thick, soft fleece from top to bottom","reach, lift, whatever, it moves with you","the cuffs stay snug so no cold gets in"],
 "Pack it for your next camping trip, it's in my shop.")
C=build(502,"室内攀岩馆","黑色","冬天的白天，一家室内攀岩馆，后面的墙上装满红、黄、蓝、绿色的岩点，地上铺着蓝色软垫，软垫上有几个鞋印；",
 "卡其色工装长裤","白色运动鞋",("二十八岁左右","声音轻快"),[OPEN1,CLOSE1,SLEEVE,FLEECE,CUFF],
 ["Getting hot? Just unzip one side and let the air in","cold again? Zip it back up, there's one on each side","you also get a zip pocket on the sleeve","it's thick, soft fleece that feels great on","and the cuffs hug your wrists"],
 "All black goes with anything, so add one to your cart.",
 tee="，里面是一件白色圆领T恤",state="镜头左边那条斜拉链第1段往下拉开一半，第2段拉回最上面，之后一直拉好；镜头右边那条斜拉链全程拉好；")
os.makedirs("/tmp/out",exist_ok=True)
for n,x in ((500,A),(501,B),(502,C)): open(f"/tmp/out/{n}.txt","w",encoding="utf-8").write(x+"\n"); print(n,len(x))
