# -*- coding: utf-8 -*-
"""089 期：速查表（quick_items.csv）增量同步。

只改「本期真的变了」的行，一条一条对原文（数值一律取 hf-mirror 详情接口）：
  1. OpenRouter 免费档        468/15/12/90 → 472/16/12/90（+4；新增 qwen4-35b-a3b、stealth/tinsel-alpha）
  2. Hy4 flash（WorkBuddy）   补官方公众号原文：11/30 16:00 公告「延期至 12月31日」+ 两条边界
  3. Hy4 flash 开放权重        24,344 → 27,031（+2,687）/ 639 likes（+2）
  4. MiniMax 4K 五折          第 15 → 17 天，页 313,103 → 313,058（+4）
  5. Ergo                     15,438 → 27,961（四仓）/ 2,558 likes（+272）
  6. Qwen4-35B-A3B            12 → 63,617（详情）/ 4,781 likes；FP8 36,015 / 469
  7. Inkling 2 Mini           300,528 → 335,645 / 3,966 likes（−92）
  8. Ternary                  962,541 → 1,100,607（+138,066，破百万）
  9. Unlimited-SVG            20,060 → 24,016 / 1,866 likes
 10. Xing4.1-Preview          主仓 13,803 → 18,624 / 1,333 likes
 11. Phai-A1                  857 → 926；同门 Phai-M1 2,181 → 8,676
 12. LongCat-2.5              4,527 → 5,349 / 142 likes
 13. ERNIE 5.5 Preview        三仓 10,418/1,807/2,279 → 12,838/1,988/2,688
 14. AutoClaw M11W4           M11W5 第 13 → 14 期 404，断档第 6 天
 15. AutoClaw 小红书           第 3 → 6 天
 16. 微信小程序                 hy4-preview 12/7 00:00（剩 1 天 3 小时）
 17. 电信星辰                   12/15（T+10）
 18. Antigravity 个人免费档      182,066 → 182,081；Baseline quota 第 20 期无数字
 19. 新增：面壁 MiniCPM5-15B-A2.5B
 20. 新增：Qwen4-35B-A3B 的 GGUF 量化版

⚠️ 087 期踩坑：字段里有千分位逗号必须整格加双引号，否则一行撑成 8–9 列。
用法：python .workbuddy/quick089.py
"""
import csv
import io
import os

WS = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
P = os.path.join(WS, ".workbuddy", "data", "quick_items.csv")


def q(s):
    if any(c in s for c in (",", '"', "\r", "\n")):
        return '"' + s.replace('"', '""') + '"'
    return s


def line7(t):
    assert len(t) == 7, len(t)
    return ",".join(q(x) for x in t)


