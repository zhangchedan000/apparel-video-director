import sys, os, re; sys.path.insert(0, os.path.dirname(__file__))
from 拼提示词 import *
SHOE="深棕色皮质系带工装靴"; PANTS="深靛蓝色直筒长牛仔裤"
def head(title):
    return "\n".join([title, refs("黑色"), "模特：就是模特参考图里的这个男人，长相不变。", fixed("1"), fixed("2")])
def tail(): return fixed("4") + fixed("4b").replace("[鞋]", SHOE) + fixed("5") + fixed("6").replace("[鞋]", SHOE)
MID=framing("中景"); MCU=framing("中近景"); FULL=framing("全身")
FUR=block("## 长毛质感句")
PROD=card("CLAW毛里外套.md","产品段","黑色")
def con(state):
    return block("## 约束通用句").replace("[状态]", state).replace("[产品]", card("CLAW毛里外套.md","约束专属句","黑色")).replace("[产品自带的字]","外套胸口的Logo")
ZIP=lambda to: action("CLAW 拉上外套").replace("[胸口就停住，挡风门襟盖住拉链，领口敞开着 / 下巴就停住，挡风门襟盖住拉链，高立领立起来贴住下巴]",
    "胸口就停住，挡风门襟盖住拉链，领口敞开着" if to=="胸口" else "下巴就停住，挡风门襟盖住拉链，高立领立起来贴住下巴")
OPEN=lambda c: fixed("敞开状态").replace("[酒红色]", c)

# ===== 方案374：362 骨架（翻前襟 → 拉到胸口 → 侧身 → 口袋 → 全身 → 结尾）=====
unverified("敞开状态句（外套敞开的镜头写卫衣前胸，防内搭消失）")
unverified("开口说句（中景 / 全身台词前）")
A = f"""{head("方案374-雪地红色邮筒木栅栏-黑色款毛里外套-15秒")}
场景：严冬晴天的上午，天空湛蓝。一片白雪地上，一排刷成白色的木栅栏，栅栏前立着一个亮红色的乡村邮筒，邮筒顶上积着白雪；远处是一排深绿色松树。阳光从镜头这边照过来，照在模特正面。画面里只有模特一个人；邮筒和栅栏都是纯色的表面。全片15秒，由6个短镜头硬切组成，每个镜头只做一件事，换景别靠切镜头。{tail()}

模特神态：模特表情放松，肩膀和头跟着说话轻轻动，偶尔点一下头；有脸的镜头里，眼睛大部分时间看着镜头，正常眨眼；低头看外套时眼睛跟着手，再抬眼看回镜头；整条像出门取信时跟邻居聊新外套，语气随意，说到长毛时眼睛一亮。

{wear("酒红色", "黑色款外套，帽子一直软软地搭在背后", PANTS, SHOE)}

道具：邮筒和栅栏全程在原地。

{PROD}

{shot(1)}{MCU}，镜头固定，{OPEN("酒红色")}，外套的帽子搭在模特背后。{action("CLAW 翻前襟")}；{FUR}；翻开时模特低头看一眼长毛，前襟放回去以后抬眼看着镜头笑一下，{say("Who knew this plain black jacket hides long striped fur, black and deep brown.")}视觉中心是翻开的长毛。
{shot(2)}{MID}，镜头固定，外套的帽子搭在模特背后。一开始{OPEN("酒红色")}。{ZIP("胸口")}；模特轻轻点一下头，{say("Zip it to the chest and it looks clean and simple again.", wide=True)}视觉中心是拉好的外套前片。
{shot(3)}{MID}，镜头固定，拉链头一直停在胸口，外套的帽子搭在模特背后。模特肩膀放松，身体转向镜头左边大约四十五度，让侧面对着镜头，再转回正面对着镜头，转回来时歪一下头，{say("Not bulky at all, and it sits right at the hip.", wide=True)}视觉中心是外套侧面的版型。
{shot(4)}镜头左边那个腰部口袋的近景，画面下半部分留给手和衣服下摆，镜头固定，拉链头一直停在胸口。镜头左边那只手的食指从口袋拉链的顶端往下划到底部，口袋拉链一直拉着，这只手放下。视觉中心是这条细拉链口袋。
{shot(5)}{FULL}，镜头固定，红色邮筒在模特身边，拉链头一直停在胸口，外套的帽子搭在模特背后。模特穿着{PANTS}和{SHOE}，往前迈一步，肩膀放松，笑着{say("Slim zip pockets on both sides, great with jeans and boots.", wide=True)}视觉中心是模特整个人。
{shot(6)}{MCU}，镜头固定，拉链头一直停在胸口，两边前襟合着，外套的帽子搭在模特背后，红色邮筒在模特身后。模特{say("Hit the orange cart before the cold sets in.")}说完嘴角一扬、点一下头的那一刻，视频结束。视觉中心是模特胸口的黑色外套。

{fixed("11")}

{con("拉链在镜头二以前完全敞开，镜头二拉到胸口就停住，以后一直停在胸口，只拉上一次，拉上以后前襟一直合着，外套不穿模；帽子全程软软地搭在背后，形状不变；")}"""
RA = report()

