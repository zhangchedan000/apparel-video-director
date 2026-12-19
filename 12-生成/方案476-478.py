# 灯芯绒束脚裤，爆款结构（用户 12-19）
import sys, os; sys.path.insert(0, os.path.dirname(__file__))
TOP="画质：用相机拍摄的真实视频，4K高清画质，细节丰富；模特无美颜、无滤镜，脸部皮肤和衣服面料的纹理真实清晰。"
CAM="镜头：全片分段硬切，每个镜头机位固定、平视，不推不拉，像真人拿着相机拍的，带一点自然的手持感；每个镜头只展示一件事；每个镜头里，正在展示的部位放在画面从上往下五分之二的高度、左右居中。"
MIC="主播身上戴着隐藏式麦克风，麦克风藏在衣服里面，画面里看不见；说话音量一直平稳，每个字一样响；不管模特离镜头远还是近、低头还是转身，声音都像贴在耳边说的，大小完全一样"
HEAD="| 序号 | 时间 | 场景 | 景别 | 画面动作 | 展示的卖点 | 口播原文 |"
TALK="模特眼睛看着镜头，张嘴对着镜头说话"
COLORS=["杏色","深灰色","黑色"]
REF="参考图：@=模特；"+"；".join(f"@={c}裤子正面" for c in COLORS)+"；@=裤子面料特写，严格按照参考图上衣服的细节生成"
PROD="产品：灯芯绒束脚裤，有杏色、深灰色、黑色三个颜色，款式完全一样：竖条灯芯绒面料，条纹又细又密，摸着软；松紧腰头，系着一根宽的奶白色抽绳，两根绳尾各绣一个黑色X，末端是毛边流苏；两侧胯前各一个斜插手口袋；裤腿宽松，往下慢慢收窄，裤脚是松紧束脚口。"
def wear(top,c,shoe): return f"模特：就是模特参考图里的这个男人，长相不变，表情开心，说话有劲头。模特上身穿一件{top}素面加厚长袖圆领卫衣，宽松，卫衣面料厚实，肚子前面的布面平平整整，袖子到手腕；卫衣下摆盖到裤子腰头上面一点，裤子的奶白色抽绳从卫衣下摆下面垂出来；下身穿{c}款灯芯绒束脚裤，束脚口收在鞋口上面；脚上穿{shoe}。全片模特身上穿的一直是这条{c}款裤子。"
def voice(age,tone): return f"声音：{age}的美国男人，{tone}，音量适中，全片音量不变；{MIC}；美式英语口播，语速偏快，特写镜头里看不到脸，口播接着说不停；全片只有模特一个人在说话；无背景音乐。"
def row(n,t,sc,shot,act,sell,line=None): return f"| {n} | {t} | {sc} | {shot} | {act} | {sell} | "+("{"+line+"}" if line else "无")+" |"
def con(c,hold):
    o=[x for x in COLORS if x!=c]
    return f"约束：快节奏，模特动作流畅利落，没有慢动作，一个镜头做完马上硬切下一个；口播从第一个字到最后一个字连着说，中间没有停顿；全片只有模特一个人，长相不变；全片只有模特一个人在说话；模特身上一直穿着{c}款裤子；{o[0]}和{o[1]}两条只挂在场景二的衣杆上和模特手里的衣架上，不穿在身上；抽绳一直系在腰前，两根绳尾垂着；全片出现的字只有抽绳上的X。"
