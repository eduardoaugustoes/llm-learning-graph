#!/bin/zsh
# finish.sh B10 "log text": keep the branch's build script, mark it done, rebuild live.json, commit
set -e; cd ~/llm-learning-graph; b=$1
s=<scratchpad>/$b
for f in build.py build_$b.py; do [ -f $s/$f ] && cp $s/$f "research_notes/Recursive expansion/build_$b.py"; done
python3 viewer/payload.py state $b done "$2"
python3 viewer/payload.py bundle
git add viewer "research_notes/Recursive expansion" && git commit -qm "Branch $b expanded to foundations" && git log --oneline | head -1
