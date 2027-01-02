#!/usr/bin/env python3
"""Seedance/即梦 提示词自动检查。

用法：python3 check_prompt.py 文件1.txt [文件2.txt ...]
一个文件里可以放多条提示词，每条以"方案编号-"开头的那一行作为分隔。
输出每条的 ❌ 错误 / ⚠ 提醒；有错误时退出码为 1。
规则来源：06-踩坑记录/踩坑清单.md、02-模板/固定句.md。新坑能用规则判断的，加到 CHECKS 里。
"""
import re, os
import sys

RHYTHM = "节奏：模特动作是正常速度，动作流畅利落，没有慢动作；口播约1.3倍语速，语速偏快，说话不停顿。"
SPEC = "画面规格：竖屏9:16，4K高清画质，细节丰富；用相机拍摄的真实视频，不加美颜、不加滤镜，模特脸部皮肤和衣服面料的纹理真实清晰。"
COLOR = "画面明亮通透，颜色真实饱满，黑色深、白色干净，不发灰，写实，像用相机拍的真实视频"
SOLID = "每个动作都做完整、做扎实"
VOICE = ("声音：主播本人的声音，全程用美式英语口播，语速偏快，约1.3倍语速；声音像近距离收音的，贴近、清楚，"
         "全片音量、音色、距离感始终一样，不管镜头远近、景别怎么切换，模特低头、弯腰还是侧身，都不变大变小，不带回声；"
         "台词写在每个镜头的{}里；无背景音乐。")
VOICE_ONE = ("声音：主播本人的声音，全程用美式英语口播，语速偏快，约1.3倍语速；声音像近距离收音的，贴近、清楚，"
             "全片音量、音色、距离感始终一样，不管镜头推近还是拉回，模特低头、弯腰还是侧身，都不变大变小，不带回声；台词写在每一段的{}里；无背景音乐。")
SLIM_RHYTHM = "节奏：模特动作流畅利落，没有慢动作；口播约1.3倍语速，说话不停顿。"
SLIM_SCREEN = "画面：竖屏9:16，用相机拍的真实视频，画面明亮，颜色真实，不加美颜滤镜；全片一个连续镜头拍完，看细节时推近，看完拉回；手抓东西时手指真的握住，双脚稳稳踩在地上。"
SLIM_VOICE = "声音：主播本人的声音，美式英语口播，像近距离收音，全片音量不变；台词写在每一段的{}里；无背景音乐。"
BANNED = {
    "站着不动": "不允许静止画面（11-29）",
    "傍晚": "不写傍晚/夜晚，颜色会发暗发脏（296）",
    "夜晚": "不写傍晚/夜晚，颜色会发暗发脏（296）",
    "黄昏": "不写傍晚/夜晚，颜色会发暗发脏（296）",
    "蜘蛛网": "不用比喻（150）",
    "短款": "男款上衣不写短款（105–108）",
    "真毛": "不说真毛",
    "<": "声音段不加 <音效>",
}
# 12-10 17:25：镜头开头支持两种写法——“0-2秒：镜头一……”（旧）和“镜头一：……”（官方建议，不写秒数）
SEG_RE = re.compile(r"^(?:(\d+(?:\.\d+)?)-(\d+(?:\.\d+)?)秒[：:]|(?=镜头[一二三四五六七八九十]+[：:]))(.*)$")
ITEM_INTO_POCKET = re.compile(r"(手机|钥匙|铅笔|鱼饵盒|钱包|卷尺|打火机|皮夹)[^。；]{0,25}(装进|放进|插进|塞进|放回)[^。；]{0,12}口袋")
UNZIP_RE = re.compile(r"往下拉到下摆底端|拉链在下摆处分开")
ZIPUP_RE = re.compile(r"(从下摆|从胸口)[^。；]{0,6}往上拉到|往上拉上拉链")
FLIP_RE = re.compile(r"翻开一个手掌宽")


def split_prompts(text):
    parts, cur = [], []
    for line in text.splitlines():
        if re.match(r"^方案\d+", line.strip()) and cur:
            parts.append("\n".join(cur))
            cur = []
        cur.append(line)
    if cur:
        parts.append("\n".join(cur))
    return [p for p in parts if p.strip()]


# ===== 12-10：动作句必须来自已验证句（画面方向版），防止我自己改写 =====
def _verified_patterns():
    import os
    base = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    t = open(os.path.join(base, "04-动作库/已验证动作句.md"), encoding="utf-8").read()
    a = t.index("## 已验证动作句——镜头方向版") if "## 已验证动作句——镜头方向版" in t else t.index("## 已验证动作句——画面方向版")
    b = t.index("## 原始已验证句")
    pats = {}
    for line in t[a:b].splitlines():
        m = re.match(r"\|\s*([^|]+?)\s*\|\s*([^|]+?)\s*\|$", line)
        if not m or m.group(1) in ("动作", "---") or "照下面原表" in m.group(2):
            continue
        sent = m.group(2)
        # 取第一个分句当“指纹”，[..] 当通配
        parts = re.split(r"[；，]", sent)
        head = parts[0] if len(parts[0]) >= 8 or len(parts) == 1 else parts[0] + "，" + parts[1]
        rx = re.escape(head)
        rx = re.sub(r"\\\[[^\]]*\\\]", ".{0,20}", rx)
        pats[m.group(1)] = rx
    return pats

