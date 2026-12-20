#!/bin/bash
# Usage: GAME=/path/to/unity/project tools/run_matches.sh <out dir> <bot: random|saving|a:b> <first seed> <matches> [-telemetrySet Card.field=value,...] [-telemetryHoldout]
# Plays in a throw-away copy of the game, so the real project is never touched.
set -euo pipefail
: "${GAME:?set GAME to the Unity project folder}"
UNITY=${UNITY:-$(ls -d /Applications/Unity/Hub/Editor/"$(awk '/m_EditorVersion:/{print $2}' "$GAME/ProjectSettings/ProjectVersion.txt")"/Unity.app/Contents/MacOS/Unity)}
mkdir -p "$1"; out=$(cd "$1" && pwd)
# the commit names the game only if the game itself (not the editor tools) has no uncommitted change
commit=$(git -C "$GAME" rev-parse --short=12 HEAD)
[ -z "$(git -C "$GAME" status --porcelain -- Assets/Scripts Assets/Football Assets/Resources Assets/Exported Assets/Scenes)" ] || commit="$commit-dirty"
copy=$(mktemp -d "${TMPDIR:-/tmp}/matches.XXXXXX"); trap 'rm -rf "$copy" 2>/dev/null || { sleep 3; rm -rf "$copy"; }' EXIT # Unity's helpers may still be closing
for d in Assets Packages ProjectSettings Library; do cp -Rc "$GAME/$d" "$copy/$d"; done
log="$out/${2/:/-}_$3.log"
"$UNITY" -batchmode -nographics -quit -projectPath "$copy" -executeMethod MatchTelemetry.Run -logFile "$log" \
  -telemetryOut "$out" -telemetryBot "$2" -telemetrySeed "$3" -telemetryMatches "$4" -telemetryCommit "$commit" "${@:5}" \
  || { grep -E 'error CS|Exception|reserved' "$log" | head; exit 1; }
grep TELEMETRY "$log" | head -1
