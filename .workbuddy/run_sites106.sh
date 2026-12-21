#!/bin/bash
UA="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36"
D=tmp_106_s
export UA D
fetch_one(){
  line="$1"
  name="${line%%|*}"; url="${line#*|}"
  code=$(curl -sS -m 45 -A "$UA" -L "$url" -o "$D/$name" -w "%{http_code}" 2>/dev/null)
  if [ ! -f "$D/$name" ]; then : > "$D/$name"; fi
  size=$(wc -c < "$D/$name" 2>/dev/null | tr -d ' ')
  echo "$code ${size:-0} $name"
}
export -f fetch_one
grep -vE '^(or_|hf_)' $D/list.txt | grep -v '^LIST$' | xargs -P 6 -I{} bash -c 'fetch_one "$@"' _ {} > $D/log_site.txt 2>&1
echo DONE $(wc -l < $D/log_site.txt)
