#!/bin/bash
UA="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36"
D=tmp_113_s
while IFS='|' read -r name url; do
  [ -z "$name" ] && continue
  code=$(curl -sS -m 60 -A "$UA" -L "$url" -o "$D/$name" -w "%{http_code}" 2>/dev/null)
  size=$(wc -c < "$D/$name" 2>/dev/null | tr -d ' ')
  echo "$code $size $name"
  sleep 0.6
done <<'LIST'
ling33.json|https://hf-mirror.com/api/models/inclusionAI/Ling-3.3-flash
hf_dory_gguf.json|https://hf-mirror.com/api/models/nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-GGUF
hf_dory_nvfp4.json|https://hf-mirror.com/api/models/nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-NVFP4
hf_dory_bf16.json|https://hf-mirror.com/api/models/nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16
hf_glm54.json|https://hf-mirror.com/api/models/zai-org/GLM-5.4
hf_glm54_bf16.json|https://hf-mirror.com/api/models/zai-org/GLM-5.4-BF16
hf_glm54_fp8.json|https://hf-mirror.com/api/models/zai-org/GLM-5.4-FP8
hf_hy41_flash.json|https://hf-mirror.com/api/models/tencent/Hy4.1-flash
hf_hy41_int4.json|https://hf-mirror.com/api/models/tencent/Hy4.1-flash-INT4
hf_author_inclusion.json|https://hf-mirror.com/api/models?author=inclusionAI&sort=createdAt&direction=-1&limit=20
LIST