def build(title,s1,s2,w,c,v,rows,hold): return "\n".join([title,TOP,REF,"场景一："+s1,"场景二："+s2,CAM,w,PROD,"道具：无。",v,"分镜脚本：",HEAD]+rows+[con(c,hold)])
def HOLD(c,hold,others): return f"模特穿着{c}款，双手举着衣架上的{hold}款裤子放在胸前，身后衣杆上挂着{others}款；{TALK}。视觉中心是手里的裤子"
RIB="视觉中心是灯芯绒条纹。模特一只手的食指顺着大腿外侧的灯芯绒条纹从上往下划一下，条纹又细又密，看得出面料柔软"
CORD="视觉中心是抽绳尾巴。模特用拇指食指捏起一根抽绳尾巴，让绳尾上的黑色X刺绣和毛边流苏正对镜头，再松开"
CUFF="视觉中心是束脚口。束脚口收紧贴在鞋口上面，模特用拇指食指把束脚口往外拉开一指宽，松手后弹回贴住脚踝"
WAIST="视觉中心是腰头。模特两只手的拇指勾住腰头两边往外拉开一点，松手后腰头弹回贴住腰"
POCK="视觉中心是侧边口袋。模特镜头左边那只手插进胯前的斜插手口袋，再抽出来"

# 476 杏色 滑板公园 + 潮牌店
c,hold="杏色","深灰色"
A=build("方案476-滑板公园-杏色灯芯绒束脚裤-15秒",
 "冬天晴朗的白天，户外滑板公园，后面一面画满红、黄、蓝、绿涂鸦的墙，前面是蓝色的滑板坡道，地上有一点残雪；光线明亮，太阳从镜头左边斜着照过来。",
 "一家潮牌服装店里面，白色墙上挂着一排红色、黄色、蓝色、绿色的卫衣，下面一根红色挂杆上挂着深灰色和黑色两条同款裤子；店里灯光明亮均匀。",
 wear("墨绿色",c,"白色运动鞋"),c,voice("二十五岁左右","声音轻快有活力"),[
 row(1,"0-2.5秒","场景一","全身",f"模特穿着杏色款裤子和白色运动鞋，朝镜头走过来两步再站定，裤腿上的灯芯绒条纹和奶白色抽绳跟着轻轻晃；{TALK}，笑得很开心。视觉中心是身上的裤子","上身效果","These corduroy joggers look so clean and feel so soft on"),
 row(2,"2.5-5秒","场景二","中景，头顶到膝盖",HOLD(c,hold,"黑色"),"三个颜色","you can get them in cream, charcoal or black"),
 row(3,"5-7.5秒","场景一","全身",f"模特双手叉腰往下深蹲，再站起来站稳，腰头和膝盖处的裤子跟着弯；{TALK}。视觉中心是膝盖","不紧","squat all the way down and nothing feels tight"),
 row(4,"7.5-9.5秒","场景一","特写，大腿",RIB,"灯芯绒","the corduroy ribs are soft and cozy"),
 row(5,"9.5-11秒","场景一","特写，腰前",CORD,"抽绳细节","cute X stitching on the drawstring"),
 row(6,"11-12.5秒","场景一","特写，脚踝",CUFF,"束脚","and the cuffs keep a nice tapered look"),
 row(7,"12.5-15秒","场景二","中景，头顶到膝盖",f"模特双手举着衣架上的{hold}款裤子放在胸前；{TALK}，说完笑着点一下头，视频结束。视觉中心是手里的裤子","多色下单","Pick your color and tap the cart to grab a pair today."),
],hold)

