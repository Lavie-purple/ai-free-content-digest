# -*- coding: utf-8 -*-
"""095 期：速查表更新（不新增行，127 → 127）。

① OpenRouter 免费档 475/14/12 → 474/13/11（只出不进）
② particle-1:free 由 live → over（本期出目录）
③ OpenCode 免费段 113,161 字节、flint 换版本
④ Antigravity 第 9 期读数 188,384
⑤ Qwen4 / -FP8 / MiniCPM5 / GGUF / Xing4.1 下载 +0、likes 更新
⑥ Qoder 第 3 天、fal 第 3 天、Devin 文案未改过去时
⑦ AutoClaw M11W4 / 小红书（M11W6 第 5 天仍 404）
⑧ MiniMax 4K 第二版第 22 天 313,766；Runware 促销位 5 条

读写一律 utf-8-sig + lstrip BOM（090 踩坑）。
"""
import csv, io, os

WS = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
P = os.path.join(WS, ".workbuddy", "data", "quick_items.csv")

rows = list(csv.reader(io.open(P, encoding="utf-8-sig")))
rows[0][0] = rows[0][0].lstrip("\ufeff")
assert rows[0][0] == "分组", rows[0][:2]
assert len(rows) == 128, len(rows)          # 表头 + 127

def one(name):
    hits = [r for r in rows[1:] if r[1] == name]
    assert len(hits) == 1, (name, len(hits))
    return hits[0]

# ① OpenRouter 免费档
r = one("OpenRouter 免费档")
r[2] = ("474 个模型（:free 11 条、零价计量 13、:batch 92、:tee 13）｜475 → 474（−1）｜"
        "只出不进：particle-1:free 出、零进；glm-5.3-flash $0.105/$0.34（第 6 次调价，输入 +150%）")
r[4] = "无截止日（动态目录）；四条口径同减 1、新增 0（避坑 411）"
r[6] = "只数 :free 与零价（两个口径不同）；prompt=0 实算 14，含 openrouter/free 路由项"

# ② particle-1:free 出目录
r = one("OpenRouter particle-ai/particle-1:free")
r[2] = ("已出目录（12/10 11:51 四条口径同减 1 的唯一变量；在池 42 天，created 10/29 01:18 北京）")
r[4] = "已出目录（官方未给原因）；同门付费档 particle-1 仍在 $0.07 / $0.50"
r[5] = "over"
r[6] = "下架的是 :free 变体、不是基座（082 同族）；注册即可用同门付费档"

# ③ OpenCode 免费段
r = one("OpenCode 免费模型清单")
r[2] = ("12 个 id（2026-12-10 实读）｜页 113,161 字节（+2,152）；11 个与 094 同，"
        "flint-40b-free 出、flint-v1.1-free 进")
r[4] = "无截止日；muse-ember-1.1-free 仍在、tinsel-alpha-free 未回"
r[6] = "静态只说明页面没动；deepseek-v4.1-flash-free 仍在（🟢/live 差 1 那条）；beam-free 第 8 期未回"

# ④ Antigravity 个人免费档
r = one("Google Antigravity 个人免费档")
r[2] = ("$0/month · 免费档 1 个模型（Gemini 4 Hydrogen）· 第 9 期读数"
        "（188,384 字节、连续第 2 期 200、无 </html> 收尾）")
r[4] = "无结束日；11/30 移除三个第三方模型已执行（Will be removed 0 处）"
r[6] = "Baseline agent quota 仍无数字（第 21 期）；首页 225,733 字节与 094 逐字同值"

# ⑤ HF 五个仓
r = one("阿里 Qwen4-35B-A3B 开放权重（35B 总参 / 3B 激活 / 1M 上下文）")
r[2] = ("Apache-2.0 · 55 个文件 · 33 分片 · 权重当天可下｜185,717 下载（+0）/ 7,580 likes（+320）；"
        "同门 -FP8 141,511（+0）/ 852（+83）")
r[6] = "HF 直接下载，不需申请；下载字段整表冻结、点赞才是当期信号（避坑 409）"

