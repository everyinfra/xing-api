#!/usr/bin/env bash
# Xing API 的 curl 示例：所有能力都发到同一个地址，只换 action 和 params。
# curl examples for the Xing API: every capability uses the same URL; only action and params change.
#
#   export EVERYINFRA_API_KEY=<your API key>
#   bash examples/curl.sh jobs "software engineer"
#   bash examples/curl.sh job_detail "<job url>"                             # jobs 结果里的 url / the url from a jobs row
#   bash examples/curl.sh company sap                                        # 公司短名 / a company short name
#   bash examples/curl.sh profile https://www.xing.com/profile/Lars_Hinrichs # https://www.xing.com/profile/<名字> / a profile url
set -euo pipefail
: "${EVERYINFRA_API_KEY:?Set EVERYINFRA_API_KEY first: https://everyinfra.com/docs#quickstart}"
action=${1:?"usage: bash examples/curl.sh <jobs|job_detail|company|profile> <value>"}
value=${2:?"value: a keyword, a job url, a company name or a profile url"}

case "$action" in
  jobs)                 params="{\"keyword\":\"$value\"}" ;;
  job_detail | profile) params="{\"url\":\"$value\"}" ;;
  company)              params="{\"company\":\"$value\"}" ;;
  *) echo "unknown action: $action (use jobs, job_detail, company or profile)" >&2; exit 2 ;;
esac

curl -sS -X POST https://api.everyinfra.com/api/v1/social \
  -H "Authorization: Bearer $EVERYINFRA_API_KEY" \
  -H "Content-Type: application/json" \
  -d "{\"platform\":\"xing\",\"action\":\"$action\",\"params\":$params}"
echo
