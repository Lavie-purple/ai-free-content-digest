#!/bin/bash
UA="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36"
D=tmp_112_s
grep -E '^(429|000|502) ' $D/log.txt | awk '{print $3}' | sort -u > $D/retry_names.txt
while read name; do
  [ -z "$name" ] && continue
  url=$(grep "^${name}|" $D/list.txt | head -1 | cut -d'|' -f2-)
  [ -z "$url" ] && continue
  code=$(curl -sS -m 90 -A "$UA" -L --retry 1 "$url" -o "$D/$name" -w "%{http_code}" 2>/dev/null)
  [ ! -f "$D/$name" ] && : > "$D/$name"
  size=$(wc -c < "$D/$name" | tr -d ' ')
  echo "$code $size $name"
  sleep 1
done < $D/retry_names.txt > $D/retry.log
echo DONE; cat $D/retry.log | awk '{print $1}' | sort | uniq -c
