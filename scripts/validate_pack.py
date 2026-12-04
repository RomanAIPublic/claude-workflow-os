#!/usr/bin/env python3
import json, pathlib, re, sys
root=pathlib.Path(__file__).resolve().parent.parent
settings=json.loads((root/'.claude/settings.json').read_text())
assert settings['permissions']['defaultMode']=='plan'
assert settings['permissions']['disableAutoMode']=='disable'
assert settings['permissions']['disableBypassPermissionsMode']=='disable'
assert len(settings['hooks']['PreToolUse'])==1
skills=list((root/'.claude/skills').glob('*/SKILL.md'))
assert len(skills)==33, len(skills)
for s in skills:
 text=s.read_text(encoding='utf-8')
 assert text.startswith('---\n'), s
 assert 'disable-model-invocation: true' in text, s
 assert re.search(r'^name: [a-z0-9-]+$',text,re.M), s
 assert 'aprob' in text.lower() or 'approval' in text.lower(), s
for agent in (root/'.claude/agents').glob('*.md'):
 text=agent.read_text()
 assert text.startswith('---\n')
 assert 'model:' in text and 'tools:' in text
print('PASS: settings JSON, 33 skills, agents and approval guidance')
