# 项目长期记忆 · AI 免费内容与权益速递

> **附卷 = `.workbuddy/memory/ENGINEERING.md`**（273KB）：工具链、版式/UI 口径、台账、幂等纪律、
> 各期纪律原文与样本。本文件只留可执行短条目；**索引与原文冲突以附卷为准**；改脚本 / 写脚注 / 回溯纪律出处前**先读附卷**。
> **2026-12-28 第十次压缩**：旧期条目并入一行索引，保留工程陷阱与最近几期纪律。

## 展示规则

- **目录「头条」只写当天发生的新闻事件**：`data/headlines.json` 是 `archive.html` / 最新期大卡片 /
  `INDEX.md` 主题列的唯一真源，每期一条「谁发布 / 免费了什么、额度、截止」。**禁止**把改进、纠错、
  挂账、口径、轮次、方法论当头条。每期必加一行、≤80 字；`check_headlines.py` 已挂 `build_site.sh`（**不能加管道**，
  `| tail` 会吞退出码）。截断列表 `72` / 大卡片 `80` 字。**⚠️ 先登记头条、再跑 `build_site.sh`**。
- **完整日报网页层 = 30 秒卡 + 审计层折叠**（060A）：`build_web.py` 自动加速览卡（头条取台账、数字从表体
  实算），`s04/s05/s06/s08/s09` 收进 `<details>`；**一条不删、逐 section 逐字一致**；**md 章节编号不能变**
  （`FOLD_SECTIONS` 认 `sNN`）。折叠打断的搜索命中 / 目录跳转 / 打印 / `.rise` / `syncMetrics` 已在 JS 补做。
- **站点首页 = 极速视图**（11-02）：`build_quick.py` 把 `index.html` 与 `quick.html` **同字节写两份**；
  往期目录搬 `archive.html`。`check_views` 断言字节相等 + 首页当前格为 quick；`check_site_freshness`
  断言「本页基准日」= 最新一期日期；**页面里不许出现 `href="index.html"`**（自指 → `exit 1`）。
- **三页 = 一份刊物的三个视图**：日报 / `quick` / `standing` 顶部同位置三格切换器（当前格实心 + `aria-current`），
  `archive.html` 三格不高亮；组件 `viewswitch.py`；`themeswitch.py` 五页一套 `.themebtn`（暗色放
  `html[data-theme="dark"]`，按钮定宽高）；`datebadge.py` 页头日期条只读源文件已核实时点、禁 `today()`。
- **极速页**（§十·46–47）：状态筛 6 档 chip / 全文检索 / 回顶；`[hidden]` 需 `!important`；版心 1240，
  宽屏 `@media(min-width:1080px)` 放筛选条 CSS 之后；顶部只留 `<p class="pulse">` 一行无框概览句，
  首屏不放口径块；导语 `.lede` 不加 `max-width`。
- **常驻总账页**：目录默认折叠、条目零删；`.shell shell-wide` 单列、表加 `ledger-full`（`28/32/40%`）。
  **日报 4.1 的 `date=76px` 不许套到总账**。**完整日报目录 = 方案 A**：显示序
  `摘要→01→02→03→04→07→05→06→08→09`，正文物理顺序与编号不动（`TOC_ORDER`/`TOC_GROUPS`，只对 `is_digest`）。
- **sticky 表头不许 `overflow:hidden`** → `.tblwrap.scrolly .tbl{overflow:visible}`。
- **版面三件套**：① 总账页底不留 96px 页脚边距；② 日报目录行剥标题尾括号（`_toc_label()`）；
  ③ `__DATELINE__` 必须被替换，页脚用 `__ISSUE_LINE__`，`<title>` 刊名页名相同则去重。
- **章节分组 / 折叠 / 排序认标题不认编号**：判据 `kind_of()`。**`AI信息源分级清单-T0-T4.md` 不对外展示**。
- **每期只 `present_files` 那一份日报**；**问「最简版 / 只看免费」→ 给 `quick.html`**。

## 出刊与发布

- **五页重建一条命令**：`bash .workbuddy/build_site.sh`（日报 / 总账 / 附录 / 极速+首页 / 目录 + 三个守卫）。
- **收尾三件套**：① `data/headlines.json` 加本期一行（先于 build_site）；② `git add/commit/push`（仓库无 workflows，
  **push 是唯一触发 Pages 的动作**）；③ 核对先看 `Age`：`max-age=600` 内是纯缓存，超 15 分钟才查 `/deployments`。
- **Pages 失败先查 `deployments`**：`pages/builds` 常 404；`failure` 且耗时 ≈10 分钟 = Deploy 超时 →
  `--allow-empty` 重试一次。`push` 后「期页 404 + 其余页变小」= 部署还没跑；**等 ≥180 秒更稳**。
- **两个坑**：`--compressed` 与 `Accept-Encoding: identity` 同用返回 0 字节；期页 URL 照抄 `archive.html` 的 href，
  **DIFF 先比响应体大小**。