def check(prompt):
    errs, warns = [], []
    # 12-10 20:57 用户给的结构：分镜脚本是表格；把表格行转成“a-b秒：……”再查
    TABLE = "分镜脚本" in prompt
    if TABLE:
        _nl = []
        for _l in prompt.splitlines():
            _m = re.match(r"^\|\s*\d+\s*\|\s*([\d.]+-[\d.]+秒)\s*\|(.*)\|\s*$", _l)
            _nl.append(_m.group(1) + "：" + "，".join(c.strip() for c in _m.group(2).split("|")) if _m else _l)
        prompt = "\n".join(_nl)
    # 12-10 20:22 用户：不写“人物”“他”，全部写“模特”（模型不知道“人物”“他”指谁）
    _body = "\n".join(l for l in prompt.splitlines() if "{" not in l or not l.strip().startswith("{"))
    if "人物" in _body:
        errs.append("写了“人物”：模型不知道指谁，全部写“模特”（用户 12-10 20:22）")
    if re.search(r"(?<![其吉])他(?!们)", re.sub(r"\{[^{}]*\}", "", _body)):
        errs.append("写了“他”：全部写“模特”（用户 12-10 20:22）")
    prompt = prompt.replace("人物", "模特")
    ONE_TAKE = "全片一个连续镜头" in prompt  # 12-10 20:32 融合框架（334 底子）；12-11 手持运镜句也算
    prompt = re.sub(r"(?<!其)他(?!们)", "模特", prompt)
    lines = [l.strip() for l in prompt.splitlines() if l.strip()]
    title = lines[0] if lines else ""

    # 1 标题
    if not re.match(r"^方案\d+-[^-（(]+-[^（(]+-\d+秒$", title):
        errs.append(f"标题格式应为“方案X-名称-产品-N秒”，不加括号：{title}")

    # 2 参考图块与模式
    ref = next((l for l in lines if l.startswith("参考图")), "")
    if not ref or "@=" not in ref:
        errs.append("缺少开头参考图行（参考图：@=…）")
    mode = "数字人" if ("@=模特" in ref or "@=人物" in ref) else ("首帧图" if "@=首帧图" in ref else "图生视频")
    if mode == "数字人" and "就是模特参考图里的这个男人，长相不变" not in prompt:
        errs.append("数字人模式缺少“就是模特参考图里的这个男人，长相不变。”")
    if mode == "数字人" and re.search(r"Avatar|Image ?1", prompt):
        errs.append("数字人模式不写 Avatar / Image 1")
    if mode == "首帧图" and "首帧图" not in prompt.replace(ref, ""):
        warns.append("首帧图模式：开头没写“第一个画面和首帧图完全一样”")

    # 3 固定句（12-10 20:48 简约版：镜头以外每段一句）
    SLIM = "画面：竖屏9:16，用相机拍的真实视频" in prompt or TABLE
    if SLIM:
        for _c, _n in ([] if TABLE else [(SLIM_RHYTHM, "节奏"), (SLIM_SCREEN, "画面"), (SLIM_VOICE, "声音")]):
            if _c not in prompt:
                errs.append(f"简约版「{_n}」不是原句（02-模板/固定句.md 简约版）")
    elif RHYTHM not in prompt:
        errs.append("节奏行不是原句")
    if not SLIM and SPEC not in prompt:
        errs.append("缺固定句「画面规格」（竖屏9:16、4K、相机拍摄、不加美颜）（12-09）")
    if not SLIM and COLOR not in prompt:
        errs.append("缺颜色固定句")
    if not SLIM and SOLID not in prompt:
        errs.append("缺“动作做完整、做扎实”固定句")
    DUB = "无口播" in prompt or "配音版" in title
    if DUB:
        if "声音：无口播" not in prompt:
            errs.append("后期配音版：声音段写“声音：无口播，无背景音乐，只有很轻的环境声。”")
        if "不说话" not in prompt:
            errs.append("后期配音版：要写“模特全程不说话”，不然会对口型 / 张嘴")
    elif not SLIM and VOICE not in prompt and not (ONE_TAKE and VOICE_ONE in prompt):
        errs.append("声音段不是定稿原句（12-03 定稿，12-10 去掉“领夹麦克风”）")
    if not DUB and "全片只有模特一个人在说话" not in prompt:
        errs.append("约束缺“全片只有模特一个人在说话，所有台词都是模特说的，有脸的镜头里嘴型和台词对上”（345/346/363/364 变旁白；12-10 用户定写法）")
    # 12-10 否定句总清理：点名画面里本来没有的东西 = 把它请进画面
    for _neg, _fix in [(r"没有吊牌", "户外默认不写；卖场 / 货架场景才写"),
                       (r"没有别的人", "写“画面里只有模特一个人”"),
                       (r"没有(招牌|车牌|价签|字幕|水印)|都没有文字", "写“全片出现的字只有[产品自带的字]”，道具写“纯色的表面”"),
                       (r"没有(开口|横条|黑边)|不多出别的(口袋|拉链)", "正面写内里是什么"),
                       (r"(不|没有)(碰|拉开)[^。；]{0,4}暗袋|暗袋[^。；]{0,12}不(碰|拉开)", "写“暗袋的拉链拉着，拉链头在最上面”"),
                       (r"没有毛|不是羽绒服|不收口|没有松紧", "写它是什么样")]:
        if re.search(_neg, prompt):
            (warns if "吊牌" in _neg and re.search(r"卖场|货架|商场|店里", prompt) else errs).append("否定句点名了画面里本来没有的东西，模型会以为有（12-10）：" + re.search(_neg, prompt).group(0) + " → " + _fix)
    if "不穿短裤" in prompt or "不光脚" in prompt:
        errs.append("写了否定句“不穿短裤，不光脚”：会把短裤、光脚带进画面；改成“两条腿从腰到脚踝都被长裤盖住，脚上一直穿着[鞋]”（12-10 357–359）")

    # 4 模特穿着（数字人：不用灰色、写长袖）
    wear = next((l for l in lines if l.startswith("模特穿着") or (l.startswith("模特：") and "穿" in l)), "")
    if mode == "数字人" and wear:
        body = wear.split("下身")[0]
        body = re.sub(r"[浅深]?灰色(?:款|双面马甲|马甲|外套)", "", body)  # 产品本身是灰色款不算，只查内搭
        body = re.sub(r"外面穿米白[^，；]*外套", "", body)  # 2027-01-02：外套本身是米白色（米白拼藏蓝冲锋衣）不算，只查内搭
        if re.search(r"(浅|深)?灰色", body):
            errs.append("数字人模式：上衣/内搭不能用灰色（原图灰 T 恤会被带进来）")
        if re.search(r"毛衣|针织|燕麦色|米白|浅灰", body):
            errs.append("内搭用了毛衣/针织/浅色，会贴肚子显肚脐（344），改成深色宽松厚卫衣")
        if not SLIM and "只露出脸" not in wear:
            errs.append("数字人模式：穿着没按层次写，缺“全身只露出脸、脖子和双手”（345 光身子翻车）")
        if "看着镜头" not in prompt:
            errs.append("没写眼神（“眼睛看着镜头”），人会面无表情、不交流（346）")
        _mood = (re.search(r"模特神态：[^\n]*", prompt) or [""])[0] if re.search(r"模特神态：[^\n]*", prompt) else ""
        if not _mood and not TABLE:
            errs.append("没写“模特神态：……”（设计层：按场景和脚本现写，用身体细节），人会木或诡异（346）")
        else:
            _cues = len(re.findall(r"眼|嘴角|笑|点头|头|眉|语气|肩", _mood))
            if _cues < 3:
                warns.append("模特神态写得太少：至少写表情、眼神、语气里的 2–3 样身体细节（设计层）")
            OLD_MOOD = "模特说话时表情自然放松，嘴角微微上扬，说到满意的地方轻轻笑一下；头部有细微自然的动作，偶尔轻轻点一下头"
            if OLD_MOOD in _mood:
                warns.append("模特神态照抄了例句：神态是设计层，按这条的场景和台词现写，别每条一样（12-09 晚）")
        for w in ("兴奋", "大笑", "惊讶", "一直笑", "一直瞪"):
            if w in prompt:
                errs.append(f"写了“{w}”：表情会做过头、显得诡异；用固定句「模特神态」（12-09）")
        if re.search(r"肚脐", prompt) or prompt.count("肚子") > 1:
            errs.append("肚子 / 肚脐描述过多，会把肚脐招出来；最多一句（12-09 用户定）")
        n_move = len(re.findall(r"推近|拉回|拉远|往后退|往前推|拉到全身", "\n".join(l for l in prompt.split("\n") if SEG_RE.match(l)) if ONE_TAKE else prompt))
        if n_move > (3 if ONE_TAKE else 2):
            errs.append(f"推 / 拉镜头写了 {n_move} 次：太多会生硬、晃；换景别用硬切，推拉最多 2 次（T1）；一镜到底最多 3 次（334 成功 3 次、334-T1 四次部分成功）")
        if re.search(r"镜头跟着(往|移|下|上)|镜头追着", prompt):
            errs.append("写了“镜头跟着往下/追着”：视觉中心靠构图摆好，镜头不追着动，否则太晃（T1）")
        if not SLIM and "面部稳定" not in prompt:
            warns.append("没写“模特面部稳定不变形”（官方建议）")
        if prompt.count("镜头固定") >= 3:
            warns.append("“镜头固定”写了3次以上：固定没问题，但确认每段是按构图需要选的，不是机械套用")
        if "一双手" in prompt:
            warns.append("写了“一双手”：要写清楚哪只手抓哪一边，否则另一边会自己打开（346）")
        if not re.search(r"对着镜头说(话|：)", prompt) and not DUB:
            errs.append("没写“对着镜头说话”，口播会变成画外旁白（346）")

        if "长袖" not in wear and "羽绒服" not in wear:
            warns.append("数字人模式：内搭没写明“长袖”")

    if "红色拉链暗袋" in prompt and re.search(r"左边前襟里[^。；]{0,10}红色|左手捏着左边前襟[^。；]{0,30}红色", prompt):
        errs.append("CLAW 红色暗袋在右边前襟（穿的人的右手边），不是左边（351 两边都长出暗袋）")
    if re.search(r"从头顶到胸口的近景", prompt) and "头顶离画面上沿" not in prompt:
        warns.append("近景“从头顶到胸口”会被切在鼻子 / 嘴（351）；写“头顶离画面上沿只留一小段空”")
    if re.search(r"把两边前襟[^。；]{0,10}翻开", prompt) and not re.search(r"左手[^。；]{0,8}左边前襟[^。；]{0,20}右手[^。；]{0,8}右边前襟", prompt):
        errs.append("“把两边前襟翻开”没写清左右手各抓一边，会有一边没手自己打开（346）；平铺建议起始就摊开")
    for _m in re.finditer(r"拉到(胸口|下巴|领口)[^。；]*", prompt):
        if "停" not in _m.group(0) and "拉链头一直" not in prompt:
            warns.append("拉拉链没写结束状态（“拉到X就停住”+停住后的样子），后面会自己再拉（346/351）：" + _m.group(0)[:14])
            break
    _props_txt = "".join(l for l in prompt.split("\n") if l.startswith("道具"))
    for _l in [l for l in prompt.split("\n") if SEG_RE.match(l)]:
        if "长毛" in _l and re.search(r"发亮|光泽|油亮|亮晶晶|闪亮", _l):
            errs.append("长毛写了发亮 / 光泽：会做成塑料反光，长毛写“柔和的丝光、细碎的光点”（12-10 塑料感）：" + _l[:12])
        if re.search(r"装进(裤子)?口袋", _l) and not re.search(r"(一开始|已经)(就)?拿着(一部)?(黑色)?手机|手里拿着(一部)?(黑色)?手机", _l + _props_txt):
            errs.append("装手机没写手机一开始在哪只手里：手机会凭空出现、两只手乱掏、穿模（399）；写“镜头右边那只手一开始就拿着手机”：" + _l[:12])
        if re.search(r"推开门|推门|走出门", _l) and not re.search(r"一直站在门(外|里)", prompt):
            errs.append("写了进出门却没写最后一直站在门外还是门里：会推门出去又推门进来（399）；展示视频尽量不写进出门：" + _l[:12])
        if re.search(r"特写|(?<!中)近景", _l) and re.search(r"长毛|米色绒|绒面", _l) and not re.search(r"又密又厚，顺着往下倒伏|又密又软", _l):
            warns.append("毛 / 绒的特写镜头里没写质感句（长毛：固定句里的哑光长毛质感句；米色绒：又密又软、细绒毛、按下去陷进去、松手又鼓回来），看着假、没购买欲（346）：" + _l[:12])
    if re.search(r"平铺", prompt) and re.search(r"拉链敞开", prompt) and not re.search(r"完全分开|已经翻开|摊开平", prompt):
        errs.append("平铺起始状态只写了“拉链敞开”，会被画成拉上的再自己打开（346）；写成静止画面：“拉链完全分开，两边前襟已经翻开平铺在桌上”")
    if re.search(r"推近成特写|推近到[^。；]{0,10}特写|往[^。；]{0,8}推近", prompt):
        warns.append("镜头内“推近成特写”会被做成硬切或生硬（346/T1）；直接另写一个特写镜头")
    _segs0 = [l for l in prompt.split("\n") if SEG_RE.match(l)]
    if _segs0:
        _m0 = SEG_RE.match(_segs0[0])
        _dur0 = (float(_m0.group(2)) - float(_m0.group(1))) if _m0.group(1) else 0
        if re.search(r"没有人|只有一双手|俯拍|平铺", prompt.split("0-")[0] + _segs0[0]) and _dur0 > 2:
            warns.append(f"开头 {_dur0:g} 秒没有人脸，超过 1.5 秒会变旁白、口播一顿一顿（346）")
    for _l in _segs0:
        if re.search(r"镜头[^。；]{0,8}(摇|推近|推到|拉远|拉回|拉到全身|平移)[^。；]*(帽子|前襟|下摆)", _l):
            errs.append("运镜句里提到了衣服部位，那个部位会自己动（346 帽子立起来）：" + _l[:14])
    # 12-09 晚 全量补漏
    if re.search(r"拉到(胸口|下巴|领口)", prompt) and "拉链头" in prompt and "只有一个拉链头" not in prompt:
        warns.append("主拉链没写“前面这条拉链只有一个拉链头”，会多出拉链头（356）")
    _hood_i = next((i for i,l in enumerate(_segs0) if re.search(r"戴到头上|戴上帽子", l)), None)
    _zip_i = next((i for i,l in enumerate(_segs0) if re.search(r"拉到下巴|拉到领口", l)), None)
    if _hood_i is not None and _zip_i is not None and _hood_i < _zip_i:
        warns.append("先戴帽子后拉拉链：穿衣顺序反了，拉链会在帽子底下乱跳（356）；先拉拉链再戴帽子收帽绳")
    if re.search(r"中景", prompt) and not re.search(r"五分之一|五分之二|构图：", prompt):
        warns.append("中景没写比例（头在最上 1/5、外套胸口在 2/5、下沿在腰带），会被拍宽、产品偏低（351）")
    if re.search(r"转一下|侧过身|侧转", prompt) and not re.search(r"\d+度|四十五度|三十度|大约[^。；]{0,4}度", prompt):
        warns.append("转身没写幅度（“往右转大约四十五度”），转得太小看不到侧面（351）")
    for _l in _segs0:
        if "侧光" in _l and re.search(r"中景|全身|对着镜头说话", _l):
            warns.append("有人身体的镜头用了侧光，会把肚子起伏照出来（344）；侧光只用在无人身体的特写：" + _l[:12])

    # ===== 12-09 晚 全量台账补漏（口播 / 不重复 / 季节 / 颜色 / 时长 / 否定句）=====
    _vos = [v for v in re.findall(r"\{([^{}]+)\}", prompt) if len(re.findall(r"[A-Za-z]+", v)) >= 3]
    _vo = " ".join(_vos)
    PER_SHOT_VO = any(re.search(r"\{[^{}]*[A-Za-z]{3}[^{}]*\}", l) for l in prompt.split("\n") if SEG_RE.match(l))
    if ONE_TAKE and not PER_SHOT_VO and not DUB:
        errs.append("台词没写进每一段：融合框架里台词仍写在每一段“对着镜头说：{…}”（17:11 用户定；20:36 用户纠正 376/377）")
    if ONE_TAKE and PER_SHOT_VO:
        for _l in [l for l in prompt.split("\n") if SEG_RE.match(l)]:
            _has = re.search(r"\{[^{}]*[A-Za-z]{3}[^{}]*\}", _l)
            if _has and "推近到" in _l and not re.search(r"脸|头顶", _l.split("。")[0]):
                errs.append("推近到看不到脸的那段放了台词，会变画外音（没有脸的镜头不写台词）：" + _l[:14])
            if _has and "全身" in _l and "张嘴" not in _l:
                errs.append("全身那段的台词没写“模特脸朝镜头，张嘴说：”，中远景会变画外音（用户 12-10 20:22）：" + _l[:14])
    if _vo:
        if re.search(r"half off|first thirty|thirty spots|50% off", _vo, re.I):
            warns.append("口播写了折扣 / 名额（前三十半价）：必须是店里真实在做的活动，否则是虚假紧迫感（FTC）；没活动就用橙色购物车 CTA")
        if not re.search(r"orange cart|shopping cart", _vo, re.I):
            warns.append("CTA 没点名橙色购物车（“Tap the orange cart…”）（口播脚本方法）")
        if re.search(r"\bHere's the|\bNow on the body|\bThis jacket features", _vo):
            errs.append("口播是解说腔（Here's… / Now on the body…），会变第三人称旁白（346）；改第一人称、像跟朋友说")
        if re.search(r"I've (been )?wear|I wore|all winter long|my wife|I bought", _vo, re.I):
            warns.append("口播编了个人经历（I've been wearing…），数字人说亲身经历有虚假证言风险；只说看得见的事实")
        if "?" in _vo and re.search(r"(cart|link)[^?]*$", _vo, re.I) and re.search(r"\?[^?]*$", _vo.split(".")[-2] if "." in _vo else ""):
            pass
    try:
        import csv as _csv2
        _vf = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "08-测试记录", "已出口播.csv")
        if _vo and os.path.exists(_vf):
            def _grams(t):
                w = re.findall(r"[a-z']+", t.lower()); return set(zip(w, w[1:], w[2:]))
            g = _grams(_vo); _no2 = (re.search(r"方案(\d+)", title) or [None, ""])[1]
            for r in list(_csv2.DictReader(open(_vf, encoding="utf-8")))[-30:]:
                if r["方案"] == _no2: continue
                h = _grams(r["口播"])
                if g and len(g & h) / len(g) > 0.3:
                    errs.append(f"口播和方案{r['方案']}重复度 {len(g & h)*100//len(g)}%：口播不能同质化，语言描述有无数种（用户 12-11 19:29）")
                if _vo.split(".")[0].strip().lower() == r["口播"].split(".")[0].strip().lower():
                    errs.append(f"开头钩子和方案{r['方案']}一模一样（用户 12-11 19:29：口播不能同质化）")
    except Exception:
        pass
    # 12-11 19:29 用户：口播不能同质化——结尾引导语不能老是同一句
    try:
        _no3 = (re.search(r"方案(\d+)", title) or [None, ""])[1]
        _ctas = [re.findall(r"[^.!?]*(?:cart|link)[^.!?]*", r["口播"], re.I) for r in [r for r in _csv2.DictReader(open(_vf, encoding="utf-8")) if r["方案"] != _no3][-5:]]
        _mine = re.findall(r"[^.!?]*(?:cart|link)[^.!?]*", _vo or "", re.I)
        for _c in _mine:
            _cg = set(zip(*[re.findall(r"[a-z']+", _c.lower())[i:] for i in range(3)]))
            for _o in sum(_ctas, []):
                _og = set(zip(*[re.findall(r"[a-z']+", _o.lower())[i:] for i in range(3)]))
                if _cg and len(_cg & _og) >= 3:
                    errs.append("结尾引导语和最近几条差不多（Tap the orange cart and grab yours…）：每条换一种说法（用户 12-11 19:29）"); raise StopIteration
    except StopIteration:
        pass
    except Exception:
        pass
    if re.search(r"原图[^。；]{0,8}(不要|不穿|去掉)", prompt):
        errs.append("写了“原图衣服不要”这类否定句：只正面写模特穿了什么（用户 12-08）")
    # 关键动作时长
    for _l in _segs0:
        _mm = SEG_RE.match(_l)
        if not _mm.group(1): continue
        _d = float(_mm.group(2)) - float(_mm.group(1))
        if re.search(r"拉到胸口|拉到下巴|装进口袋|翻开一个手掌宽|翻卷到小腿", _l) and _d < 2:
            warns.append(f"关键动作（拉拉链 / 装手机 / 翻前襟 / 翻裤脚）只给了 {_d:g} 秒，切点会后移把它吃掉（354）；给 ≥2.5 秒：" + _l[:10])
    # 视觉冲击：场景里要有饱和色道具
    _scene = (re.search(r"场景：[^\n]*", prompt) or [""])[0] if re.search(r"场景：[^\n]*", prompt) else ""
    if _scene and len(re.findall(r"红色|黄色|橙色|蓝绿|亮红|亮黄|酒红|绿色|蓝色", _scene)) < 2:
        warns.append("场景里饱和色道具太少（视觉冲击规则：1–2 组和季节 / 产品配套的饱和色道具 + 白底或蓝天）")
    # 第一个镜头必须有产品并展示卖点（877 播放反面案例：前 2.4 秒没产品，平均观看 1.35 秒）
    if _segs0:
        _f = _segs0[0]
        if re.search(r"没穿外套|冷得发抖|发抖|缩着脖子|搓手|哈气取暖", _f):
            errs.append("第一个镜头是剧情开头（冷得发抖 / 没穿外套），观众 1 秒就走（331：平均观看 1.35 秒）；第一秒亮出产品最强证据")
        if not re.search(r"外套|裤|马甲|绒|毛|前襟|拉链|口袋|帽|产品|款", _f):
            errs.append("第一个镜头里没有产品（331：前 2.4 秒没产品，0:01 就流失）")
    if "阴天" in prompt:
        warns.append("用了阴天，画面容易素；优先晴天（视觉冲击规则；331 灰白阴天）")
    # 核心只有展示产品：剧情 / 干活类动作提醒
    _plot = re.findall(r"劈柴|铲雪|扫雪|喂鸟|搬箱|修车|刮冰|缠灯|浇水|堆雪人|拖垃圾桶|撒盐|换灯泡|开车|做饭|遛狗|喝咖啡|打电话|推车", prompt)
    if _plot:
        warns.append("出现剧情 / 干活动作（" + "、".join(sorted(set(_plot))) + "）：核心只有展示产品，和展示无关的动作不写（第一原则）")
    # 季节对上产品
    if "马甲" in prompt and re.search(r"大雪|暴雪|结冰|冰湖|零下", prompt):
        warns.append("马甲适合秋天到初冬，不放大雪 / 冰湖（产品卡适合季节）")
    # 不重复：和测试记录里同产品最近 3 条比场景 / 钩子 / CTA
    try:
        import csv as _csv
        _log = list(_csv.DictReader(open(os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "08-测试记录", "测试记录.csv"), encoding="utf-8")))
        _prod = None
        for _k in ("四色连帽外套", "CLAW毛里外套", "男款加绒运动裤", "加绒马甲"):
            if (_k == "四色连帽外套" and "连帽外套" in title and "毛里" not in title) or (_k == "CLAW毛里外套" and "毛里" in title) or (_k == "男款加绒运动裤" and "运动裤" in title) or (_k == "加绒马甲" and "马甲" in title):
                _prod = _k
        _no = (re.search(r"方案(\d+)", title) or [None, ""])[1]
        if _prod:
            _recent = [r for r in _log if r.get("产品") == _prod and r.get("方案号") != _no][-3:]
            for r in _recent:
                if r.get("CTA") and _vo and r["CTA"].strip().lower() in _vo.lower():
                    warns.append(f"CTA 和最近的方案{r.get('方案号')}重复（不重复规则）")
                if r.get("场景") and r["场景"][:4] and r["场景"][:4] in _scene:
                    warns.append(f"场景和最近的方案{r.get('方案号')}（{r['场景']}）可能重复（不重复规则）")
    except Exception as _e:
        pass
    # 4.5b 视觉中心位置：中轴线靠上，不是正中央（12-09 晚用户更正）
    _has_global = "构图：全片所有镜头的视觉中心" in prompt or "放在画面从上往下五分之二的高度" in prompt
    BURST = "全片分段硬切" in prompt  # 12-19 用户定爆款结构：第一秒展示产品→多色→功能→细节→多色CTA，分段硬切
    if TABLE and not BURST and "像真人拿着相机手持拍的" not in prompt:
        errs.append("场景段没写运镜句（全片一个连续镜头，像真人拿着相机手持拍的，轻微自然晃动）：运镜生硬（用户 12-11）")
    if TABLE and "没有慢动作" not in prompt:
        errs.append("约束没写快节奏句（模特动作流畅利落，没有慢动作……口播一口气说下去，中间不停顿）（用户 12-11 19:35）")
    if re.search(r"慢一点、稳一点|动作稳一点", prompt):
        errs.append("写了“慢一点、稳一点”：用户要快节奏（12-11 19:35）")
    if TABLE:
        _vl = [re.findall(r"\{([^{}]+)\}", l) for l in prompt.split("\n") if SEG_RE.match(l)]
        _vl = [v[0].strip() for v in _vl if v]
        if len(_vl) > 1 and any(v.endswith((".", "!", "?", ",", ";")) for v in _vl[:-1]):
            errs.append("中间几行台词结尾有标点：行和行交界会停顿（388–394 停顿几乎都在这里）；在句子中间断行，中间行结尾不加标点，只有最后一行用句号（用户 12-11 23:33）")
        for _l in [l for l in prompt.split("\n") if SEG_RE.match(l)]:
            if re.search(r"\{[^{}]*[A-Za-z]{3}", _l) and re.search(r"：(中景|近景)", _l) and "脸一直在画面里" not in _l:
                errs.append("中景 / 近景说话的行没写“模特的脸一直在画面里”：镜头会只拍腿，说话没脸（389、390）：" + _l[:12])
        _segs_t = [l for l in prompt.split("\n") if SEG_RE.match(l)]
        _outer = re.search(r"(羽绒服|夹克|外套)[^；。]{0,10}(拉链(敞开|拉到[^，；。]+))", next((l for l in prompt.split("\n") if l.startswith(("模特：", "人物穿着", "模特穿着"))), ""))
        if "加绒运动裤" in prompt and _outer and _segs_t and "拉链" not in _segs_t[0]:
            errs.append(f"外层上衣的拉链状态（{_outer.group(2)}）只写在穿着段：第一行也要写一次，不然模型自己改（388–390）（12-11 23:39）")
        _none = sum(1 for l in prompt.split("\n") if SEG_RE.match(l) and re.search(r"，无$|，无，", l.rstrip("| ").rstrip()))
        if _none > 1:
            errs.append(f"没有台词的行有 {_none} 行：全片最多一行，不然中间会空（用户 12-11 23:33：尽量不要停顿）")
    _lines = [l for l in prompt.split("\n") if l.strip()]
    _ref = next((l for l in prompt.split("\n") if l.startswith("参考图")), "")
    _scn = "".join(l for l in prompt.split("\n") if l.startswith("场景"))
    if TABLE and _scn and "拍摄的人身后" not in _scn:
        errs.append("场景没写光的方向“光从拍摄的人身后斜着照过来，照亮模特和衣服，画面里看不到太阳，没有光晕”：光对着镜头会逆光、有光晕，产品和模特看不清（用户 12-21 12:43）")
    if TABLE and _scn and "镜头都不对着太阳、灯和窗户" not in prompt:
        errs.append("没写“不管镜头怎么动、从哪个角度拍，镜头都不对着太阳、灯和窗户，光一直照在模特和衣服上，画面里没有光晕”：镜头一转就对着光，有光晕、产品和模特不明显（用户 12-21 12:45）")
    if TABLE and re.search(r"(太阳|阳光|光)从镜头[左右]边", _scn):
        errs.append("场景写了“光从镜头左/右边照过来”：容易变成对着镜头的逆光（458 成片），改成“从拍摄的人身后斜着照过来”（用户 12-21 12:43）")
    _ml = next((l for l in prompt.split("\n") if l.startswith("模特：")), "")
    if TABLE and _ml:
        _bad = re.findall(r"加厚|厚实|平平整整|布面平整|顶端平平地收住|只有一个拉链头|停在下摆底端", _ml)
        if _bad:
            errs.append("模特穿搭里写了“"+"、".join(sorted(set(_bad)))+"”：穿搭只写层次和颜色，一句话写完；这些词会让模型分不清哪件是绒、哪件是卫衣（479 卫衣变成外套内里，用户 12-21 18:45：提示词不能冲突、不能让模型搞不清关系）；状态写在分镜和约束里")
        _lo = re.search(r"下身[^；。]*", _ml)
        _prod = "".join(l for l in prompt.split("\n") if l.startswith("产品："))
        if _lo and "裤" not in _prod and not ("长裤" in _lo.group(0) and "脚踝" in _lo.group(0)):
            errs.append("下身没写清是长裤：要写“X色XX长裤，裤腿盖到脚踝”；模特参考图穿的是短裤，不写就会做成短裤（499，用户 12-23 00:07）")
        if _lo and "裤" not in _prod and re.search(r"(卡其|米色|米白|杏色|浅棕|驼色|沙色)[^，；。]{0,8}裤", _lo.group(0)):
            errs.append("搭配的裤子和模特身上的卡其色短裤撞色：模特参考图穿的是卡其色短裤，再写卡其 / 相近颜色的长裤会穿模；换成深蓝牛仔、黑、深灰、浅蓝牛仔（用户 12-25 15:20）")
        if "宽松的" in _ml and "都是同一套" not in prompt:
            errs.append("约束没锁住整套穿搭：要写“每个镜头里模特穿的都是同一套：X色圆领卫衣、X裤、X鞋，从第一个镜头到最后一个镜头颜色和款式不变”（用户 12-26 15:35）")
        if "全片分段硬切" in prompt:
            _nw = [l.split("：")[0] for l in prompt.split("\n") if SEG_RE.match(l) and "对着镜头说话" in l and "卫衣" not in l]
            if _nw:
                errs.append("分段硬切的露脸镜头没写卫衣颜色：第 " + "、".join(_nw) + " 段，切镜头时内搭会变（用户 12-26 15:35）")
        _core = _ml.replace("模特：就是模特参考图里的这个男人，长相不变。","")
        if len(_core) > 130:
            errs.append(f"模特穿搭写了 {len(_core)} 字，太啰嗦：只写层次和颜色，一句话写完（用户 12-21 18:45）")
    if TABLE and _ref and "绒面" in _ref:
        errs.append("参考图名字写了“绒面”：模型不知道这块绒属于哪件衣服，会贴到卫衣上（479）；写成“@=X色外套内里 / @=X色裤子内里”（用户 12-21 18:45）")
    if TABLE and "1.3倍语速" not in prompt:
        errs.append("声音段没写“约1.3倍语速”（用户 12-22 14:38）")
    _vm = re.search(r"声音：([^；\n]*?美国男人[^；\n]*?)，音量适中", prompt) or re.search(r"声音：([^；\n]*?美国男人，声音[^，；]*)，", prompt)
    if _vm and _vm.group(1) != "四十岁左右的美国男人，中低音，音色厚实，声音沉稳，标准美式口音":
        errs.append("声音不是固定的那一种（写了「" + _vm.group(1) + "」）：数字人所有方案都写“四十岁左右的美国男人，中低音，音色厚实，声音沉稳，标准美式口音”（用户 12-31 16:57、2027-01-01 13:18）")
    if TABLE and "红色暗袋" in prompt and not re.search(r"约束：.*红色暗袋整件只有一条，一直在镜头右边那片前襟翻开那一面.*镜头左边那片翻开那一面从上到下全是", prompt):
        errs.append("红色暗袋没写死只在一侧：约束要写“红色暗袋整件只有一条，一直在镜头右边那片前襟翻开那一面……镜头左边那片翻开那一面从上到下全是黑棕竖条短绒毛”（用户 2027-01-02 15:30）")
    if TABLE and "1.1到1.2倍" not in prompt:
        errs.append("约束段没写“整体动作节奏是正常速度的1.1到1.2倍”（用户 12-22 14:38）")
    if TABLE and _ref:
        if not _ref.rstrip("。 ").endswith("严格按照参考图上衣服的细节生成"):
            errs.append("参考图那一行最后要跟“严格按照参考图上衣服的细节生成”（用户 12-18 13:34：参考图只写名字，细节交给图）")
        for _seg in _ref.split("：",1)[-1].split("；"):
            _seg=_seg.split("，严格按照")[0].strip("。 ")
            if _seg.startswith("@=") and not _seg.startswith("@=模特"):
                if not re.search(r"正面|内里|内衬|背面|侧面|翻开|裤脚|里面|面料", _seg):
                    errs.append("参考图名字没写是哪一面：「"+_seg[:16]+"」要写正面 / 内里 / 背面这类（用户 12-16 14:47 识别商品，12-18 简化）")
                if "，" in _seg or len(_seg) > 16:
                    errs.append("参考图写得太长：「"+_seg[:16]+"…」只写名字（颜色+商品+哪一面），不描述细节、不写这张图里不是商品的东西（用户 12-18 13:34/13:35）")
    _con = "".join(l for l in prompt.split("\n") if l.startswith("约束"))
    if TABLE and re.search(r"只长在外套上|卫衣全程是", _con):
        errs.append("约束里写了反向强调（“只长在外套上”“卫衣全程是…”）：越强调越容易串，卫衣可能变米白（用户 12-16 13:07）；把穿着那行的衣服层次写清楚就行")
    _mj = re.search(r"产品：(\S+?色)多口袋加绒马甲", prompt)
    if TABLE and _mj:
        _bad = [c for c in set(re.findall(r"([\u4e00-\u9fa5]{1,3}色)摇粒绒", prompt)) if not (c.endswith(_mj.group(1)) or _mj.group(1).endswith(c))]
        if _bad:
            errs.append(f"内里颜色写成了{'、'.join(_bad)}，和外面的{_mj.group(1)}不一样：外面什么颜色内里就是什么颜色，别的颜色款的内里图只用来看样子（用户 12-18 13:31）")
    if TABLE and "红色拉链暗袋" in prompt and "短绒毛" in prompt:
        if "米色小菱形暗纹布" not in prompt:
            errs.append("CLAW 产品段没写后背那一面的米色小菱形暗纹布和红白条纹织带：参考图里有，模型会自己乱放（408）")
    if TABLE and not (len(_lines) > 1 and _lines[1].strip() == "画质：用相机拍摄的真实视频，4K高清画质，细节丰富；模特无美颜、无滤镜，脸部皮肤和衣服面料的纹理真实清晰。"):
        errs.append("名字下面第一行必须是画质句「画质：用相机拍摄的真实视频，4K高清画质…」（用户 12-16：画质放最上面）")
    _scene = "".join(l for l in prompt.split("\n") if l.startswith("场景"))
    if TABLE:
        _ai = re.findall(r"湛蓝|反光|亮得发光|干干净净|扫得干净|照在模特正面", _scene)
        if _ai:
            errs.append("场景写了“"+"、".join(sorted(set(_ai)))+"”：太完美、AI感重（用户 12-17）；写普通白天随手拍的样子，光从侧面照，加一两样生活痕迹")
        if "明亮" not in _scene:
            errs.append("场景没写出明亮感（用户 12-16：场景核心是明亮，不暗、不发灰）")
    if TABLE:
        for _l in [l for l in prompt.split("\n") if SEG_RE.match(l)]:
            if re.search(r"，固定，", _l):
                errs.append("分镜运镜写了“固定”：一动不动显得生硬（用户 12-11）；写手持推近 / 手持拉远 / 往左绕一点：" + _l[:12])
    if TABLE and "放在画面从上往下五分之二的高度" not in prompt:
        errs.append("场景段没写视觉中心句：“每个镜头里，正在展示的部位放在画面从上往下五分之二的高度、左右居中；画面下面四分之一拍到的只是腿、靴子或地面。”（用户 12-11：抖音画面在屏幕偏上）")
    if not _has_global and not ONE_TAKE:
        warns.append("缺固定句 4b「全局构图规则」（v4：全局管位置，镜头里只写“视觉中心是X”）")
    for _m in re.finditer(r"视觉中心是[^。|，]*", prompt):
        if "正中间" in _m.group(0) and "靠上" not in _m.group(0) and "偏上" not in _m.group(0) or (not _has_global and "靠上" not in _m.group(0) and "偏上" not in _m.group(0)):
            errs.append("视觉中心写成了画面正中间：要写“在画面中轴线上、比画面中心稍微靠上的位置”（用户 12-09）：" + _m.group(0)[:20])
    for _m in re.finditer(r"视觉中心是([^，。]*)", prompt):
        if re.search(r"脸和|和模特的脸", _m.group(1)):
            warns.append("视觉中心写了两样东西（“脸和…”）：一个镜头只定一个视觉中心（356）：" + _m.group(0)[:16])
    if re.search(r"中景", prompt) and "头顶离画面上沿" not in prompt:
        warns.append("中景没写头顶留空（“头顶离画面上沿只留一小段空”），头上会空一大截、重心掉下去（356）")
    # 4.5 视觉中心：每段都要写，包括最后一段（12-09）
    seg_lines = [l for l in lines if SEG_RE.match(l)]
    if seg_lines:
        miss = [(SEG_RE.match(l).group(1) + "-" + SEG_RE.match(l).group(2)) if SEG_RE.match(l).group(1) else l[:4] for l in seg_lines if "视觉中心" not in l]
        if miss and not ONE_TAKE:
            errs.append("这些段没写视觉中心：" + "、".join(miss) + " 秒（每个镜头按脚本定，写“视觉中心是X，在画面正中间稍微偏上”）")
        if re.search(r"胸口到胯部", prompt):
            errs.append("景别写了“胸口到胯部”，会切掉脸、口播变旁白（345）；中景写“从头顶到腰”")

    # 5 分段
    segs = []
    LABEL_MODE = False
    for l in lines:
        m = SEG_RE.match(l)
        if m:
            if m.group(1):
                segs.append((float(m.group(1)), float(m.group(2)), m.group(3)))
            else:
                LABEL_MODE = True
                segs.append((float(len(segs)), float(len(segs) + 1), m.group(3)))
    if LABEL_MODE:
        _tm = re.search(r"全片(\d+)秒", prompt)
        _total = float(_tm.group(1)) if _tm else 15.0
        segs = [(a * _total / len(segs), b * _total / len(segs), t) for a, b, t in segs]
    if not segs:
        errs.append("没有分段动作（镜头一：……）")
    else:
        total = round(segs[-1][1])
        cut = "硬切" in prompt
        limit = (9 if total > 10 else 6) if cut else (6 if total > 10 else 4)
        if len(segs) > limit:
            errs.append(f"{int(total)} 秒最多 {limit} 段（一镜到底 6 / 多段硬切 9），现在 {len(segs)} 段（236）")
        if segs[0][0] != 0:
            errs.append("第一段不是从 0 秒开始")
        for a, b in zip(segs, segs[1:]):
            if not LABEL_MODE and a[1] != b[0]:
                errs.append(f"分段不连续：{a[1]:g} 秒 ≠ {b[0]:g} 秒")
        if total not in (10, 15):
            warns.append(f"总时长 {total:g} 秒，不是 10 或 15 秒")
        if "那一刻" not in segs[-1][2] and "视频结束" not in segs[-1][2]:
            errs.append("最后一段没写“……的那一刻，视频结束”")
        for a, b, t in segs:
            if b - a < 2 and re.search(r"穿上|脱下|套进袖子|伸进袖子", t):
                warns.append(f"{a:g}-{b:g}秒：穿脱衣服至少给 3.5 秒")
        # 拉链顺序：拉上以后不能再翻前襟
        zipped_at = None
        for i, (a, b, t) in enumerate(segs):
            if re.search(r"往下拉到下摆底端，拉链在下摆处分开", t):
                zipped_at = None  # 12-23：中间明确拉开到底，再翻前襟不冲突（508）
                continue
            if ZIPUP_RE.search(t) and zipped_at is None:
                zipped_at = i
            if FLIP_RE.search(t) and zipped_at is not None and i > zipped_at:
                errs.append(f"{a:g}-{b:g}秒：拉链拉上以后又翻前襟，会穿模（168/169/170）")
            if FLIP_RE.search(t) and i > 0 and not ("敞开" in t or UNZIP_RE.search(segs[i - 1][2]) or UNZIP_RE.search(t)):
                warns.append(f"{a:g}-{b:g}秒：翻前襟这段没写明外套是敞开的")
        # 拉到下巴但不戴帽子
        if re.search(r"往上拉到下巴", prompt) and "戴到头上" not in prompt and "帽子" in prompt and "没有帽子" not in prompt:
            warns.append("拉链拉到下巴但没戴帽子：带帽款会把帽子顶起来，不戴帽只拉到胸口（236）")

    # 6 禁用词
    for word, why in BANNED.items():
        if word == "<":
            if re.search(r"<[^>]{1,20}>", prompt):
                errs.append(why)
        elif word in prompt:
            errs.append(f"出现“{word}”：{why}")
    if re.search(r"(?<!没有)慢动作", prompt.replace("没有慢动作", "")):
        errs.append("出现“慢动作”")

    # 7 口袋（12-09 晚：默认用拉链上下来回拉展示口袋；装手机时同一只手不能既拿手机又拉拉链）
    _segs = [l for l in prompt.split("\n") if SEG_RE.match(l)]
    _con = prompt.split("约束：")[-1] if "约束：" in prompt else ""
    # 12-09 晚 356：每个镜头写帽子状态、全身也要对着镜头说话
    _hood_on = False
    for _l in _segs:
        if re.search(r"戴到头上|戴上帽子", _l):
            _hood_on = True
            continue
        if _hood_on and not re.search(r"帽子|帽绳", _l):
            errs.append("帽子戴上以后，这个镜头没写帽子状态，会掉（356）：" + _l[:12])
        if not DUB and re.search(r"中景|全身|头顶", _l) and not re.search(r"对着镜头说(话|：)|张嘴说：", _l) and "说完最后一句" not in _l:
            errs.append("这个镜头看得到脸，但没写“模特对着镜头说话”，会变旁白（345/356）：" + _l[:12])
    for _l in _segs:
        if re.search(r"平抬|抬到|举到|举起", _l) and not re.search(r"放下|垂下|垂到|移出画面|放回", _l):
            warns.append("这段抬起 / 举起了手臂或东西，但同一句没写放下（354 手臂一直举着很僵）：" + _l[:12])
        if re.search(r"特写|近景", _l) and not re.search(r"产品：[^\n]*运动裤", prompt) and re.search(r"外套|前襟|袖", prompt) and "拉链" in prompt and not re.search(r"拉链(一直)?(完全)?(敞开|拉在|拉着|已经)|拉到胸口|拉到下巴|拉好|拉链头一直", _l) and "拉链头" not in _l and "没有人" not in _l:
            warns.append("特写 / 近景没写外套拉链状态（354 特写里外套自己拉上了）：" + _l[:12])
    if re.search(r"模特(右|左)手边", prompt) and "画面" not in re.search(r"模特(右|左)手边[^。；]{0,20}", prompt).group(0):
        warns.append("写了“模特右/左手边”：模型会弄反，写成“在画面X边，也就是模特的Y手边”，或让动作不依赖左右（354）")
    if "从头顶到腰" in prompt:
        warns.append("中景只写“从头顶到腰”会被拍宽（354）；写“画面下沿在外套下摆下面一点”")

    # 静止镜头（12-10 节奏慢）
    for _l in [l for l in prompt.split("\n") if SEG_RE.match(l)]:
        _body = re.sub(r"视觉中心是[^。]*。", "", _l)
        if not re.search(r"捏|拉|撑|插|翻|划|抹|转|迈|换|戴|按|拨|抬|指|点|歪|笑|走|松开|放下|说完", _body):
            warns.append("这个镜头里没有动作（纯静止展示），节奏会慢：给它一个做完的小动作（12-10）：" + _l[:12])
    if "切回" in prompt or re.search(r"开头和结尾都在", prompt):
        errs.append("写了“切回X / 开头和结尾都在X”：模型会把开头的状态一起搬回来（361 帽子在结尾掉了）；结尾只写这个镜头和当前状态（12-10）")
    for _l in [l for l in prompt.split("\n") if SEG_RE.match(l)]:
        if re.search(r"^[^。]*(中景|中近景)[^\n]*(两边前襟[^。；]{0,8}撑|两只手同时把两边前襟)", _l):
            errs.append("中景 / 中近景里撑开两边前襟：画面最大一块是内搭前胸和肚子，会凸点、出肚脐轮廓（361）；改成近景只拍一边长毛（12-10）：" + _l[:12])
    # ===== 12-10 360 复盘 =====
    if re.search(r"(?<!隐藏式)麦克风(?!藏在衣服里面)", prompt):
        errs.append("写了“麦克风”：模型会把麦克风画在模特胸前（360）；用户 12-11 定写“主播身上戴着隐藏式麦克风”")
    if TABLE and re.search(r"拉链一开始敞开|拉链敞开", prompt) and "整条前拉链只有一个拉链头，停在下摆底端" not in prompt:
        errs.append("外套敞开没写拉链头在哪：领口左右会多出拉链头（386）；写“外套前面的拉链完全敞开，整条前拉链只有一个拉链头，停在下摆底端；领口两边的拉链顶端平平地收住”（用户 12-11 20:20）")
    if TABLE and "隐藏式麦克风" in prompt and "画面里看不见" not in prompt:
        errs.append("隐藏麦句没写“麦克风藏在衣服里面，画面里看不见”：麦克风会露在胸口（408）")
    if TABLE and "隐藏式麦克风" not in prompt:
        errs.append("声音段没写“主播身上戴着隐藏式麦克风……音量都不变”：声音会随镜头变大变小（用户 12-11 20:19，387 拉到全身掉了 9dB）")
    # 拉链：拉到哪都行，关键是拉到以后不再变（用户 12-10，362 对比 360）
    if re.search(r"前襟不再(翻开|打开)", prompt):
        warns.append("“前襟不再翻开”是否定句；写正面“拉上以后前襟一直合着”（362 稳、360 飘）")
    for _l in [l for l in prompt.split("\n") if SEG_RE.match(l)]:
        _m = re.match(r"([\d.]+)-([\d.]+)秒", _l)
        if _m and re.search(r"捏住拉链头[^。；]*拉到", _l) and float(_m.group(2)) - float(_m.group(1)) < 2.5:
            errs.append("拉拉链的镜头不到 2.5 秒：360 这个镜头被压成 0.8 秒，拉链没拉完就切走，后面状态来回跳：" + _l[:12])
    if "红色暗袋" in prompt:
        for _l in [l for l in prompt.split("\n") if SEG_RE.match(l)]:
            if re.search(r"撑|翻开|长毛的特写|长毛的近景|前襟里面", _l) and "暗袋的拉链拉着" not in _l and "整片长毛" not in _l and "暗袋" in _l:
                errs.append("拍得到红色暗袋的镜头没写暗袋状态“红色暗袋的拉链拉着，拉链头在最上面”，袋口会被拉开（360 5 秒）：" + _l[:12])
        if re.search(r"暗袋[^。；]{0,12}不(碰|拉开)", prompt):
            errs.append("暗袋写了否定句“不碰、不拉开”，会把拉开带进画面（360）；写“红色暗袋全程拉链拉着，拉链头在最上面”")
    for _l in [l for l in prompt.split("\n") if SEG_RE.match(l)]:
        if re.search(r"两边前襟往外一撑|把两边前襟[^。；]{0,6}撑开", _l) and "就停住" not in _l:
            warns.append("撑开前襟写到哪里停（“撑开到露出两边长毛 / 绒就停住”），撑到底整片内搭正对镜头，易漏点（360）：" + _l[:12])
    # 12-10 用户定：衣服的左右一律按画面写
    _lr = re.findall(r"(?<!画面)(?<!镜头)(?<!画面的)(左|右)(边前襟|边前片|胸|侧腰部|边袖|边裤脚|裤脚|大腿|侧胯前)", prompt)
    if _lr and re.search(r"产品：", prompt):
        errs.append("衣服部位写了左右（" + "、".join(sorted(set(a+b for a,b in _lr)))[:40] + "）：模特和镜头面对面，衣服的左边在画面右边，会弄反；一律写“镜头左边 / 镜头右边”（12-10 用户定）")
    # 12-10 用户定：动作五要素（方向、接触）
    for _l in [l for l in prompt.split("\n") if SEG_RE.match(l)]:
        for _a in re.findall(r"[^。；]*(?:捏住|抓住|拉开|拉上|翻开|翻卷|撑开|戴到|装进)[^。；]*", _l):
            if not re.search(r"往|到|从|向", _a):
                warns.append("动作没写方向和距离（往哪边、到哪里）：" + _a[:24])
            if re.search(r"捏住|抓住", _a) and not re.search(r"拇指|食指|手指|手掌|双手|两只手|那只手", _a):
                warns.append("动作没写怎么接触（哪只手、哪几根手指）：" + _a[:24])
    # 动作句来源：产品动作必须是已验证句（镜头方向版）原句
    try:
        _vp = _verified_patterns()
    except Exception as _e:
        _vp = {}
        warns.append("读不到已验证动作句文件：" + str(_e)[:40])
    _unv = []
    for _l in [l for l in prompt.split("\n") if SEG_RE.match(l)]:
        if re.search(r"(捏住|捏着)[^。；]{0,8}拉链头|拉链插座|抓住帽子|捏住[^。；]{0,10}(绳头|调节扣)|捏住[^。；]{0,12}前襟|翻卷|装进口袋|捏起一点|插进两侧腰部口袋|透明杯举到", _l):
            if not any(re.search(rx, _l) for rx in _vp.values()):
                _unv.append(_l[:14])
    if _unv:
        errs.append(f"{len(_unv)} 个镜头的产品动作有现成的已验证句，却没照抄（04-动作库 镜头方向版），是我自己改写的：" + "；".join(_unv) + "。一律照抄原句（12-10 用户：按学习的要求来，不许自己瞎改）")
    # 12-10 17:25 回归：衣服里面的绒 / 毛穿到模特身上（11 月方案39/50 已解决过的问题，又出现）
    _prod = next((l for l in prompt.split("\n") if l.startswith("产品：")), "")
    # 12-10 20:57 用户结构：产品段要写绒毛；只要写成“翻开那一面”、不出现“里面”，就不和卫衣串（方案50 的原因是“里面”）
    if re.search(r"绒|长毛|暗袋|内衬", _prod) and "外套" in _prod and (re.search(r"里面(是|有)|前襟里面|外套里面", _prod) or ("翻开那一面" not in _prod and "整件外面都是" not in _prod)):  # 2027-01-02：毛绒在外面的款（毛绒连帽外套）不算写内里
        errs.append("产品段写了内里（绒 / 长毛 / 暗袋 / 内衬）：里面那件卫衣会被画成内里（方案39/50、364）；内里只写在翻前襟的镜头里，叫“前襟翻过来的那一面”")
    _wear = next((l for l in prompt.split("\n") if l.startswith("模特穿着")), "")
    if "里面穿" in _wear or "上身里面" in _wear:
        errs.append("穿着写了“里面穿”：和外套“里面”的绒串在一起，卫衣会变成绒（方案50）；写“模特上身穿一件X卫衣，卫衣外面套着X款外套”")
    if re.search(r"外套里面|前襟里面|里面是一整片|里面正对着", prompt):
        errs.append("内里写成了“外套里面 / 前襟里面”：和卫衣串在一起；写“前襟翻过来的那一面”（方案50、364）")
    # 12-10 20:47 用户：照昨天之前的方案——一条只展示 2–3 个动作、提示词不庞大
    _acts = sum(bool(re.search(p_, prompt)) for p_ in [r"翻开一个手掌宽", r"把拉链从下摆一直往上拉到|向上把拉链拉到|把拉链从领口一直往下拉到", r"戴到头上", r"调节扣|绳头", r"装进口袋", r"倒一点水|倒水", r"翻卷到小腿", r"转向镜头[左右]边大约四十五度"])
    if _acts > 5:
        errs.append(f"一条展示了 {_acts} 个动作，太多了（12-10 的 2–3 个上限已被 12-19 爆款结构替代；458 爆款是 4 个）")
    if len(prompt) > 2400:  # 12-26 锁穿搭多出约 100 字
        errs.append(f"提示词 {len(prompt)} 字，太庞大：照 334 约 1700 字（用户 12-10 20:46）")
    # 12-10 22:38 381：卫衣句被我缩短 → 贴身、肚子和胸部凸点；必须用 12-08 原句
    _wl = next((l for l in prompt.split("\n") if re.match(r"(模特|人物)(穿着)?[：:]", l) and "卫衣" in l), "")
    # 12-10 20:51 用户：做得越多错得越多；每段就是一句动作（334 每段 28–102 字）
    if SLIM:
        for _l in [l for l in prompt.split("\n") if SEG_RE.match(l)]:
            _body_l = re.sub(r"\{[^{}]*\}", "", _l)
            _body_l = re.sub(r"模特穿着[^，。]*?(卫衣|长裤)[^，。]*[，。]", "", _body_l)  # 锁穿搭的话不算动作
            if len(_body_l) > 150:
                errs.append(f"这一段 {len(_body_l)} 字，太长：一段就是一句动作（334 每段 28–102 字）：" + _l[:12])
        if "长毛又密又厚，顺着往下倒伏" in prompt:
            errs.append("简约版不放长毛质感长段：质感靠 @内里 高清图（用户 12-10 20:51：只做关键因素）")
    # 12-10 20:45 用户（374）：开头短裤；只翻一边；开场每条都是翻绒
    _segl = [l for l in prompt.split("\n") if SEG_RE.match(l)]
    if _segl and mode == "数字人" and not re.search(r"裤", _segl[0]):
        errs.append("第一段没写模特穿的裤子：第一帧照模特参考图画成短裤，后面才换（用户 12-10 20:45，374）；第 0 秒那段写“模特穿着X裤子和X鞋”")
    if re.search(r"翻开一个手掌宽", prompt) and not re.search(r"两片前襟翻开那一面整片|内里那一面朝着镜头，整片", prompt) and not (re.search(r"镜头右边那片前襟", prompt) and re.search(r"镜头左边那片前襟", prompt)) and "往两边撑开" not in prompt:  # 撑开已经两边都露（549）
        errs.append("内里只翻了一边：两边都要展示，先翻镜头右边那片，再翻镜头左边那片（用户 12-10 20:45）")
    try:
        import csv as _csv
        _rows = list(_csv.reader(open(os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "08-测试记录/测试记录.csv"), encoding="utf-8")))
        _prod = "CLAW" if "挡风门襟" in prompt else ("四色" if "米色绒" in prompt else "")
        _same = [r for r in _rows[1:] if len(r) > 7 and _prod and _prod in r[2]][-3:]
        if _segl and re.search(r"翻开", _segl[0]) and not re.search(r"撑开", _segl[0]) and _same and len(_same) == 3 and all("翻" in r[7] for r in _same):  # 12-27：现在第一秒就是卖点，只拦连着三条同一种翻前襟
            errs.append("开场又是翻绒：最近几条同款都是翻绒开场（用户 12-10 20:45：开场每条换）")
    except Exception:
        pass
    # 12-10 20:26 拉链假拉：一根手指划拉链 / 去捏插座插拉链（用户：看前几天的提示词）
    for _l in [l for l in prompt.split("\n") if SEG_RE.match(l)]:
        if re.search(r"食指[^。；]{0,12}(划|顺着)", _l) and "拉链" in _l:
            errs.append("一根手指顺着拉链划：模型做成一个指头指着拉链、拉链自己动（用户 12-10 20:26）；看口袋用“手不碰口袋”：" + _l[:12])
        if re.search(r"拉链插座", _l):
            errs.append("让手去捏拉链插座插拉链：做不出来就假拉；写起始状态“拉链的插销已经插好”（前几天的规则）：" + _l[:12])
        if re.search(r"捏(住|着)拉链头", _l) and not re.search(r"拇指和食指捏(住|着)拉链头|拇指食指捏(住|着)拉链头", _l) and "口袋" not in _l:
            errs.append("捏拉链头没写哪几根手指：写“拇指和食指捏着拉链头”（方案28 v3 成功写法）：" + _l[:12])
    if _wear:
        if "从里到外" in _wear:
            errs.append("穿着段加了“（从里到外，全片完全一样）”：用户 12-10 20:18 不要")
        if not re.match(r"模特穿着[^：:]*[：:]模特", _wear):
            errs.append("穿着段没写“模特”：模型不知道“模特”是谁，衣服挂不到模特身上（内搭消失、光上身）；写“模特上身穿一件……”")
    _ref = next((l for l in prompt.split("\n") if l.startswith("参考图")), "")
    if re.search(r"模特[（(]只管[^）)]*身材", _ref):
        errs.append("模特参考图写了“只管……身材”：模特图光着上身，等于让模特照搬光身子（12-10 20:17）；写“只管模特的脸和发型”")
    # 12-11 19:25 用户：提示词里都不要括号（参考图不写“（只管……）”）
    _refl = next((l for l in prompt.split("\n") if l.startswith("参考图")), "")
    for _nm in re.findall(r"@=([^；;\s]+)", _refl):
        if _nm in ("内里", "产品", "细节", "细节图", "绒面"):
            errs.append(f"参考图写了统称“@={_nm}”：按这个方案挂的图起具体的名字，比如“@=内里细节”“@=前襟长毛细节”（用户 12-11 19:26–19:27）")
    _rest = prompt.split("\n", 1)[1] if "\n" in prompt else ""
    if re.search(r"[（(]", _rest):
        errs.append("提示词里有括号：用户 12-11 19:25 定，以后都不要括号")
    # ===== 12-10 冲突审查：同一个对象全片只有一种说法 =====
    _lines_all = prompt.split("\n")
    # 穿着紧跟模特行
    _ip = next((i for i, l in enumerate(_lines_all) if l.startswith("模特：")), None)
    _wp = next((i for i, l in enumerate(_lines_all) if l.startswith("模特穿着")), None)
    # 身体部位不带衣服
    for _w in ("脚下各留", "脚下留", "画面下沿在腰带", "下沿在腰带"):
        if _w in prompt:
            errs.append(f"构图句写了“{_w}”：只写身体部位不带衣服，和穿着段抢同一个部位，参考图会赢（光脚 / 短裤腰头）；写“模特脚上的[鞋]下面留一小段空”“画面下沿在外套下摆下面一点”（12-10）")
            break
    if re.search(r"(?<!穿着)(?<!靴的)(?<!靴子的)(?<!鞋的)双脚一直稳稳", prompt):
        warns.append("“双脚一直稳稳踩在地上”没带鞋：写“穿着[鞋]的双脚一直稳稳踩在地上”（12-10）")
    # 全身镜头：腿脚动作 + 裤子和鞋 + 整个人
    for _l in [l for l in _lines_all if SEG_RE.match(l)]:
        if re.search(r"镜头[一二三四五六七八九十]+，[^。]{0,12}全身", _l):
            if not re.search(r"牛仔裤|长裤|运动裤|裤", _l) or not re.search(r"靴|鞋", _l):
                errs.append("全身镜头里没写模特穿的裤子和鞋：这是全片唯一拍到腿脚的镜头，不写就回到参考图的短裤光脚（12-10 357–359）：" + _l[:12])
            if not re.search(r"迈|换一下重心|重心|走|踏|跺|蹲", _l):
                errs.append("全身镜头没有腿脚动作，人会立正、腿脚没人管（12-10；356 写“往前迈一步”是好的）：" + _l[:12])
            if "整个人" not in _l:
                warns.append("全身镜头的视觉中心写“模特整个人”，只写外套会让腿脚被忽略（12-10）：" + _l[:12])
    if re.search(r"站稳，双手自然垂下|双手垂在身体两边不动|双手[^。；]{0,6}不动", prompt):
        errs.append("写了“站稳，双手自然垂下 / 双手垂在身体两边不动”：等于让模特立正，人会死板（12-10 357–359）")
    # 动作衔接：不停顿 vs 停住
    if "不停顿、不僵硬" in prompt and re.search(r"就停住|停住", prompt):
        errs.append("动作句“一个动作顺势接下一个，不停顿”和镜头里“拉到X就停住”打架：固定句 6 改成“每个动作做到结束的样子就停住，再顺势接下一个动作”（12-10）")
    # 光线例外要写明
    if "从镜头这边照过来" in prompt and re.search(r"阳光从[^。；]{0,6}侧面", prompt) and not re.search(r"只有这个[^。；]{0,8}镜头，阳光从[^。；]{0,6}侧面", prompt):
        errs.append("全局写了正面光，特写又写侧光，没标明例外：写“只有这个特写镜头，阳光从侧面……”（12-10）")
    # 眼睛 vs 无脸镜头
    _noface = any(re.search(r"画面里没有人|画面里只有[^。；]*手|不拍到脸", l) for l in _lines_all if SEG_RE.match(l))
    if _noface and re.search(r"(?<!有脸的镜头里，)眼睛大部分时间看着镜头", prompt):
        warns.append("有不拍脸的镜头，神态里“眼睛大部分时间看着镜头”要写成“有脸的镜头里，眼睛……”，不然会把脸塞进特写（12-10）")
    # 神态全程底子
    if mode == "数字人" and not DUB:
        _mood2 = (re.search(r"模特神态：[^\n]*", prompt) or [""])[0] if re.search(r"模特神态：[^\n]*", prompt) else ""
        if _mood2 and not (re.search(r"放松", _mood2) and re.search(r"细微|轻轻[^。；]{0,4}(动|点)", _mood2) and re.search(r"跟着手|看一眼[^。；]{0,10}再抬眼|抬眼看回", _mood2)):
            warns.append("模特神态缺“全程底子”：表情放松、头和肩有细微动作、低头看产品时眼睛跟着手再抬眼（说法每条换，但这三样要有；12-10 死板）")
        _face_segs = [l for l in _lines_all if SEG_RE.match(l) and "对着镜头说" in l]
        _bare = [l for l in _face_segs if not re.search(r"笑|点头|挑|歪|眨|抬眼|抬眉|眯|嘴角|耸|侧了?一下头|看一眼", l)]
        if _face_segs and len(_bare) > len(_face_segs) // 2:
            warns.append(f"有脸的镜头里 {len(_bare)}/{len(_face_segs)} 个没写具体表情或小动作，人会死板（12-10）：每个镜头补一句（挑眉、歪头、笑着点头……）")
    for _l in _segs:
        if re.search(r"装进口袋|来回拉", _l):
            if "口袋布" not in _l:
                errs.append("口袋拉开的那个镜头里要写“袋口里面露出的是黑色口袋布”，不然袋口会长绒（12-09 晚）")
            if "口袋布" not in _con:
                errs.append("约束里要写“袋口里面是黑色口袋布”（12-09 晚）")
        if "装进口袋" in _l and not re.search(r"一开始是拉(上|开)的", _l):
            errs.append("装手机没写起始状态“口袋拉链一开始是拉上的 / 拉开的”，模型会从已拉开开始、跳步再重复装（354）")
        if "装进口袋" in _l and "空着" not in _l:
            errs.append("装手机没写手的结束状态“右手空着从口袋里拿出来”，会装两次（354）")
        if "装进口袋" in _l and not ("拉上" in _l or "拉到顶端" in _l):
            errs.append("装手机：拉开、装进、拉上要在同一个镜头里写完，拆开会来回拉好几次（12-09 晚）")
    if re.search(r"道具：[^\n]*手机", prompt):
        errs.append("装手机：道具里不写手机（已验证整包没有这句；写了会手机凭空出现 / 装两次，方案16/30 实测）")
    if "外套侧袋" in prompt and re.search(r"装进手机[^。；]{0,12}只做一次|拉开拉链、装进手机", prompt):
        errs.append("外套装手机：约束里不复述动作，只写“外套侧袋里面是黑色口袋布”（方案16 实测）")
    if ITEM_INTO_POCKET.search(prompt):
        if "把手机装进口袋" not in prompt:
            errs.append("装手机没用已验证写法（“展示把手机装进口袋”，见 04-动作库）")
        if "从左手接过" in prompt:
            errs.append("装手机写了左手递右手（282–317 翻车写法）")
        if "口袋布" not in prompt:
            errs.append("装手机缺“黑色口袋布”")
        if "运动裤" in prompt and "外套侧袋" not in prompt and "只做一次" not in prompt:
            warns.append("裤子装手机：约束写“拉开→装进→拉上只做一次”（方案30 整包）")
    for sent in re.split(r"[。；]", prompt):
        if "翻开的那一面" in sent and "口袋" in sent:
            errs.append("写内里的句子里出现“口袋”，会凭空多出口袋（四色外套）")
    if "米色绒" in prompt and re.search(r"没有开口|不多出别的口袋|没有口袋", prompt):
        errs.append("四色外套：不写“没有开口 / 不多出口袋”这类否定句，会把内袋招出来；约束写“两片前襟翻过来的那一面，从领口到下摆全部都是米色绒面”（354、12-10 17:25 去掉“外套里面”）")
    if "米色绒" in prompt and "外套" in (re.search(r"产品：[^\n]*", prompt) or [""])[0] and "全部都是米色绒面" not in prompt and re.search(r"翻开的?那一面", prompt):
        errs.append("四色外套翻内里：约束缺“两片前襟翻过来的那一面，从领口到下摆全部都是米色绒面”（354）")
    if "口袋" in prompt and "米色绒" not in prompt and "只有这" not in prompt and "只有内里参考图里那一条" not in prompt and "只有两侧" not in prompt:
        warns.append("约束里没锁口袋数量：正面写“[部位]只有这X个口袋”")

    # 8 文字
    if "出现的字只有" not in prompt:
        warns.append("约束里没写“全片出现的字只有[产品自带的字]”（12-10 正面写法）")

    # 9 口播词数
    vo = [_vo] if _vo else []
    if DUB:
        vo = []
    elif not vo:
        errs.append("没找到 {英文口播}")
    else:
        n = len(re.findall(r"[A-Za-z0-9][A-Za-z0-9'’\.-]*", vo[-1]))
        lo, hi = (37, 43) if segs and segs[-1][1] <= 10 else (56, 64)
        if not lo <= n <= hi:
            errs.append(f"口播 {n} 词，应为 {lo}–{hi}（12-10：词少了会停顿多、显得慢）")
        _ns = len(re.findall(r"[.?!]+(\s|$)", vo[-1].strip()))
        _maxs = 3 if segs and segs[-1][1] <= 10 else 5
        if PER_SHOT_VO:
            # 12-10 17:11 框架：台词写在每个镜头里，一个镜头一句；查每句长短和镜头秒数对不对得上、没有脸的镜头不放台词
            for _l in [l for l in prompt.split("\n") if SEG_RE.match(l)]:
                _m = re.match(r"([\d.]+)-([\d.]+)秒", _l); _t = re.findall(r"\{([^{}]+)\}", _l)
                if not _t: continue
                _w = sum(len(re.findall(r"[A-Za-z0-9']+", x)) for x in _t)
                # 不写秒数时：模型按台词长短分镜头时长（360/363/364 实测），一句 ≤14 词≈3 秒
                _sec = (float(_m.group(2)) - float(_m.group(1))) if _m else 2.6
                if _w > _sec * 4.6 + 2:
                    warns.append(f"这个镜头 {_sec:g} 秒，台词 {_w} 词，说不完会把镜头拖长：" + _l[:12])
                if re.match(r"(镜头[一二三四五六七八九十]+：|[\d.]+-[\d.]+秒：镜头.，)(中景|全身)", _l) and "张嘴说" not in _l:
                    errs.append("中景 / 全身镜头的台词没写开口句：脸小，模型当成画外音（用户 12-10 20:22）；写“模特脸朝镜头，张嘴说：{…}”：" + _l[:12])
                if "全片分段硬切" not in prompt and re.search(r"近景|特写", _l) and not re.search(r"中近景|头顶|脸", _l):
                    errs.append("没有脸的镜头里放了台词，会变旁白（12-10 框架：没有脸的镜头不写台词）：" + _l[:12])
            _ns = 0
        if _ns > _maxs:
            errs.append(f"口播有 {_ns} 个句子：模型每个句号停一下，节奏慢（360/362 停顿 3.5 秒）；最多 {_maxs} 句，用逗号、and、so 连起来")
    return mode, errs, warns


