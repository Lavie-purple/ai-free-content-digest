#!/bin/bash
# 097 期核验：096 期强制动作 10 条 + 本期新发布一手（窗口 12/11 09:05 → 12/12 19:40）
UA="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36"
D=tmp_098_s
mkdir -p $D
export UA D
cat > $D/list.txt <<'LIST'
or_free.json|https://openrouter.ai/api/v1/models?max_price=0
or_all.json|https://openrouter.ai/api/v1/models
or_batch.json|https://openrouter.ai/api/v1/models?q=%3Abatch
or_tee.json|https://openrouter.ai/api/v1/models?q=%3Atee
or_minimax.json|https://openrouter.ai/api/v1/models?q=minimax-m4
or_qwen4.json|https://openrouter.ai/api/v1/models?q=qwen4
or_tinsel.json|https://openrouter.ai/api/v1/models?q=tinsel
or_ling.json|https://openrouter.ai/api/v1/models?q=ling-
or_glm53.json|https://openrouter.ai/api/v1/models?q=glm-5.3
or_free_suffix.json|https://openrouter.ai/api/v1/models?q=%3Afree
or_muse.json|https://openrouter.ai/api/v1/models?q=muse-ember
or_particle.json|https://openrouter.ai/api/v1/models?q=particle
or_glm54.json|https://openrouter.ai/api/v1/models?q=glm-5.4
hf_qwen4_35b.json|https://hf-mirror.com/api/models/Qwen/Qwen4-35B-A3B
hf_qwen4_35bfp8.json|https://hf-mirror.com/api/models/Qwen/Qwen4-35B-A3B-FP8
hf_qwen4_gguf200.json|https://hf-mirror.com/api/models?search=Qwen4-35B-A3B-GGUF&limit=200
hf_author_qwen.json|https://hf-mirror.com/api/models?author=Qwen&sort=createdAt&direction=-1&limit=40
hf_author_openbmb.json|https://hf-mirror.com/api/models?author=openbmb&sort=createdAt&direction=-1&limit=20
hf_minicpm5.json|https://hf-mirror.com/api/models/openbmb/MiniCPM5-15B-A2.5B
hf_minicpm5_gguf.json|https://hf-mirror.com/api/models/openbmb/MiniCPM5-15B-A2.5B-GGUF
hf_author_minimax.json|https://hf-mirror.com/api/models?author=MiniMaxAI&sort=createdAt&direction=-1&limit=20
hf_minimax_m4.json|https://hf-mirror.com/api/models?search=MiniMax-M4&limit=20
hf_author_baidu.json|https://hf-mirror.com/api/models?author=baidu&limit=200
hf_author_tencent.json|https://hf-mirror.com/api/models?author=tencent&sort=createdAt&direction=-1&limit=25
hf_author_nvidia.json|https://hf-mirror.com/api/models?author=nvidia&sort=createdAt&direction=-1&limit=25
hf_author_moonshot.json|https://hf-mirror.com/api/models?author=moonshotai&sort=createdAt&direction=-1&limit=15
hf_author_sii.json|https://hf-mirror.com/api/models?author=sii-nex&limit=20
hf_author_deepseek.json|https://hf-mirror.com/api/models?author=deepseek-ai&sort=createdAt&direction=-1&limit=15
hf_author_amazon.json|https://hf-mirror.com/api/models?author=Amazon-FMR&limit=20
hf_author_xingchen.json|https://hf-mirror.com/api/models?author=XingChen-AGI&limit=200
hf_xing41.json|https://hf-mirror.com/api/models/XingChen-AGI/Xing4.1-Preview
hf_hy4.json|https://hf-mirror.com/api/models/tencent/Hy4
hf_hy4_base.json|https://hf-mirror.com/api/models/tencent/Hy4-base
hf_hy4_flash.json|https://hf-mirror.com/api/models/tencent/Hy4-flash
hf_hy4_fp8.json|https://hf-mirror.com/api/models/tencent/Hy4-flash-FP8
hf_hy4_fbase.json|https://hf-mirror.com/api/models/tencent/Hy4-flash-base
hf_inkling_mini.json|https://hf-mirror.com/api/models/thinkingmachines/Inkling-2-Mini
hf_kimi31.json|https://hf-mirror.com/api/models/moonshotai/Kimi-K3.1-Pro
hf_longcat25.json|https://hf-mirror.com/api/models/meituan-longcat/LongCat-2.5
hf_longcat20.json|https://hf-mirror.com/api/models/meituan-longcat/LongCat-2.0
hf_ernie_base.json|https://hf-mirror.com/api/models/baidu/ERNIE-5.5-Flash-Base
hf_ernie_basebf16.json|https://hf-mirror.com/api/models/baidu/ERNIE-5.5-Flash-Base-BF16
hf_ernie_prev.json|https://hf-mirror.com/api/models/baidu/ERNIE-5.5-Flash-Preview
hf_ernie_fp8.json|https://hf-mirror.com/api/models/baidu/ERNIE-5.5-Flash-Preview-FP8
hf_ernie_bf16.json|https://hf-mirror.com/api/models/baidu/ERNIE-5.5-Flash-Preview-BF16
hf_ternary.json|https://hf-mirror.com/api/models/prism-ml/Ternary-Bonsai-2.5-27B-GGUF
hf_unlimited_svg.json|https://hf-mirror.com/api/models/baidu/Unlimited-SVG
hf_phai_m1.json|https://hf-mirror.com/api/models/PhaiModelLab/Phai-M1
hf_ming.json|https://hf-mirror.com/api/models/inclusionAI/Ming-Image-0.2-Design
hf_trending.json|https://hf-mirror.com/api/models?sort=trendingScore&limit=40
hf_new.json|https://hf-mirror.com/api/models?sort=createdAt&limit=50
hf_blog.html|https://hf-mirror.com/blog
hf_papers.html|https://hf-mirror.com/papers
hf_ergo.json|https://hf-mirror.com/api/models/Amazon-FMR/Ergo
hf_ergo_bf16.json|https://hf-mirror.com/api/models/Amazon-FMR/Ergo-bf16
hf_ergo_mxfp8.json|https://hf-mirror.com/api/models/Amazon-FMR/Ergo-mxfp8
hf_lumine2.json|https://hf-mirror.com/api/models/LumineResearch/Lumine2
hf_phanes_author.json|https://hf-mirror.com/api/models?author=PHANES-AI&limit=50
hf_phanes_datasets.json|https://hf-mirror.com/api/datasets?author=PHANES-AI&limit=50
hf_touchanything.json|https://hf-mirror.com/api/models/PHANES-AI/TouchAnything-v2
hf_touchwam_wiki.json|https://hf-mirror.com/api/models/PHANES-AI/TouchWAM-Pretrain
gh_touchwam.json|https://api.github.com/repos/PhanesAI/TouchWAM
gh_nex.json|https://api.github.com/repos/sii-nex/Nex-N3-266B-Base
gh_trending.html|https://github.com/trending?since=daily
ag_home.html|https://antigravity.google/
ag_pricing.html|https://antigravity.google/pricing
grok_pricing.html|https://grok.com/pricing
minimax_pricing.html|https://platform.minimaxi.com/document/price
minimax_news.html|https://www.minimaxi.com/news
minimax_m4blog.html|https://www.minimaxi.com/blog/m4
runware_pricing.html|https://runware.ai/pricing
runway_pricing.html|https://runway.com/pricing
runway_pricing2.html|https://runway.com/pricing
oa_news.html|https://openai.com/news/
anthropic_news.html|https://www.anthropic.com/news
deepmind_blog.html|https://deepmind.google/discover/blog/
gblog_ai.html|https://blog.google/technology/ai/
meta_blog.html|https://ai.meta.com/blog/
mistral_news.html|https://mistral.ai/news
xai_news.html|https://x.ai/news
deepseek_news.html|https://www.deepseek.com/zh/news
qwen_blog.html|https://qwen.ai/blog
zhipu_models.html|https://docs.bigmodel.cn/cn/guide/start/model-overview
moonshot.html|https://platform.moonshot.cn/docs
volcengine.html|https://www.volcengine.com/docs/82379/1099320
hunyuan.html|https://hunyuan.tencent.com/
stepfun.html|https://www.stepfun.com/
kling.html|https://klingai.com/
jiqizhixin.html|https://www.jiqizhixin.com/
qbitai.html|https://www.qbitai.com/
ithome.html|https://www.ithome.com/
leiphone.html|https://www.leiphone.com/category/aikeji
infoq.html|https://www.infoq.cn/topic/AI
36kr_ai.html|https://36kr.com/channel/ai
geekpark.html|https://www.geekpark.net/
hn_front.html|https://news.ycombinator.com/
simon.html|https://simonwillison.net/
techcrunch_ai.html|https://techcrunch.com/category/artificial-intelligence/
verge_ai.html|https://www.theverge.com/ai-artificial-intelligence
decoder.html|https://the-decoder.com/
producthunt_ai.html|https://www.producthunt.com/topics/artificial-intelligence
cac_news.html|https://www.cac.gov.cn/
miit_news.html|https://www.miit.gov.cn/
caict.html|https://www.caict.ac.cn/
sf_models.html|https://siliconflow.cn/models
ms_models.html|https://modelscope.cn/models
aihot_home.html|https://aihot.news/
aihot_free.html|https://aihot.news/free-tokens
freellm.html|https://freellm.net/
opencode_zen.html|https://opencode.ai/docs/zen
lmarena.html|https://lmarena.ai/leaderboard
aa_home.html|https://artificialanalysis.ai/
autoclaw_news.html|https://autoclaw.zhipuai.cn/blog/news
autoclaw_m11w5.html|https://autoclaw.zhipuai.cn/blog/news/M11W5
autoclaw_m11w6.html|https://autoclaw.zhipuai.cn/blog/news/M11W6
bailian_models.html|https://help.aliyun.com/zh/model-studio/models
xfyun.html|https://xfyun.cn/doc/
baidu_cloud.html|https://cloud.baidu.com/doc/index.html
pangu.html|https://www.huaweicloud.com/product/pangu.html
qoder_m4.html|https://docs.qoder.com/zh/events/minimax-m4-discount
qoder_events.html|https://docs.qoder.com/zh/events
qoder_cn_m4.html|https://docs.qoder.cn/events/minimax-m4-discount
fal_happywan.html|https://fal.ai/happy-wan
devin_models.html|https://docs.devin.ai/desktop/models
devin_changelog.html|https://docs.devin.ai/changelog
cursor_changelog.html|https://cursor.com/changelog
copilot_plans.html|https://github.com/features/copilot/plans
windsurf_pricing.html|https://windsurf.com/pricing
trae_pricing.html|https://www.trae.ai/pricing
kimi_blog.html|https://www.kimi.com/blog
runway_news.html|https://runwayml.com/news
openai_pricing.html|https://openai.com/api/pricing/
anthropic_pricing.html|https://www.anthropic.com/pricing
deepseek_pricing.html|https://api-docs.deepseek.com/quick_start/pricing
zhipu_bigmodel.html|https://www.bigmodel.cn/pricing
volcengine_free.html|https://www.volcengine.com/docs/82379/1099320
doubao_work.html|https://www.doubao.com/work
doubaowork.html|https://doubao-work.com/
devin_pricing.html|https://docs.devin.ai/desktop/pricing
glm54.html|https://docs.bigmodel.cn/cn/guide/start/model-overview
aihot_vx.html|https://aihot.virxact.com/
radarai.html|https://radarai.top/
aitop100.html|https://aitop100.cn/
bestblogs.html|https://www.bestblogs.dev/
hn_algolia.json|https://hn.algolia.com/api/v1/search?query=AI&tags=story
openai_index_astra.html|https://openai.com/index/introducing-gpt-6-3-astra/
openai_chatgpt_pricing.html|https://openai.com/chatgpt/pricing/
anthropic_engineering.html|https://www.anthropic.com/engineering
meta_ai_blog.html|https://ai.meta.com/blog/
nvidia_blog.html|https://blogs.nvidia.com/
ms_ai_blog.html|https://blogs.microsoft.com/ai/
mistral_news.html|https://mistral.ai/news
xai_news.html|https://x.ai/news
perplexity_blog.html|https://www.perplexity.ai/hub/blog
cognition_blog.html|https://cognition.ai/blog
stability_news.html|https://stability.ai/news
runway_news2.html|https://runwayml.com/news
cursor_changelog2.html|https://cursor.com/changelog
trae_pricing2.html|https://www.trae.ai/pricing
windsurf_pricing2.html|https://windsurf.com/pricing
modelscope_models.html|https://modelscope.cn/models
sf_models2.html|https://siliconflow.cn/models
papers_hf.html|https://huggingface.co/papers
ithome_ai.html|https://www.ithome.com/zt/ai
qbitai2.html|https://www.qbitai.com/
jiqizhixin2.html|https://www.jiqizhixin.com/
LIST
# 已验收默认值提示：HF 详情串行 1 秒，OR/站点并行
fetch_one(){
  line="$1"
  name="${line%%|*}"; url="${line#*|}"
  code=$(curl -sS -m 90 -A "$UA" -L "$url" -o "$D/$name" -w "%{http_code}" 2>/dev/null)
  if [ ! -f "$D/$name" ]; then : > "$D/$name"; fi
  size=$(wc -c < "$D/$name" 2>/dev/null | tr -d ' ')
  echo "$code ${size:-0} $name"
}
export -f fetch_one

grep -E '^or_' $D/list.txt | xargs -P 4 -I{} bash -c 'fetch_one "$@"' _ {} > $D/log_or.txt 2>&1
grep -E '^hf_' $D/list.txt | xargs -P 2 -I{} bash -c 'fetch_one "$@"' _ {} > $D/log_hf.txt 2>&1
grep -vE '^(or_|hf_)' $D/list.txt | xargs -P 6 -I{} bash -c 'fetch_one "$@"' _ {} > $D/log_site.txt 2>&1
cat $D/log_or.txt $D/log_hf.txt $D/log_site.txt | sort > $D/log.txt
echo "TOTAL $(wc -l < $D/log.txt)"
awk '{print $1}' $D/log.txt | sort | uniq -c | sort -rn
