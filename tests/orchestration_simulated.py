#!/usr/bin/env python3
"""Exercise actual Bash control flow with a simulated Docker adapter, not containers."""
from pathlib import Path
import json,os,shutil,subprocess,sys,tempfile
root=Path(__file__).resolve().parents[1]
fake=r'''import json,os,sys
from pathlib import Path
p=Path(os.environ['FAKE_STATE']);s=json.loads(p.read_text()) if p.exists() else {'container':{},'network':{},'volume':{},'images':[],'calls':[]}
a=sys.argv[1:];s['calls'].append(a)
def save():p.write_text(json.dumps(s))
def finish(code=0, output=''):
 save()
 if output:print(output)
 sys.exit(code)
def option(key):return a[a.index(key)+1] if key in a else ''
if a==['info']:finish()
if a[0] in ('container','network','volume') and a[1]=='inspect':
 kind=a[0]; name=a[-1]; obj=s[kind].get(name)
 if obj is None:finish(1)
 fmt=option('--format')
 if 'Labels' in fmt:finish(output=obj['owner'])
 if 'NetworkSettings' in fmt:finish(output='yes')
 if '.Image' in fmt:finish(output='sha256:fake')
 if 'State.Running' in fmt:finish(output='true' if obj.get('running') else 'false')
 if 'State.Status' in fmt:finish(output=name+': running')
 finish(output=json.dumps(obj))
if a[0] in ('network','volume') and a[1]=='create':
 s[a[0]][a[-1]]={'owner':option('--label').split('=',1)[1]};finish(output=a[-1])
if a[0] in ('network','volume') and a[1]=='rm':
 s[a[0]].pop(a[-1],None);finish()
if a[0]=='run':
 s['container'][option('--name')]={'owner':option('--label').split('=',1)[1],'running':True}
 finish(output='container-id')
if a[0]=='rm':s['container'].pop(a[-1],None);finish()
if a[0]=='start':s['container'][a[-1]]['running']=True;finish()
if a[0]=='exec':
 if 'pg_isready' in a and os.environ.get('FAKE_NOT_READY')=='1':finish(1)
 if a[-1]=='migrate' and os.environ.get('FAKE_MIGRATE_FAIL')=='1':finish(5)
 finish(output='Schema ready.' if a[-1]=='migrate' else '')
if a[0]=='build':
 if os.environ.get('FAKE_BUILD_FAIL')=='1':finish(1)
 s['images'].append(option('--tag'));finish()
if a[:2]==['image','inspect']:finish(0 if a[-1] in s['images'] else 1, 'sha256:fake' if '--format' in a else '')
if a[0] in ('tag','push'):finish()
finish(98, 'UNSUPPORTED '+repr(a))
'''
checks=[]
with tempfile.TemporaryDirectory() as td:
 t=Path(td); repo=t/'repo';shutil.copytree(root,repo,ignore=shutil.ignore_patterns('build','.git','.env','.sis-lock','__pycache__'))
 b=t/'bin';b.mkdir();(b/'docker').write_text('#!'+sys.executable+'\n'+fake);(b/'docker').chmod(0o755)
 state=t/'state.json'
 env=dict(os.environ,PATH=str(b)+':/usr/bin:/bin',FAKE_STATE=str(state),POSTGRES_PASSWORD='test-pass',DB_READY_TIMEOUT='1',SIS_PROJECT='sis-check')
 def run(script,*args,code=0,extra=None):
  e=env| (extra or {})
  r=subprocess.run(['/bin/bash',str(repo/'scripts'/script),*args],env=e,text=True,capture_output=True,timeout=20)
  if r.returncode!=code:raise AssertionError(f'{script} code={r.returncode}, expected={code}\n{r.stdout}\n{r.stderr}')
  return r
 def data():return json.loads(state.read_text())
 def reset_state():
  if state.exists():state.unlink()
 def ok(name):checks.append(name);print('PASS',name)
 run('start.sh');run('start.sh');s=data()
 assert len(s['container'])==2 and len(s['network'])==1 and len(s['volume'])==1
 assert not (repo/'.sis-lock').exists();ok('start twice retains one DB/network/volume; releases lock')
 run('stop.sh');run('stop.sh');s=data()
 assert not s['container'] and not s['network'] and len(s['volume'])==1;ok('stop twice retains volume')
 run('reset.sh','--yes');run('reset.sh','--yes');s=data()
 assert not s['container'] and not s['network'] and not s['volume'];ok('reset twice removes volume')
 run('reset.sh',code=1);ok('reset requires explicit --yes')
 reset_state();run('start.sh',code=1,extra={'FAKE_BUILD_FAIL':'1'});s=data()
 assert not s['container'] and not s['network'] and len(s['volume'])==1
 assert not (repo/'.sis-lock').exists();ok('build failure cleans new resources and keeps volume')
 reset_state();run('start.sh',code=1,extra={'FAKE_NOT_READY':'1'});s=data()
 assert not s['container'] and not s['network'] and len(s['volume'])==1;ok('readiness timeout cleanup')
 reset_state();run('start.sh',code=5,extra={'FAKE_MIGRATE_FAIL':'1'});s=data()
 assert not s['container'] and not s['network'] and len(s['volume'])==1;ok('migration failure cleanup')
 reset_state();run('start.sh');s=data();s['container']['sis-check-db']['owner']='someone-else';state.write_text(json.dumps(s))
 run('stop.sh',code=1);assert len(data()['container'])==2;ok('refuses to remove unowned resources')
 reset_state(); marker=t/'injected'
 (repo/'.env').write_text('POSTGRES_PASSWORD=$(touch '+str(marker)+')\nSIS_PROJECT=file-project\n')
 run('start.sh');assert not marker.exists();assert 'sis-check-db' in data()['container'];ok('literal .env parsing and environment override')
 (repo/'.env').unlink();run('stop.sh');(repo/'.sis-lock').mkdir();run('start.sh',code=1)
 assert (repo/'.sis-lock').exists();(repo/'.sis-lock').rmdir();ok('concurrent operation lock is respected')
 reset_state();run('start.sh',code=1,extra={'POSTGRES_PASSWORD':'change-this-password'})
 assert not state.exists() or not data()['container'];ok('example password rejected before creating resources')
print(len(checks),'simulated orchestration checks passed (no real Docker execution).')