# 477 深灰色 冬季集市 + 古着店
c,hold="深灰色","杏色"
B=build("方案477-冬季集市-深灰色灯芯绒束脚裤-15秒",
 "冬天晴朗的白天，户外冬季集市，红色木头小摊上挂着一串串彩灯，摊上摆着红苹果和橙色南瓜，地上有白雪和脚印；光线明亮，太阳从镜头右边斜着照过来。",
 "一家古着店里面，白色墙上挂满红色、芥末黄、宝蓝色、草绿色的毛衣，下面一根红色挂杆上挂着杏色和黑色两条同款裤子；店里灯光明亮均匀。",
 wear("芥末黄色",c,"白色运动鞋"),c,voice("三十岁左右","声音爽快"),[
 row(1,"0-2.5秒","场景一","中景，头顶到膝盖",f"模特穿着深灰色款裤子和白色运动鞋，双手捏住两根抽绳尾巴往下拉一下再松开，抽绳在腰前晃，灯芯绒条纹看得清楚；{TALK}，笑得很开心。视觉中心是腰前的抽绳","上身效果","Look at these corduroy joggers, soft, comfy and super easy to wear"),
 row(2,"2.5-5秒","场景二","中景，头顶到膝盖",HOLD(c,hold,"黑色"),"三个颜色","they come in charcoal, cream and classic black"),
 row(3,"5-7.5秒","场景一","中景，头顶到膝盖",f"{WAIST}；{TALK}","松紧腰","the stretchy waist moves with you"),
 row(4,"7.5-9.5秒","场景一","特写，大腿",RIB,"灯芯绒","these soft ribs feel great on your skin"),
 row(5,"9.5-11秒","场景一","特写，胯前",POCK,"口袋","deep pockets on both sides for your phone"),
 row(6,"11-12.5秒","场景一","特写，脚踝",CUFF,"束脚","and cuffs that stay right in place"),
 row(7,"12.5-15秒","场景二","中景，头顶到膝盖",f"模特双手举着衣架上的{hold}款裤子放在胸前；{TALK}，说完笑着点一下头，视频结束。视觉中心是手里的裤子","多色下单","Grab your favorite color from the cart below today."),
],hold)

# 478 黑色 保龄球馆 + 球鞋店
c,hold="黑色","杏色"
SIDE="模特往镜头左边侧过身，给镜头看裤子侧面从宽松到收脚的线条，再转回正面"
C=build("方案478-保龄球馆-黑色灯芯绒束脚裤-15秒",
 "冬天的白天，一家保龄球馆，球道上方亮着红、蓝、紫色的灯，旁边架子上摆着一排红色、蓝色、绿色、橙色的保龄球；馆里灯光明亮。",
 "一家球鞋店里面，白色墙上的架子摆满红色、黄色、蓝色、绿色的球鞋，下面一根红色挂杆上挂着杏色和深灰色两条同款裤子；店里灯光明亮均匀。",
 wear("酒红色",c,"白色运动鞋"),c,voice("三十五岁左右","声音沉稳带笑"),[
 row(1,"0-2.5秒","场景一","全身",f"模特穿着黑色款裤子和白色运动鞋，{SIDE}；{TALK}，笑得很开心。视觉中心是裤子侧面","版型","Check out the fit on these black corduroy joggers"),
 row(2,"2.5-5秒","场景二","中景，头顶到膝盖",HOLD(c,hold,"深灰色"),"三个颜色","you can get them in black, cream or charcoal"),
 row(3,"5-7.5秒","场景一","全身",f"模特抬起镜头左边那条腿往前跨一大步，再收回来站稳，裤腿跟着弯；{TALK}。视觉中心是膝盖","弹性","take a big step and they stretch right with you"),
 row(4,"7.5-9.5秒","场景一","特写，腰前",CORD,"抽绳细节","love the X stitching on the drawstring"),
 row(5,"9.5-11秒","场景一","特写，大腿",RIB,"灯芯绒","the corduroy is soft and smooth"),
 row(6,"11-12.5秒","场景一","特写，脚踝",CUFF,"束脚","with cuffs that keep it neat"),
 row(7,"12.5-15秒","场景二","中景，头顶到膝盖",f"模特双手举着衣架上的{hold}款裤子放在胸前；{TALK}，说完笑着点一下头，视频结束。视觉中心是手里的裤子","多色下单","Pick the color you love and tap the cart to grab yours now."),
],hold)
os.makedirs("/tmp/out",exist_ok=True)
for n,x in zip(range(476,479),[A,B,C]): open(f"/tmp/out/{n}.txt","w",encoding="utf-8").write(x+"\n"); print(n,len(x))
open("/tmp/out/476-478.txt","w",encoding="utf-8").write("\n\n\n".join([A,B,C])+"\n")
