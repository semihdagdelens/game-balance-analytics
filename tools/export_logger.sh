#!/bin/bash
# Copies our own Unity editor code here for reading, without the names of the private project it runs in.
set -euo pipefail
cd "$(dirname "$0")/.."
for f in MatchTelemetry SavingFootballBot; do
  perl -pe 's{^using (?!System|UnityEngine|UnityEditor)[\w.]+;}{// using <private game project>;}; s{\b\w+GameConfig\b}{GameConfig}g' \
    "${GAME:?}/Assets/Editor/Telemetry/$f.cs" > "unity-logger/$f.cs"
done
