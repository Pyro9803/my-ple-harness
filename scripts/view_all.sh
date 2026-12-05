#!/usr/bin/env bash
# Shows every dev run in one Harbor viewer: links each runs/<run>/attempt*/jobs/<job> into runs/_all/.
# Re-run it after a new run to pick that run up. Usage: scripts/view_all.sh [port]
set -euo pipefail
runs=${PLE_DIR:-$(cd "$(dirname "$0")/../../ple" && pwd)}/runs
mkdir -p "$runs/_all"
find "$runs/_all" -maxdepth 1 -type l -delete
for job in "$runs"/*/attempt*/jobs/*/; do
  [ -f "$job/config.json" ] || continue
  rel=${job#"$runs"/}
  ln -sfn "$job" "$runs/_all/$(echo "${rel%/}" | sed 's#/jobs/#-#; s#/#-#g')"
done
ls "$runs/_all"
exec harbor view "$runs/_all" --jobs -p "${1:-8090}"