def _sig(p):
    """12-11 19:46 用户：三个方案都重复了（虽然不是一款产品）。取一条的骨架：景别顺序、每行去掉产品词后的动作、穿着下装和鞋、结尾。"""
    rows = [l for l in p.splitlines() if re.match(r"^\|\s*\d+\s*\|", l)]
    cells = [[c.strip() for c in r.strip("|").split("|")] for r in rows]
    shots = tuple(c[2] for c in cells if len(c) > 2)
    acts = [re.sub(r"(蓝|棕|黑|灰|军绿|墨绿|酒红|芥末黄)色?", "", c[4]) for c in cells if len(c) > 4]
    wear = re.search(r"模特下身穿([^；。]*)", p)
    return shots, acts, (wear.group(1) if wear else "")

def cross_check(prompts):
    errs = []
    sigs = [(p.strip().splitlines()[0][:6], _sig(p)) for p in prompts]
    for i in range(len(sigs)):
        for j in range(i + 1, len(sigs)):
            (a, (sa, aa, wa)), (b, (sb, ab, wb)) = sigs[i], sigs[j]
            if sa and sa == sb:
                errs.append(f"{a} 和 {b} 景别顺序一模一样：每条换结构（用户 12-11 19:46：三个方案都重复了）")
            same = sum(1 for x in aa if x in ab)
            if aa and same >= 3:
                errs.append(f"{a} 和 {b} 有 {same} 行画面动作一模一样：动作顺序、组合、结尾都要换（用户 12-11 19:46）")
            if wa and wa == wb:
                errs.append(f"{a} 和 {b} 下装和鞋一模一样（{wa[:16]}）：穿搭也要换（用户 12-11 19:46）")
    return errs

