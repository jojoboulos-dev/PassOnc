#!/bin/bash
# usage: ship.sh "commit message"
set -e
cd /home/claude/work
python3 tools/build.py bank data.json > /tmp/b.log
head -1 /tmp/b.log; grep -E "errs|dups" /tmp/b.log
python3 - <<'PY'
d=open('/home/claude/work/data.json').read().replace('</','<\\/')
t=open('/home/claude/work/app/template.html').read().replace('__DATA__',d)
open('/home/claude/work/PassOnc/index.html','w').write(t)
PY
python3 tools/test2.py 2>&1 | tail -1
rm -rf PassOnc/source/bank && cp -r bank PassOnc/source/bank && cp data.json version.json PassOnc/source/ && cp data.json version.json PassOnc/ && cp app/template.html PassOnc/source/app/ && cp tools/*.py tools/*.sh PassOnc/source/tools/
cd /home/claude/passonc && rm -rf source/bank && cp -r /home/claude/work/PassOnc/. . && git add -A
git -c user.name="jojoboulos-dev" -c user.email="jojoboulos-dev@users.noreply.github.com" commit -qm "$1

Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_019QRixQPLPHcgjPTaVtWrHZ"
git -c push.negotiate=true push -q origin main 2>&1 | grep -iv "moved\|location\|remote:" || true
git log --oneline | head -1