## 出刊约定（全文见附卷 §十·22）

- **增量 + 纠错**，不重复往期固化内容（先跑 `check_frozen.py`；🔴 常是「**新增**」措辞 → 改「**补入**」）。
- **十节固定结构**；**发布线与「免费内容」线是必备两章**；**刊头必标扫描截止时点**。
- **同日双刊**：声明「正式刊 / 增补轮」+「两期不合并」+ 窗口起点 = 上期截止 + 美西/北京双向换算。
- **「计数」与「明细」同源生成**；**禁用「状态变更共 N 处」**；台账写「（N→M）」当场用表体行数验。
- **第四章补入行**：`NEW41` / `NEW42` 必须在**全局天数推进之后**插进表末；`S42_REST = 总行数 − S42_SUB − 补入数`
  （须 = `S42_NUM + S42_SAME`）；`compute_diff` 不假定等长（`n[:旧行数]` 对齐、尾部即补入行）。顺序：
  `build` → `extract` → `build --final` → `ledgerNNN` → 再 `extract` → `build --final`（总账同步前 extract 会多算重键）。
- **继承字段必须重算**：断言是「每行天数 == 截止日 − 基准日」；`extract_deadlines` 不解析状态列倒计时 →
  逐行手算；`fix_days` 只管整数天，带小时的单独覆写。**流通量字段每期重取**。**「降档」写全三样**；
  「开放」拆四层（能用 / 能下载 / 能跑 / 能商用）。
- **第四章截止表脚本生成**（`gen_tableNNN` + `inject0NN`），`<<<TABLE4>>>` 必须为 0。
- **第四章脚注固定四段**：三态分布 / 色标双口径 / 逐行 diff + 强制动作；两套口径数字从 `deadlines.csv` 实跑。
- **同仓库两种行尾**：`data/` CRLF、`memory/` LF。

## 第四章结构规则

- **结构**：`4.1 限时动作` + `4.2 常驻权益本期变更`；无变化常驻权益进 `常驻权益总账.md`（077 起不跑 `split_ledger`，
  总账只由 `ledgerNNN.py` 维护）。章节物理位置在正文九章之后，**编号仍是「四」**。
- **流水线**：`gen_table → inject → prune → 脚注 → slim(两轮) → 指针链接化 → extract/check → build/verify → lint`。
  `slim` 只留状态列首句 → 当期事实用 `set_status()` 整体改写。
- **保留规则**：只留四类（长期档 / 未过期 / 已过期未收口 / 过期 ≤7 天）；过期 >7 天且已收口整行移出归档，
  **移出前后对账**（⚪ 与 `over` 同步减同一数）。
- **裁剪不改语义**：活动名一字不动；色标 emoji 必须在 `**` 之外；状态语义词句优先保留；`⚠️` 是两码位整体取出。
- **`lint_table`**：R1 只看状态列且剔除链接指针；R3 只看状态列。**避坑条目行首「数字 + `.`」**，编号连续不复用。

## 期纪律索引（按 § 去附卷读原文）

- **050–058**：`prune_table --archive` 相对路径 · `REWRITE` 键逐字符一致、`NEW` 行末带 ` |` · `slim` 前剥历史指针 ·
  `403` 换合规 UA · `recalc_days` 在 `split_ledger` 之前 · 状态列禁「未开始/已结束」、截止列禁「月底」·
  `NEW` 行必带「本期」· 记忆只能追加 · 截止跨基准日写「已过 N 天」· 分类统计在 `slim` 之后取 ·
  「命中 0 条」≠ 通过 · `curl 000` 不建文件 · CSV 字段禁半角逗号。
- **059–066**：**免费条目靠目录 diff 不靠标题** · 附录指针重贴当期期号 · `search=` 空先查 `?author=` · 两个观测点不能写「调价」 ·
  `CSV = 总账 + 4.1` · `headlines.json` 末键无尾逗号 · `created` 是模型创建时间。
- **067–077**：纠错先换正则复核 · `license: other` 必读 `LICENSE` 原文 · **4.2 行名与总账逐字一致** ·
  口径类改动全文 grep=0 且在 build 前 · `gen_table` 写回原地 `replace` 两个表块。
- **079–082**：`:free` 200 ≠ 在售（看 `endpoints[]`）· 首次 `000` 重试 2 次 · 免费档模型数只认 `Models included` ·
  归档三处同步 · `:batch` ≠ 五折 · 同一 URL 两次抓取是两份载荷 · `md5` 变 ≠ 条目变 · `HF downloads` 是快照、
  `likes` 更实时 · `ledgerNNN` 必须替换「最后全量复核」日期行 · `quick_items.csv` 千分位整格加双引号。
