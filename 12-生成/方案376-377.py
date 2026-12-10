import sys, os, re; sys.path.insert(0, os.path.dirname(__file__))
from 拼提示词 import *
# 12-10 20:32 融合框架：334 底子（一镜到底、按秒分段、一整块口播）+ 后面确认有效的修补
SHOE="深棕色皮质系带工装靴"; PANTS="深靛蓝色直筒长牛仔裤"
def head(title):
    return "\n".join([title, refs("黑色"), "模特：就是模特参考图里的这个男人，长相不变。", fixed("1"), fixed("2")])
def scene(s): return "场景：" + s + fixed("3") + fixed("5") + fixed("一镜到底") + fixed("6").replace("[鞋]", SHOE)
FUR=block("## 长毛质感句")
PROD=card("CLAW毛里外套.md","产品段","黑色")
def con(state):
    return block("## 约束一镜到底句").replace("[状态]", state).replace("[产品]", card("CLAW毛里外套.md","约束专属句","黑色")).replace("[产品自带的字]","外套胸口的Logo")
def who_action(n, **k): return who(action(n, **k))
ZIP=lambda to: action("拉上外套").replace("[胸口 / 下巴]", to).replace("拉链头在下摆底端。镜头左边", "拉链头在下摆底端。模特用镜头左边")

# ===== 方案376 =====
A = f"""{head("方案376-雪地红色邮筒木栅栏-黑色款毛里外套-15秒")}
{scene("严冬晴天的上午，天空湛蓝。一片白雪地上，一排刷成白色的木栅栏，栅栏前立着一个亮红色的乡村邮筒，邮筒顶上积着白雪；远处是一排深绿色松树。画面里只有模特一个人；邮筒和栅栏都是纯色的表面。")}

模特神态：模特表情放松，说话时头和肩轻轻动，眼睛看着镜头，低头看外套时眼睛跟着手，再抬眼看回镜头，像跟邻居聊新外套，带着笑意。

{wear("酒红色", "黑色款外套，拉链一开始完全敞开，帽子一直软软地搭在背后", PANTS, SHOE)}{fixed("站位")}

道具：邮筒和栅栏全程在原地。

{PROD}

0-3秒：镜头推近到模特的胸口到腰。{who_action("CLAW 翻前襟")}；{FUR}。
3-5.5秒：镜头拉回到模特的上半身。{ZIP("胸口")}；模特轻轻点一下头，对着镜头说话。
5.5-8.5秒：{who_action("侧身看版型")}；转回来时模特歪一下头，对着镜头说话。
8.5-11.5秒：镜头拉回到全身。模特双手从口袋里拿出来，往前迈一步，穿着{SHOE}的脚稳稳踩在雪地上，笑着对着镜头说话。
11.5-15秒：模特对着镜头说完最后一句，嘴角一扬、点一下头的那一刻，视频结束。

{fixed("11b")}
{{This plain black jacket has a secret, thick striped fur lining in black and brown, plus a hidden red zip pocket. Pull the zipper to your chest and it looks sharp for town or work. It stays light and moves with you, and the cut stops right at the hip. Grab yours from the orange cart today.}}

{con("拉链在3秒以前完全敞开，3-5.5秒拉到胸口就停住，以后一直停在胸口，只拉上一次，拉上以后前襟一直合着；帽子全程软软地搭在背后；")}"""
RA = report()

# ===== 方案377 =====
B = f"""{head("方案377-雪地黄色拖拉机-黑色款毛里外套-15秒")}
{scene("严冬晴天的上午，天空湛蓝。一片白雪地上停着一辆亮黄色的小拖拉机，车顶和轮子上积着白雪，模特站在拖拉机前面；远处是一排深绿色松树。画面里只有模特一个人；拖拉机是纯色的表面。")}

模特神态：模特表情放松，说话干脆，头和肩跟着说话轻轻动，眼睛看着镜头，低头看外套时眼睛跟着手，再抬眼看回镜头，被风吹时微微眯一下眼，带一点满意的笑。

{wear("墨绿色", "黑色款外套，拉链一开始完全敞开，帽子一开始软软地搭在背后", PANTS, SHOE)}{fixed("站位")}

道具：拖拉机全程在原地。

{PROD}

0-3秒：镜头推近到模特的胸口到腰。{who_action("CLAW 翻前襟")}；{FUR}。
3-5.5秒：镜头拉回到模特的上半身。{ZIP("下巴")}；高立领立起来贴住下巴，模特下巴往领子里一缩，对着镜头说话。
5.5-8秒：{who_action("戴帽子")}；模特轻轻点一下头，对着镜头说话。
8-11秒：外套的帽子戴在模特头上。{who(action("拉帽绳").replace("[银色绳头 / 黑色调节扣]","黑色调节扣"))}；模特微微眯一下眼，嘴角一笑，对着镜头说话。
11-15秒：镜头拉回到全身。外套的帽子戴在模特头上，拉链头停在下巴。模特往前迈一步，穿着{SHOE}的脚稳稳踩在雪地上，对着镜头说完最后一句，点一下头的那一刻，视频结束。

{fixed("11b")}
{{Cold wind out here, so check what this black jacket hides, long striped fur from collar to hem. Run the zipper up to the chin and that tall collar seals your neck. Hood up, pull the toggles, and your ears are covered. It stops right at the hip, easy to move in. Orange cart below, grab one while they last.}}

{con("拉链在3秒以前完全敞开，3-5.5秒拉到下巴就停住，以后一直停在下巴，只拉上一次，拉上以后前襟一直合着；帽子5.5秒以前搭在背后，戴上以后一直戴在头上，帽子边收紧贴着脸；")}"""
RB = report()
os.makedirs("/tmp/out", exist_ok=True)
open("/tmp/out/376-377.txt","w",encoding="utf-8").write(A+"\n\n\n"+B+"\n")
open("/tmp/out/376-377-来源表.txt","w",encoding="utf-8").write("方案376\n"+RA+"\n\n方案377\n"+RB+"\n")