# ===== 方案375：361 骨架（翻前襟 → 拉到下巴 → 戴帽 → 收帽绳 → 口袋 → 全身 → 结尾）=====
unverified("敞开状态句（外套敞开的镜头写卫衣前胸，防内搭消失）")
unverified("开口说句（中景 / 全身台词前）")
B = f"""{head("方案375-雪地黄色拖拉机-黑色款毛里外套-15秒")}
场景：严冬晴天的上午，天空湛蓝。一片白雪地上停着一辆亮黄色的小拖拉机，车顶和轮子上积着白雪；模特站在拖拉机前面的白雪地上；远处是一排深绿色松树。阳光从镜头这边照过来，照在模特正面。画面里只有模特一个人；拖拉机是纯色的表面。全片15秒，由7个短镜头硬切组成，每个镜头只做一件事，换景别靠切镜头。{tail()}

模特神态：模特表情放松，头和肩有细微自然的动作；有脸的镜头里，眼睛大部分时间看着镜头，正常眨眼；低头看外套时眼睛跟着手，再抬眼看回镜头；整条像刚在农场干完活、站在冷风里跟朋友说话，语气干脆，带一点满意的笑，被风吹时微微眯一下眼。

{wear("墨绿色", "黑色款外套，帽子在戴帽子以前软软地搭在背后", PANTS, SHOE)}

道具：拖拉机全程在原地。

{PROD}

{shot(1)}{MCU}，镜头固定，{OPEN("墨绿色")}，外套的帽子搭在模特背后。{action("CLAW 翻前襟")}；{FUR}；翻开时模特低头看一眼长毛，前襟放回去以后抬眼看着镜头笑一下，{say("Open this black jacket up and it's all long striped fur inside.")}视觉中心是翻开的长毛。
{shot(2)}{MID}，镜头固定，外套的帽子搭在模特背后。一开始{OPEN("墨绿色")}。{ZIP("下巴")}；模特下巴往领子里一缩，{say("Zip it all the way up and the high collar blocks the wind.", wide=True)}视觉中心是立起来的高领。
{shot(3)}{MCU}，镜头固定，拉链头一直停在下巴。外套的帽子一开始搭在模特背后。{action("戴帽子")}；模特轻轻点一下头，{say("Pull the hood up,")}视觉中心是戴好的帽子。
{shot(4)}{MCU}，镜头固定，外套的帽子戴在模特头上，拉链头一直停在下巴。{action("拉帽绳").replace("[银色绳头 / 黑色调节扣]","黑色调节扣")}；模特微微眯一下眼，嘴角一笑，{say("cinch it tight and your ears stay warm.")}视觉中心是收紧的帽子边。
{shot(5)}镜头左边那个腰部口袋的近景，画面下半部分留给手和衣服下摆，镜头固定，外套的帽子戴在模特头上，拉链头一直停在下巴。镜头左边那只手的食指从口袋拉链的顶端往下划到底部，口袋拉链一直拉着，这只手放下。视觉中心是这条细拉链口袋。
{shot(6)}{FULL}，镜头固定，黄色拖拉机在模特身后，外套的帽子戴在模特头上，拉链头一直停在下巴。模特穿着{PANTS}和{SHOE}，往前迈一步，肩膀放松，{say("Slim side pockets, it sits at the hip, easy to move in.", wide=True)}视觉中心是模特整个人。
{shot(7)}{MCU}，镜头固定，外套的帽子戴在模特头上，拉链头一直停在下巴，黄色拖拉机在模特身后。模特{say("Tap the orange cart and get yours before it's gone.")}说完点一下头、嘴角一扬的那一刻，视频结束。视觉中心是模特戴着帽子的脸。

{fixed("11")}

{con("拉链在镜头二以前完全敞开，镜头二拉到下巴就停住，以后一直停在下巴，只拉上一次，拉上以后前襟一直合着，外套不穿模；帽子在镜头三戴上以后一直戴在头上，帽子边收紧贴着脸；")}"""
RB = report()
os.makedirs("/tmp/out", exist_ok=True)
open("/tmp/out/374-375.txt","w",encoding="utf-8").write(A+"\n\n\n"+B+"\n")
open("/tmp/out/374-375-来源表.txt","w",encoding="utf-8").write("方案374\n"+RA+"\n\n方案375\n"+RB+"\n")
