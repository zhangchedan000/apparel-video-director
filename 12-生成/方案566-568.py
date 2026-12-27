# 军绿多口袋加绒马甲：照458爆款脚本，动作、顺序、运镜、口播不动，只换场景、穿搭、说话人、最后一句人群（用户 12-27 发）
import os
HERE=os.path.dirname(os.path.abspath(__file__)); __file__=os.path.join(HERE,"方案566-568.py")
exec(open(os.path.join(HERE,"方案536-538.py"),encoding="utf-8").read().split('b="黑色摇粒绒"')[0])
g="军绿色摇粒绒"
def viral(t,scene,voice,cta,top,pants,shoe):
    return one(t,"军绿色",scene,voice,[
     row(1,M,"手持，轻轻晃",f"模特穿着长裤和靴子，{O}。{PT}；{FACE}。视觉中心是马甲上的口袋","多口袋","One, two, three, four, plenty of zip pockets on the front"),
     row(2,"中景","手持，往前走近",f"{O}。{R(g)}；{FACE}","加绒","flip the right side, thick soft fleece all the way down"),
     row(3,"中景","手持，轻轻晃",f"{O}。{Lf(g)}；{FACE}","内袋","the left side too, with zip pockets inside for your phone"),
     row(4,M,"手持，往后退一步",f"{UP}；{FACE}。视觉中心是立起来的立领","立领","zip it to the chin and the fleece collar blocks the wind"),
     row(5,"近景，领口","手持，往前走近",f"{UPD}。立领立起来贴着下巴，立领翻过来那一面的{g}露出一点。视觉中心是立领","立领加绒",None),
     row(6,"全身","手持，往后退两步",f"{UPD}。{TALK}，{END}","下单",cta),
    ],top,pants,shoe,ZUP)
A=viral("方案566-清早河滩红色钓鱼船-数口袋开头-军绿色多口袋加绒马甲-15秒","冬天晴朗的清早，河滩上停着一条红色钓鱼小船，船边靠着两根钓竿，河面结了一层薄冰，鹅卵石地上有残雪和靴印；","五十岁左右的美国男人，声音低沉有劲","Perfect for fishing, camping or just everyday, grab one in my shop.","黑色","深蓝色牛仔长裤","棕色工装靴")
B=viral("方案567-雪后山林全地形车-数口袋开头-军绿色多口袋加绒马甲-15秒","冬天晴朗的白天，雪后的山林边，后面停着一辆橙色全地形车，远处是金黄色的草坡，雪地上有车辙和脚印；","四十岁左右的美国男人，声音沉稳","Perfect for hunting, hiking or just everyday, grab one in my shop.","酒红色","黑色工装长裤","棕色徒步靴")
C=viral("方案568-湖边木栈桥蓝色木船-数口袋开头-军绿色多口袋加绒马甲-15秒","冬天晴朗的白天，湖边的木栈桥，栏杆上系着一排红色和黄色的浮标，旁边停着一条蓝色木船，木板上有残雪和脚印；","四十五岁左右的美国男人，声音沉稳带笑","Perfect for boating, fishing or just everyday, grab one in my shop.","藏蓝色","深灰色牛仔长裤","黑色马丁靴")
os.makedirs("/tmp/out",exist_ok=True)
for n,x in ((566,A),(567,B),(568,C)): x=lock_wear(x); open(f"/tmp/out/{n}.txt","w",encoding="utf-8").write(x+"\n"); print(n,len(x))