def outfit_check(prompts):
    """同一批：卫衣颜色 / 裤子 / 鞋整套相同就报错（用户 12-23 00:09）"""
    seen, out = {}, []
    for p in prompts:
        ml = next((l for l in p.split("\n") if l.startswith("模特：")), "")
        top = re.search(r"上身穿(?:一件)?(?:宽松的)?([^，；。]*)", ml)
        low = re.search(r"下身[^。；]*", ml)
        if not (top and low):
            continue
        name = p.strip().splitlines()[0]
        for kind, v in (("上衣", top.group(1)), ("裤子和鞋", low.group(0))):
            if (kind, v) in seen:
                out.append(f"{kind}一样（{v[:24]}）：{seen[(kind, v)][:14]} 和 {name[:14]}，每条都要换一套（用户 12-23 00:09）")
            else:
                seen[(kind, v)] = name
    return out



def continuity_check(raw):
    """12-26 15:39 用户：后续分镜之间不能冲突。逐段接状态：拉链、帽子、穿搭颜色、手里举的颜色、裤脚。"""
    errs = []
    ml = next((l for l in raw.split("\n") if l.startswith("模特：")), "")
    rows = [l for l in raw.split("\n") if re.match(r"\| \d+ \|", l)]
    if not ml or not rows or "宽松的" not in ml: return errs
    con = next((l for l in raw.split("\n") if l.startswith("约束：")), "")
    top = re.search(r"宽松的(.+?)长袖圆领卫衣", ml); top = top.group(1) if top else ""
    def zst(t):
        m = re.search(r"(?<!口袋)(?<!暗袋的)拉链(?:一开始是|一开始)?(敞开|拉在(?:领口|胸口|下巴))", t)
        return m.group(1) if m else None
    z = zst(ml); hood = "背后" if re.search("帽子(一开始)?搭在背后", ml) else None
    held = set()
    for l in rows:
        c = l.split(" | "); n = c[0].strip("| ")
        a = next((x for x in c if "模特" in x or "拉链" in x or "视觉中心" in x), "")
        own = re.sub(r"(这件的)前襟敞开", "", a)
        s0 = zst(own)
        up = re.search(r"往上拉到(胸口|下巴|领口)", a); down = "往下拉到下摆底端" in a
        if s0 and z and s0 != z: errs.append(f"第 {n} 段拉链写“{s0}”，上一段结束时是“{z}”，前后接不上（用户 12-26 15:39）")
        if up and (s0 or z) not in (None, "敞开") and not ("从胸口往上拉到领口" in a and "胸口" in (s0 or z)): errs.append(f"第 {n} 段往上拉拉链，但拉链已经“{s0 or z}”")
        if down and (s0 or z) == "敞开": errs.append(f"第 {n} 段往下拉拉链，但拉链已经敞开")
        if re.search(r"前襟翻开着|翻开一个手掌宽|撑开一个手掌宽", a) and (s0 or z) not in (None, "敞开"): errs.append(f"第 {n} 段翻前襟，但拉链是“{s0 or z}”")
        z = "拉在" + up.group(1) if up else "敞开" if down else (s0 or z)
        if "戴到头上" in a: hood = "戴着"
        elif "帽子搭在背后" in a and hood == "戴着": errs.append(f"第 {n} 段帽子又回到背后，前面已经戴上了")
        elif "帽子戴着" in a and hood == "背后": errs.append(f"第 {n} 段帽子戴着，前面没有戴帽子的动作")
        for w in re.findall(r"模特穿着(.+?色)卫衣", a):
            if top and w != top: errs.append(f"第 {n} 段卫衣写{w}，模特行是{top}")
        held |= set(re.findall(r"举着衣架上的(.+?色)款", a))
    if len(held) > 1: errs.append("手里举的颜色前后不一样：" + "、".join(sorted(held)))
    if "全程完全敞开" in con and any("往上拉到" in l for l in rows): errs.append("约束写拉链全程敞开，分镜里又拉上了")
    if "帽子一直搭在背后" in con and any("戴到头上" in l for l in rows): errs.append("约束写帽子一直搭在背后，分镜里又戴上了")
    return errs


def main(paths):
    bad = 0
    _batch = []
    for _p in paths:
        with open(_p, encoding="utf-8") as f:
            _batch += split_prompts(f.read())
    _of = outfit_check(_batch) if len(_batch) > 1 else []
    if _of:
        print("\n== 同一批穿搭重复 ❌")
        for e in _of:
            print("  ❌", e)
        bad += 1
    for path in paths:
        with open(path, encoding="utf-8") as f:
            _all = split_prompts(f.read())
            _cx = cross_check(_all) if len(_all) > 1 else []
            if _cx:
                print("\n== 同一批方案之间（用户 12-11 19:46：不能重复）❌")
                for e in _cx:
                    print("  ❌", e)
                bad += 1
            for p in _all:
                mode, errs, warns = check(p)
                errs += continuity_check(p)
                title = p.strip().splitlines()[0]
                status = "✅ 通过" if not errs else f"❌ {len(errs)} 个错误"
                print(f"\n== {title}（{mode}）{status}")
                for e in errs:
                    print("  ❌", e)
                for w in warns:
                    print("  ⚠ ", w)
                bad += bool(errs)
    sys.exit(1 if bad else 0)


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print(__doc__)
        sys.exit(2)
    main(sys.argv[1:])
