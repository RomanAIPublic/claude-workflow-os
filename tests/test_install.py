#!/usr/bin/env python3
import subprocess, tempfile, sys, pathlib
root=pathlib.Path(__file__).resolve().parent.parent
with tempfile.TemporaryDirectory() as t:
 path=pathlib.Path(t)
 script=root/'scripts/install.py'
 p=subprocess.run([sys.executable,str(script),'--target',t],text=True,capture_output=True)
 assert p.returncode==0
 assert list(path.iterdir())==[]
 p=subprocess.run([sys.executable,str(script),'--target',t,'--apply'],text=True,capture_output=True)
 assert p.returncode==3 and list(path.iterdir())==[]
 p=subprocess.run([sys.executable,str(script),'--target',t,'--apply','--confirm','I_APPROVE_INSTALL'],text=True,capture_output=True)
 assert p.returncode==0
 assert (path/'CLAUDE.md').exists() and (path/'.claude/settings.json').exists()
 before=(path/'CLAUDE.md').read_bytes()
 p=subprocess.run([sys.executable,str(script),'--target',t,'--apply','--confirm','I_APPROVE_INSTALL'],text=True,capture_output=True)
 assert p.returncode==4 and (path/'CLAUDE.md').read_bytes()==before
print('PASS: dry run, confirmation required, installation, refusal to overwrite')