EDITS = [
    ("api,OpenRouter 免费档,", (
        "api",
        "OpenRouter 免费档",
        "472 个模型（:free 12 条、零价计量 15、:batch 90、:tee 4）｜468 → 472（+4）；"
        "新增 qwen4-35b-a3b（$0.06/$0.36、1M）与 stealth/tinsel-alpha（$0、1M）",
        "",
        "无截止日（动态目录）；089 较 088 +4 条，另 2 条 createdAt 不在窗口内",
        "live",
        "只数 :free 与零价（两个口径不同）；tinsel-alpha 无 :free 后缀；:batch 90 条第 4 期不动",
    )),

    ("api,腾讯混元 Hy4 flash（WorkBuddy 内限免）,", (
        "api",
        "腾讯混元 Hy4 flash（WorkBuddy 内限免）",
        "WorkBuddy 客户端内限免（原价 输入 0.5 元 / 输出 2 元 每百万 token）"
        "｜官方公告：上线两周累计超 4.8 亿个用户任务、单日调用量较首日 +5 成、峰值每秒超 16 亿 Token",
        "2026-12-31",
        "官方公众号「Hy4 flash 限免延期公告」逐字「决定将限免延期至 12月31日」（publish_time 2026-11-30 16:00 北京）",
        "live",
        "三条边界：只免 Hy4 flash 本身（图片/视频任务会切别的多模态模型、照常扣积分）；每日额度分级（订阅更高）；触顶后可耗积分继续",
    )),

    ("oss,腾讯混元 Hy4 flash 开放权重,", (
        "oss",
        "腾讯混元 Hy4 flash 开放权重",
        "220.25B 实测 · 激活 11.3B + 0.43B · 1M · Tencent Hy License"
        "｜三仓 21,105 / 4,077 / 1,849（合计 27,031，+2,687）/ 639 likes（+2）",
        "",
        "无截止日（权重永久开放；许可有商用门槛，不是时间门槛）",
        "live",
        "下载 +2,687 而 likes 只 +2 —— 两个字段不联动；§10 商用门槛不是时间门槛",
    )),

    ("api,MiniMax H3-Image 4K 五折（官方页）,", (
        "api",
        "MiniMax H3-Image 4K 五折（官方页）",
        "第二版第 17 天仍在架：页 313,058（+4 字节），六个关键词与六档折后价一字未变；文案无任何日期",
        "",
        "无截止日（新版文案删掉日期：2026-11-18 / 截止 / 结束 各 0 命中）；旧版 11/18 00:00 已过期",
        "live",
        "最终交付图片宽 × 高 ≥ 1660 万像素（4096² = 1677.7 万，刚好过线）；与旧版是同一活动两个版本",
    )),

    ("oss,亚马逊 Ergo 开放权重", (
        "oss",
        "亚马逊 Ergo 开放权重（1.1T / 55B 激活）",
        "1.1T 总参 / 55B 激活 / 1M 上下文 · MXFP4 626 GB 起 · 自有许可可商用"
        "（年营收超 2000 万美元做 MaaS 须另签）｜四仓 20,274 / 3,065 / 1,506 / 3,116"
        "（合计 27,961，+12,523）/ 2,558 likes（+272）",
        "",
        "",
        "live",
        "开放权重；最小 626 GB，本地跑不起来；dspark 仓下载超 mxfp8 两倍，不同精度不能合并算热度",
    )),

    ("oss,阿里 Qwen4-35B-A3B 开放权重", (
        "oss",
        "阿里 Qwen4-35B-A3B 开放权重（35B 总参 / 3B 激活 / 1M 上下文）",
        "Apache-2.0 · 55 个文件 · 33 分片 · 权重当天可下｜详情 63,617 下载 / 4,781 likes；"
        "同门 -FP8 36,015 / 469",
        "",
        "无结束日（开放权重）；建仓 2026-12-03T02:45:46Z（北京 12/3 10:45）",
        "live",
        "HF 直接下载，不需申请；列表接口同期给 33,535 —— 两个数不是一个时点的快照",
    )),

    ("oss,Thinking Machines Inkling 2 Mini 开放权重,", (
        "oss",
        "Thinking Machines Inkling 2 Mini 开放权重",
        "26.4B 总参 / 3.4B 激活（循环层跑 3 次）· 权重约 20GB｜335,645 下载（+35,117）/ 3,966 likes（−92）",
        "",
        "无截止日（Apache-2.0，权重永久开放）；公告 2026-11-20 PT ＝ 北京 11/21 04:28",
        "live",
        "本期唯一「下载涨、点赞跌」的仓；权重约 20GB（多为原生 NVFP4），官方实测机 MacBook Pro M5 Pro 48GB",
    )),

    ("oss,prism-ml Ternary-Bonsai 2.5 27B", (
        "oss",
        "prism-ml Ternary-Bonsai 2.5 27B（三分值 GGUF）",
        "27B 基座（Qwen3.8-27B 派生）· 2-bit ternary · Apache-2.0 · 不 gated"
        "｜1,100,607 下载（+138,066，破 100 万）/ 1,258 likes",
        "",
        "无结束日（开放权重；建仓 2026-11-24 16:32Z）",
        "live",
        "上期还差 37,459 到百万，本期自己过去了；unsloth 版本期未取，不顺着序号往下写",
    )),

    ("oss,百度文心 Unlimited-SVG 开放权重,", (
        "oss",
        "百度文心 Unlimited-SVG 开放权重",
        "约 0.5B 激活 · 图片转可编辑 SVG · MIT · 单分片 · 19 文件｜24,016 下载（+3,956）/ 1,866 likes（+230）",
        "",
        "无结束日（开放权重）；lastModified 2026-12-01 10:09Z",
        "live",
        "开放权重，本地可跑；总参未读出",
    )),

    ("oss,中国电信 Xing4.1-Preview 开放权重,", (
        "oss",
        "中国电信 Xing4.1-Preview 开放权重",
        "286.5B 全 BF16 · 285B 总参 / 17B 激活 · 1M 上下文 · Apache-2.0 · 59 个文件"
        "｜主仓 18,624（+4,821）/ 1,333 likes",
        "",
        "无结束日（Apache-2.0；建仓北京 2026-11-25 08:56）",
        "live",
        "BF16 约 573GB，本地跑不起来；免费额度走电信星辰 / 硅基流动两条渠道，均 12/15 止",
    )),

    ("oss,范式 Phai-A1-35B-1M 开放权重,", (
        "oss",
        "范式 Phai-A1-35B-1M 开放权重",
        "35.1B 全 BF16 · 1M · Apache-2.0 · 29 文件 · 底座 Qwen3.6-35B-A3B｜926 下载（+29）/ 47 likes（+1）"
        "；同门 Phai-M1（视频）8,676（+6,495）/ 13 likes",
        "",
        "无截止日（权重永久开放）；建仓 11/12、末次推送 11/25、媒体 11/30",
        "live",
        "BF16 约 70.2GB，单卡 3090 须量化；同门两个许可（M1 是 LTX-2.x Community License），不能互套",
    )),

    ("oss,美团 LongCat-2.5（开源 1.6T MoE）,", (
        "oss",
        "美团 LongCat-2.5（开源 1.6T MoE）",
        "MIT · 1.6T 总参 / 48B 激活 · 1M 上下文 · 文本+图+视频 · 231 个文件｜5,349 下载（+402）/ 142 likes（0）",
        "",
        "无结束日（开放权重）",
        "live",
        "无需申请、非 gated；同门 LongCat-2.0 本期 2,411（0）/ 285 likes（0）—— 两个仓点赞都停住",
    )),

    ("oss,百度 ERNIE 5.5 Flash Preview 开放权重,", (
        "oss",
        "百度 ERNIE 5.5 Flash Preview 开放权重",
        "280B 总参 / 14B 激活 · 1M 上下文 · Apache-2.0 · 128 个分片"
        "｜三仓 12,838 / 1,988 / 2,688（合计 17,514，+3,010）/ 488 likes（+7）",
        "",
        "无结束日（Apache-2.0 开放权重）；三仓北京 2026-11-23 17:00 上线，比官方承诺的 11/25 早 2 天",
        "live",
        "下载回到增长、likes 只 +7，两个字段不同步；BF16 约 560GB",
    )),

    ("token,智谱 AutoClaw 国内站 M11W4 每周福利", (
        "token",
        "智谱 AutoClaw 国内站 M11W4 每周福利（100M Tokens）",
        "100M Tokens ＝ 10,000 积分（第 3 周维持 100M）",
        "2026-11-29",
        "11/29 23:59 已收口（已过 6 天）；页 48,240 字节，M11W5 第 14 期仍 404、本周（11/30–12/6）断档第 6 天",
        "over",
        "锁客户端、导不出 API；本周 12/6 23:59 结束后仍无，措辞才可升级为「连续缺席」",
    )),

    ("token,智谱 AutoClaw 小红书分享活动,", (
        "token",
        "智谱 AutoClaw 小红书分享活动",
        "10M Tokens（1,000 积分）· 第 6 天；每人限一次、笔记须保持公开；同站 M11W5 第 14 期 404",
        "",
        "无截止日（2026-11-30 起；每天 10:00 审核，积分到账起 7 天有效）",
        "live",
        "关注官方号并发一篇带 #AutoClaw 的公开笔记；每人一次；笔记不可删，取关可收回",
    )),

    ("token,微信小程序云开发送 10 亿 Token,", (
        "token",
        "微信小程序云开发送 10 亿 Token",
        "10 亿 Token + 10 万张生图（生文 hy4-flash / hy4，限云开发内、需实名）",
        "2026-12-31",
        "活动到 12/31；hy4-preview 12/7 00:00 下线（剩 1 天 3 小时），换模型要在那之前（核实日 11/30）",
        "live",
        "聚合层口径，未回一手核；两个日期不是一回事",
    )),

    ("token,电信星辰 MaaS 领 10 亿 Token,", (
        "token",
        "电信星辰 MaaS 领 10 亿 Token",
        "10 亿 Token（Xing4.1-Preview）· 每账号限领一次 · 电脑端核销",
        "2026-12-15",
        "12/15 截止（聚合层逐字「到 12月15日」· 核实日 12/2；T+10）；硅基流动第二渠道同一日期",
        "live",
        "聚合层口径，未回一手核；权重是 Apache-2.0，额度是另一件事",
    )),

    ("cloud,Google Antigravity 个人免费档,", (
        "cloud",
        "Google Antigravity 个人免费档",
        "$0/month · 免费档 1 个模型（Gemini 4 Hydrogen）· 页 182,081 字节（+93）",
        "",
        "无结束日；11/30 移除三个第三方模型已执行（第 5 期读数：Will be removed 0 处）",
        "live",
        "Baseline agent quota 仍无数字（第 20 期）；Gemini 3.8 Flash 只在企业档，未回免费档",
    )),
]

