#!/usr/bin/env bash
# Upload one local media file (video or image) to GHL Media Storage and print its permanent URL.
# Runs on her computer, from departamentos/conteudo/. The key is read from departamentos/conteudo/.env (GHL_PIT=) and never printed.
# Usage: scripts/media-to-ghl.sh <file> <name-in-ghl>
# Claude's shell on her computer stops any command after about 3 minutes and can't run one in the
# background, so the upload gives up on its own first and says why, instead of dying halfway.
# Exit codes (the skill turns each into a plain message for her):
#   0  uploaded; stdout is the permanent URL, nothing else
#   2  TOO_SLOW: the connection could not send the whole file in time
#   3  REJECTED: MCM answered with an error (size, type, key)
#   4  NETWORK: could not reach MCM (offline, blocked site, connection dropped)
#   1  usage or key problem
set -uo pipefail
here="$(cd "$(dirname "$0")/.." && pwd)"
token="$(grep '^GHL_PIT=' "$here/.env" 2>/dev/null | cut -d= -f2- | tr -d ' \r\n"')"
[ -n "$token" ] || { echo "No GHL_PIT in $here/.env" >&2; exit 1; }
[ $# -eq 2 ] || { echo "Usage: scripts/media-to-ghl.sh <file> <name-in-ghl>" >&2; exit 1; }
f="$1"; name="$2"
[ -f "$f" ] || { echo "File not found: $f" >&2; exit 1; }
case "${f##*.}" in
  mp4|MP4) type="video/mp4" ;; mov|MOV) type="video/quicktime" ;;
  png|PNG) type="image/png" ;; jpg|JPG|jpeg|JPEG) type="image/jpeg" ;;
  *) echo "Unsupported file type: $f" >&2; exit 1 ;;
esac
limit="${MEDIA_UPLOAD_MAX_SECONDS:-165}"
mb() { awk -v b="$1" 'BEGIN { printf "%.1f", b / 1048576 }'; }
size="$(wc -c < "$f" | tr -d ' ')"
start="$(date +%s)"
errf="$(mktemp)"; trap 'rm -f "$errf"' EXIT

try_upload() {
  curl -sS --connect-timeout 20 --max-time "$1" -X POST "https://services.leadconnectorhq.com/medias/upload-file" \
    -H "Authorization: Bearer $token" -H "Version: 2021-07-28" -H "Accept: application/json" \
    -F "file=@$f;type=$type" -F "hosted=false" -F "name=$name" \
    -w '\n%{http_code} %{size_upload}' 2>"$errf"
}

resp="$(try_upload "$limit")"; rc=$?
elapsed=$(( $(date +%s) - start ))
# One quick second try, only when the first failed fast on the network (not on time).
if [ "$rc" -ne 0 ] && [ "$rc" -ne 28 ] && [ "$elapsed" -lt 30 ]; then
  sleep 3
  resp="$(try_upload $(( limit - elapsed - 3 )))"; rc=$?
  elapsed=$(( $(date +%s) - start ))
fi

last="$(printf '%s\n' "$resp" | tail -1)"
code="${last%% *}"; sent="${last##* }"
body="$(printf '%s\n' "$resp" | sed '$d')"
case "$sent" in ''|*[!0-9.]*) sent=0 ;; esac

if [ "$rc" -eq 28 ]; then
  echo "TOO_SLOW: sent $(mb "${sent%.*}") of $(mb "$size") MB in ${elapsed}s; the connection is too slow to send this file in one go" >&2
  exit 2
fi
if [ "$rc" -ne 0 ]; then
  echo "NETWORK: curl error $rc after ${elapsed}s: $(tr -d '\r' < "$errf" | tail -1)" >&2
  exit 4
fi
if [ "$code" != "201" ] && [ "$code" != "200" ]; then
  echo "REJECTED: HTTP $code, file $(mb "$size") MB: $body" >&2
  exit 3
fi
url="$(printf '%s' "$body" | python3 -c 'import sys,json; print(json.load(sys.stdin)["url"])' 2>/dev/null)"
[ -n "$url" ] || { echo "REJECTED: HTTP $code but no URL in the answer: $body" >&2; exit 3; }
echo "$url"
