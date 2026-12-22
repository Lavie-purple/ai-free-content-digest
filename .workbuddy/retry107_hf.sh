#!/bin/bash
UA="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36"
D=tmp_107_s
for n in hf_touchanything.json hf_touchwam_wiki.json hf_inkling2mini.json hf_xingvl2.json hf_livoice.json hf_nvfp4_qwen4.json hf_ergo_nvfp4.json hf_mistralai_NemoChonk-Nano-95B-A7B-Preview.json hf_mistralai_NemoChonk-Flash-422B-A24B-Preview.json hf_google_embeddinggemma-biomed.json hf_litert-community_embeddinggemma-biomed-740m-litert-lm.json hf_hydra1flash.json hf_ggml-org_embeddinggemma-biomed-GGUF.json hf_muse_glimmer.json hf_intellect4.json hf_intellect4_bf16.json hf_nexic.json hf_nexic_flash.json hf_cascade3.json hf_papers.html; do
  url=$(grep "^${n}|" $D/list.txt | head -1 | cut -d'|' -f2)
  code=$(curl -sS -m 60 -A "$UA" -L "$url" -o "$D/$n" -w "%{http_code}" 2>/dev/null)
  echo "$code $(wc -c < $D/$n) $n"
  sleep 2
done
