# 四色连帽加绒外套：530 一镜到底，531 照3k原顺序，532 手举露内里（用户 12-25 发）；公用部分读 方案512-514.py
import os
HERE=os.path.dirname(os.path.abspath(__file__)); __file__=os.path.join(HERE,"方案530-532.py")
exec(open(os.path.join(HERE,"方案512-514.py"),encoding="utf-8").read().split("A=build(")[0])
HOOD=action("戴帽子")
unverified("拍袖子上的雪（530 开头）"); unverified("手举敞开的另一件露内里（532 开头，523 同款写法）")
A=build("方案530-黄色校车旁-拍雪开头-蓝色连帽加绒外套-15秒","蓝色","@=蓝色外套正面","冬天晴朗的白天，学校门口的路边，后面停着一辆黄色校车，旁边是红砖墙，地上有残雪和脚印；","蓝色连帽加绒外套","四十岁左右的美国男人，声音爽朗",[
 row(1,M,"手持，轻轻晃",f"模特穿着长裤和靴子，{O}，镜头左边那只袖子的前臂上沾着一片白雪；模特用镜头右边那只手的手掌在这片雪上从上往下拍两下，拍完以后雪全部掉下去，袖子还是干的；{FACE}。视觉中心是袖子上的雪","防泼水","Two quick pats and the snow's gone, this jacket stays dry"),
 row(2,"中景","手持，往前走近",f"{O}。{R}；{FACE}","绒厚","inside it's thick soft fleece, top to bottom"),
 row(3,"中景","手持，轻轻晃",f"{O}。{L}；{FACE}","两边都有绒","this side too, so you're warm all the way around"),
 row(4,M,"手持，往后退一步",f"{O}。{HOOD}；{FACE}。视觉中心是戴好的帽子","帽子","hood up when it starts coming down hard"),
 row(5,"中近景，头顶到胸口","手持，轻轻晃",f"{O}，帽子戴着。{CORD}；{FACE}。视觉中心是银色绳头","帽绳","pull the cords and it stays put in the wind"),
 row(6,"全身","手持，往后退两步",f"{O}，帽子戴着。{TALK}，{END}","下单","School run, snow day, whatever, grab yours right here."),
],"酒红色","黑色工装长裤","棕色工装靴","外套前面的拉链全程完全敞开，整条前拉链只有一个拉链头，停在下摆底端；帽子戴上以后一直戴着；")
B=build("方案531-雪地摩托租赁站-撑开露绒开头-棕色连帽加绒外套-15秒","棕色","@=棕色外套正面；@=蓝色外套正面",[
 "场景一：冬天晴朗的白天，雪地摩托租赁站外面，雪地上停着红、绿、黄色的三辆雪地摩托，雪地上有履带印和脚印；"+LIGHT,
 "场景二：租赁站里面，白色墙上挂着一排红、黄、蓝、橙色的头盔，旁边一条红色长凳；屋里明亮均匀，光同样从拍摄的人身后照过来。",CUT],NAME.format("棕色","蓝色"),"三十五岁左右的美国男人，声音爽快有劲",[
 hrow(1,"0-2秒","场景一",M,f"模特穿着长裤和靴子，{O}。{OPEN}；{FACE}。视觉中心是两边的{F}","加绒内里","Look at this, the whole inside is fleece"),
 hrow(2,"2-4秒","场景二",M,HOLD("蓝色"),"多色","here's the same jacket in blue"),
 hrow(3,"4-5.5秒","场景一","特写，袖子",POUR.replace("模特穿着长裤和靴子，",""),"防泼水","water rolls right off the sleeve"),
 hrow(4,"5.5-7秒","场景一","特写，翻开的前襟",f"视觉中心是{F}。{O}，镜头左边那片前襟翻开着，翻开那一面朝着镜头；模特一只手手掌平平地按进{F}里，按下去陷进去，松手又鼓回来","绒厚","and it's so thick and soft"),
 hrow(5,"7-9秒","场景一","中近景，头顶到腰",f"{ZIP}；{FACE}。视觉中心是拉好的外套","拉上挡风","zip it up and you're ready for the cold"),
 hrow(6,"9-10.5秒","场景一","特写，腰部口袋",f"视觉中心是腰部口袋。{UPD}。镜头左边那个腰部口袋在画面中间，口袋拉链拉着，模特的手不碰口袋","拉链口袋","zip pockets on both sides"),
 hrow(7,"10.5-12秒","场景一","全身",f"{UPD}。{TALK}。视觉中心是模特身上的外套","上身效果","and it looks great on too"),
 hrow(8,"12-15秒","场景二",M,CTA("蓝色"),"多色下单","Four colors to pick from, tap below and get yours today."),
],"墨绿色","深蓝色牛仔长裤","黑色马丁靴",ZUP,prop="透明塑料杯，在倒水那个镜头开始时已经在模特手里。",hold="蓝色")
C=build("方案532-海边彩色小木屋-手举灰色露内里开头-黑色连帽加绒外套-15秒","黑色","@=黑色外套正面；@=灰色外套正面",[
 "场景一：冬天晴朗的白天，海边一排红、蓝、绿色的小木屋，前面是木栈道，木板上有沙子和脚印；"+LIGHT,
 "场景二：同一排里的一座黄色木屋门前，门边靠着一块蓝色冲浪板；光同样从拍摄的人身后照过来。",CUT],NAME.format("黑色","灰色"),"五十岁左右的美国男人，声音低沉有劲",[
 hrow(1,"0-2.5秒","场景二",M,f"模特穿着长裤和靴子，身上的黑色款拉链敞开。模特双手举着衣架上的灰色款放在胸前，这件的前襟敞开，翻开那一面朝着镜头，露出一整片{F}；{TALK}。视觉中心是手里灰色款的绒","加绒内里","Before you pick a color, look at this fleece lining"),
 hrow(2,"2.5-5秒","场景一",M,f"{O}。{OPEN}；{FACE}。视觉中心是两边的{F}","整片加绒","I've got the black one on, same thick fleece on both sides"),
 hrow(3,"5-6.5秒","场景一","特写，胸口",f"视觉中心是银色绳头。{O}。两根黑色帽绳垂在胸口两边，银色绳头清楚","帽绳细节","metal tips on the cords"),
 hrow(4,"6.5-8秒","场景一","特写，袖口",f"视觉中心是袖口。{O}。袖口的罗纹收口贴着手腕，斜条压纹清楚","袖口挡风","ribbed cuffs stop the wind"),
 hrow(5,"8-10秒","场景一","中近景，头顶到腰",f"{ZIP}；{FACE}。视觉中心是拉好的外套","拉上保暖","zip it up and you're good out here"),
 hrow(6,"10-12秒","场景一","全身",f"{UPD}。{SIDE}；{TALK}。视觉中心是模特身上的外套","上身效果","sits right at the hip, nice and easy"),
 hrow(7,"12-15秒","场景二",M,CTA("灰色"),"多色下单","Black, gray, blue or brown, go grab your favorite below."),
],"藏蓝色","浅蓝色牛仔长裤","棕色雪地靴",ZUP,hold="灰色").replace("手里的衣架上，拉链拉着","手里的衣架上，拉链敞开")
os.makedirs("/tmp/out",exist_ok=True)
for n,x in ((530,A),(531,B),(532,C)): open(f"/tmp/out/{n}.txt","w",encoding="utf-8").write(lock_wear(x)+"\n"); print(n,len(x))
