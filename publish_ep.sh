#!/bin/bash
# Publish one episode to GitHub: push repo, tag, create release, upload every
# <prefix>*.mp4 in /home/user, verify each asset with a range GET (expect 206),
# then delete the local MP4s.
#
#   ./publish_ep.sh 73 "EP73 — BepiColombo: Two Spacecraft Around Mercury" "one-line summary"
#
# The token is read from /home/user/.github_token and is never written anywhere.
set -euo pipefail

EP="${1:?usage: publish_ep.sh <EP> [release title] [body]}"
TITLE="${2:-EP$EP}"
EXTRA="${3:-}"
TAG="ep$EP"
REPO="amaniimtuniversity-ux/v2"
API="https://api.github.com/repos/$REPO"
TOKEN=$(cat /home/user/.github_token)
cd /home/user/ur_repo

FILES=(/home/user/ep${EP}_*.mp4)
if [ ! -e "${FILES[0]}" ]; then echo "no ep${EP}_*.mp4 files found"; exit 1; fi

echo "== 1. push repo =="
git remote remove origin 2>/dev/null || true
git remote add origin "https://x-access-token:${TOKEN}@github.com/${REPO}.git"
git push origin HEAD:main
git tag -f "$TAG" -m "$TITLE"
git push -f origin "$TAG"

echo "== 2. create release =="
BODY=$(python3 - "$TAG" "$TITLE" "$EXTRA" <<'PY'
import json,sys
tag,title,extra=sys.argv[1],sys.argv[2],sys.argv[3]
print(json.dumps({"tag_name":tag,"name":title,"body":extra or title}))
PY
)
REL=$(curl -sS -X POST -H "Authorization: Bearer $TOKEN" -H "Accept: application/vnd.github+json" -d "$BODY" "$API/releases")
ID=$(python3 -c "import sys,json;print(json.load(sys.stdin).get('id',''))" <<<"$REL")
if [ -z "$ID" ]; then echo "RELEASE CREATE FAILED:"; echo "$REL"; exit 1; fi
echo "  release id: $ID"

echo "== 3. upload assets =="
for f in "${FILES[@]}"; do
  n=$(basename "$f")
  out=$(curl -sS -X POST -H "Authorization: Bearer $TOKEN" -H "Content-Type: video/mp4" \
        --data-binary "@$f" "https://uploads.github.com/repos/$REPO/releases/$ID/assets?name=$n")
  python3 - "$n" <<PY
import sys,json
d=json.loads('''$out''')
print('  ', sys.argv[1], d.get('state','?'), d.get('size','?'), d.get('browser_download_url','')[-55:])
PY
done

echo "== 4. verify (expect 206) =="
ok=1
for f in "${FILES[@]}"; do
  n=$(basename "$f")
  code=$(curl -s -o /dev/null -w "%{http_code}" -r 0-1023 -L "https://github.com/$REPO/releases/download/$TAG/$n")
  echo "  $n -> $code"
  [ "$code" = "206" ] || ok=0
done
if [ "$ok" != "1" ]; then echo "VERIFY FAILED — local MP4s kept"; exit 1; fi

echo "== 5. local MP4s kept (set PURGE_LOCAL=1 to delete) =="
[ "${PURGE_LOCAL:-0}" = "1" ] && rm -f "${FILES[@]}" || true
echo "DONE — https://github.com/$REPO/releases/tag/$TAG"
