#!/bin/bash
# 093 窗口复核（20 分钟窗口，只核会变的位）：OpenRouter 六口径 + HF 12 单位 + 三个免费池站点 + 六个新闻源
UA="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36"
D=tmp_093_s
mkdir -p $D
export UA D
cat > $D/list.txt <<'LIST'
or_all.json|https://openrouter.ai/api/v1/models
or_free.json|https://openrouter.ai/api/v1/models?max_price=0
or_freesfx.json|https://openrouter.ai/api/v1/models?q=%3Afree
or_batch.json|https://openrouter.ai/api/v1/models?q=%3Abatch
or_tee.json|https://openrouter.ai/api/v1/models?q=%3Atee
or_glm53.json|https://openrouter.ai/api/v1/models?q=glm-5.3-flash
hf_qwen4_35b.json|https://hf-mirror.com/api/models/Qwen/Qwen4-35B-A3B
hf_qwen4_35bfp8.json|https://hf-mirror.com/api/models/Qwen/Qwen4-35B-A3B-FP8
hf_qwen4_gguf200.json|https://hf-mirror.com/api/models?search=Qwen4-35B-A3B-GGUF&limit=200
hf_unsloth_qwen4.json|https://hf-mirror.com/api/models/unsloth/Qwen4-35B-A3B-GGUF
hf_ergo.json|https://hf-mirror.com/api/models/Amazon-FMR/Ergo
hf_ernie_base.json|https://hf-mirror.com/api/models/baidu/ERNIE-5.5-Flash-Base
hf_ternary.json|https://hf-mirror.com/api/models/prism-ml/Ternary-Bonsai-2.5-27B-GGUF
hf_phai_m1.json|https://hf-mirror.com/api/models/PhaiModelLab/Phai-M1
hf_hy4.json|https://hf-mirror.com/api/models/tencent/Hy4
hf_hy4_flash.json|https://hf-mirror.com/api/models/tencent/Hy4-flash
hf_xing41.json|https://hf-mirror.com/api/models/XingChen-AGI/Xing4.1-Preview
hf_inkling_mini.json|https://hf-mirror.com/api/models/thinkingmachines/Inkling-2-Mini
hf_longcat20.json|https://hf-mirror.com/api/models/meituan-longcat/LongCat-2.0
hf_minicpm5.json|https://hf-mirror.com/api/models/openbmb/MiniCPM5-15B-A2.5B
hf_minimax_m4.json|https://hf-mirror.com/api/models?search=MiniMax-M4&limit=20
aihot_home.html|https://aihot.news/
aihot_free.html|https://aihot.news/free-tokens
freellm.html|https://freellm.net/
opencode_zen.html|https://opencode.ai/docs/zen
autoclaw_m11w6.html|https://autoclaw.zhipuai.cn/blog/news/M11W6
runway_pricing.html|https://runway.com/pricing
ag_pricing.html|https://antigravity.google/pricing
minimax_m4blog.html|https://www.minimaxi.com/blog/m4
hf_blog.html|https://hf-mirror.com/blog
oa_news.html|https://openai.com/news/
anthropic_news.html|https://www.anthropic.com/news
deepmind_blog.html|https://deepmind.google/discover/blog/
qbitai.html|https://www.qbitai.com/
jiqizhixin.html|https://www.jiqizhixin.com/
ithome.html|https://www.ithome.com/
hn_front.html|https://news.ycombinator.com/
LIST

fetch_one(){
  line="$1"
  name="${line%%|*}"; url="${line#*|}"
  code=$(curl -sS -m 90 -A "$UA" -L "$url" -o "$D/$name" -w "%{http_code}" 2>/dev/null)
  if [ ! -f "$D/$name" ]; then : > "$D/$name"; fi
  size=$(wc -c < "$D/$name" 2>/dev/null | tr -d ' ')
  echo "$code ${size:-0} $name"
}
export -f fetch_one

grep -E '^hf_|^or_' $D/list.txt | xargs -P 4 -I{} bash -c 'fetch_one "$@"' _ {} > $D/log_hf.txt 2>&1
grep -vE '^hf_|^or_' $D/list.txt | xargs -P 6 -I{} bash -c 'fetch_one "$@"' _ {} > $D/log_site.txt 2>&1
cat $D/log_hf.txt $D/log_site.txt | sort > $D/log.txt
echo "TOTAL $(wc -l < $D/log.txt)"
awk '{print $1}' $D/log.txt | sort | uniq -c | sort -rn