- **088–090**：整列「一字未动」先当快照 · 多项统计按标签读 · 聚合器描述 ≠ 厂商口径 · **「改写 N 行」脚本实算**
  （`[0-9]+→#` 后仍不同才算实质改写）· 同一仓不同接口两个数先问接口 · 懒加载页「按钮计数」会少算 ·
  厂商自称 open-weight 要三件证据 · 打满 limit 写 `≥ N` · 只认 `promoBanners` 四件齐 ·
  **CSV 一律 `utf-8-sig` 读+写** · 派生脚本改路径用 Python 逐条替换不用 `sed` 链 · 没有长原文就不补写。
- **097**：新旗舰首发名单逐档核、`Free` 单列 · 平台治理公告 ≠ 厂商免费额度 · `lint_table` R1 只算状态列 ·
  命令里 `\\n` 用 `BS`/`Q` 拼 · **改 md 措辞会打破总账幂等**（`key()` 取前 40 字）· 补入行用 `rindex`。
- **109**：同 URL 同抓次两次字节不同只写「本抓次未读到」· `200` ≠ 完整（截断份不进计数）· `expiration_date` 能加能删 ·
  新开源首日下载与赞不互校 · **`norm_date()` 取截止列最后一个 `M/D`**（截止日那个 `M/D` 排最后）·
  顺序 ledger 之后**再** extract · 4.1 补入行色标用 🟢。
- **110**：`expiration_date` 到期次日出目录，只照抄字段 · 同抓次两次读数差只写「第几份读到」·
  权重仓 / API 目录 / 下游平台分开写不互证免费 · 详情 / `?author=` / trending 三口径差都写 ·
  **全局天数/期数 bump 必须在 R41/R42 整行替换之后** · 改过 4.2 先 `git checkout -- 常驻权益总账.md` 再跑 ledger ·
  `q1NN` 的 headlines 断言非幂等，重跑先还原 quick_items.csv + headlines.json · 4.1 导语改写列举项数 = `S41_SUB`。
- **111**：半截响应整次作废 · 后缀变体（`:tee`/`:batch`）不算免费池增量 · 同域不同路径分开记 ·
  4.2 改行名（数字在前 40 字内）→ 先 ledger 同步再 extract · 4.1 行内计数器写上期值交给全局 bump ·
  见 `2026-12-26.md` 坑 ①–④。
- **112**：`:tee` 批量进出（进 7 出 2 全为 `:tee`）主行零动、免费池逐条不变；同抓次 14 行 pricing 变动；
  `alias 30→29`、`is_open_weight 194→200`；112 期产物建完未 commit，12/28 已补提交 `adcb319`。
- **113**：**112 期 `4.1` 天数整列错位**（已过 +1 / 距今 −1，来自 112 双推）→ 113 按基准日全表重算（`fix113_days.py`）并同步正文 / 第七章 / 脚注 / 纠错条目；**带小时短语只进天数、保留小时位**（`Qoder` 15 天 18h 对、`Devin` 19 天 2h8m）；**别把 4.1 的错位当「口径」写进纠错** —— 要按日历重算再改正文。
- **114–117（跨年）**：`extract_deadlines.py` `norm_date` 已修跨年（`mm < month-6` 才 +1、`mm > month+6` 减 1；无参调用年份从文件名取、不再硬编码 `2026`）→ 跨年后必看「日期区间」上限是否在当年 · `bump()` 会改「第 N 期 / 第 N 天」→ patch 的 old 串写 **bump 之后**文本 · 表格截止列只留一个目标 `d/m`（再写「用至 x/x」会被 `norm_date` 取最后一个）· `verify_web` 的 `None` 红线 → 写「空」 · 新写/改名行别超 200 字（lint R1 看状态列、`**` 与反引号照算）。
- **118**：**改名行先同步总账再 extract** —— `ledgerNNN` 之前跑 extract 会把改名权益在 4.1/4.2 与总账各计一次（298→299、🟢219→220）；顺序改 **build → ledger → extract → build --final** · 改 4.2 行状态列压 lint 后，**总账同一行要整行替换**（`4.2 ↔ 总账逐字一致` 会差 1 行；ledger 已写过当期 note，重跑会被 old_note 断言挡住，用 `rows_of` 比对脚本补） · `check_frozen` 高危误伤：新模型名前缀撞老库条目（`Uni-Merge-Qwen3.8-27B-…` 撞 `Qwen3.8-27B` 005 期）→ 措辞写「新见」不写「新增」 · UTC→北京换算用正则批量校验（`UTC 时间 + 北京` 13 处，抓出 `22:41:14Z` 误写 1/2） · lint R1 存量 52（117 期 53），本期只压新超长 1 行（MiniMax H3-Image 第二版 216→200 内）。
- **每期工作流**：读上期脚本（`fetchNNN.sh` → `aNNN_*.py` 抓取 → `bNNN_rows.py` 生成行 → `bNNN_text_a/b.py`
  正文 → `buildNNN.py` → `ledgerNNN.py` → `extract_deadlines.py` → `buildNNN.py --final` → `qNNN.py` → `build_site.sh` → `present_files` → commit/push）。
