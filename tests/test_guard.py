#!/usr/bin/env python3
import json, subprocess, pathlib, sys
root=pathlib.Path(__file__).resolve().parent.parent
hook=root/'.claude/hooks/approval_guard.py'
def run(tool,inp):
 p=subprocess.run([sys.executable,str(hook)],input=json.dumps({'tool_name':tool,'tool_input':inp}),text=True,capture_output=True,check=True)
 return json.loads(p.stdout or '{}').get('hookSpecificOutput',{}).get('permissionDecision')
assert run('Edit',{'file_path':'a.ts','new_string':'hello'})=='ask'
assert run('Bash',{'command':'npm test'})=='ask'
assert run('Bash',{'command':'rm -rf .git'})=='deny'
assert run('Bash',{'command':'git reset --hard HEAD'})=='deny'
assert run('mcp__drive__update_file',{'id':'abc'})=='ask'
assert run('Read',{'file_path':'a.ts'}) is None
print('PASS: guard asks for mutations, blocks sampled destructive commands, leaves pure read alone')