r = one("面壁 MiniCPM5-15B-A2.5B 开放权重（端侧 MoE）")
r[2] = ("15B 总参 / 2.5B 激活 · Apache-2.0 · 16 个文件 · 手机与 PC 本地跑｜"
        "28,078 下载（+0）/ 1,183 likes（+83）；官方 GGUF 仓 152,700（+0）/ 352（+50）")

r = one("Qwen4-35B-A3B 的 GGUF 量化版（unsloth 等）")
r[2] = ("4-bit 量化、单文件可跑 · 社区仓 ≥ 200 个变体（limit=200 打满）｜200 条合计 45,789,299（+3,068）"
        "＝ 新进 11 条；189 条共有成员 +0；unsloth 19,657,794（+0）")
r[6] = "24 小时内新增一批 abliterated / uncensored 变体；合计变化不等于老仓涨了"

r = one("中国电信 Xing4.1-Preview 开放权重")
r[2] = ("285B 总参 / 17B 激活 · 1M 上下文 · Apache-2.0 · 59 个文件｜19,360 下载 / 1,338 likes（均 +0）；"
        "12/7 电信生态大会「正式发布」，权重 11/25 已开")

# ⑥ 三处倒计时
r = one("Qoder 国际版 / 国内版 MiniMax M4 每日限免")
r[4] = ("12/12 24:00（北京，官方逐字「至 2026 年 12 月 12 日 24:00」，剩 2 天 12 小时）；"
        "每日 00:00（UTC+8）重置、不结转；活动第 3 天")

r = one("fal 上线阿里 HappyWan（登录送 2 段）")
r[4] = ("12/14 领额度截止（官方逐字 by December 14，未给时刻）；领到后 1/31 前用完；"
        "免费 2 段第 3 天仍在（12/13 是摘不摘「2 段」的第 3 次判据）")

r = one("Cognition Devin SWE-2.1 限免")
r[4] = ("付费档无截止日（官方逐字 free with no end date）；试用档北京 12/9 15:59 转收费；"
        "页本期仍写 through December 8, 2026（未改过去时，页 +139 字节）")

# ⑦ AutoClaw 两条
r = one("智谱 AutoClaw 国内站 M11W4 每周福利（100M Tokens）")
r[4] = ("11/29 23:59 已收口（已过 11 天）；M11W5 第 19 期仍 404、索引 M11W5/M11W6 各 0 命中；"
        "本周 12/7–12/13 第 5 天仍无 M11W6")
r[6] = "锁客户端、导不出 API；12/13 23:59 之后才可写「连续第二周缺席」"

r = one("智谱 AutoClaw 小红书分享活动")
r[2] = "10M Tokens（1,000 积分）· 第 10 天；每人限一次、笔记须保持公开；同站 M11W5 第 19 期 404"

# ⑧ MiniMax 4K 官方页 / Runware 促销位
r = one("MiniMax H3-Image 4K 五折（官方页）")
r[2] = ("第二版第 22 天仍在架：页 313,766（094 是 313,631），促销文案与六档折后价一字未改；"
        "文案无任何日期")

r = one("Runware 4K 图像生成 5 折")
r[2] = ("4K 档 50% OFF（11/17 已按期下架）；分发层促销位本期 3 → 5 条 —— 新增 "
        "bfl-flux-3-1-video、prunaai-p-image-2，pruna-p-video-2-pro-lipsync 12/11 01:00 到期")

with io.open(P, "w", encoding="utf-8-sig", newline="") as f:
    csv.writer(f, quoting=csv.QUOTE_MINIMAL).writerows(rows)

back = list(csv.reader(io.open(P, encoding="utf-8-sig")))
assert back[0][0].lstrip("\ufeff") == "分组", repr(back[0][0])
assert len(back) == 128, len(back)
assert all(len(r) == 7 for r in back), [len(r) for r in back if len(r) != 7]
print("quick_items OK | %d 行（含表头）| 改 14 行、不新增" % len(back))