NEW = [
    ("oss",
     "面壁 MiniCPM5-15B-A2.5B 开放权重（端侧 MoE）",
     "15B 总参 / 2.5B 激活 · Apache-2.0 · 16 个文件 · 手机与 PC 本地跑"
     "｜6,248 下载 / 690 likes（详情接口）；官方 GGUF 仓 74,137 / 127",
     "",
     "无结束日（权重已开放）；created 2026-11-18T12:49:58Z（北京 11/18 20:49），媒体 12/5 15:43 才报",
     "live",
     "52 tok/s 是「无内存限制」，约 3GB 内存下是 30 tok/s；双奥数金牌为媒体与厂商口径、本报未复跑"),

    ("oss",
     "Qwen4-35B-A3B 的 GGUF 量化版（unsloth 等）",
     "4-bit 量化、单文件可跑 · 社区仓 20 个变体"
     "｜unsloth 3,578,373 下载 / 1,459 likes，是官方仓的 56.2 倍",
     "",
     "无结束日（社区仓，非官方）",
     "live",
     "24 小时内新增一批 abliterated / uncensored 变体；社区仓不是官方权重，许可与行为都要另看"),
]


def main():
    raw = io.open(P, encoding="utf-8-sig", newline="").read()
    L = raw.split("\r\n")
    if L and L[-1] == "":
        L = L[:-1]
    before = len(L)

    hit = 0
    for prefix, t in EDITS:
        idx = [i for i, l in enumerate(L) if l.startswith(prefix)]
        assert len(idx) == 1, "前缀命中 %d 行：%s" % (len(idx), prefix)
        new = line7(t)
        if L[idx[0]] != new:
            L[idx[0]] = new
            hit += 1

    for t in NEW:
        L.append(line7(t))

    body = "\r\n".join(L) + "\r\n"
    io.open(P, "w", encoding="utf-8-sig", newline="").write(body)

    back = io.open(P, encoding="utf-8-sig", newline="").read()
    rows = [next(csv.reader([l])) for l in back.split("\r\n") if l.strip()]
    bad = [i for i, r in enumerate(rows) if len(r) != 7]
    assert not bad, ("字段数异常行", bad[:5])
    print("更新 %d 行｜新增 %d 行｜总行数 %d → %d（含表头）"
          % (hit, len(NEW), before, len(rows)))


if __name__ == "__main__":
    main()
