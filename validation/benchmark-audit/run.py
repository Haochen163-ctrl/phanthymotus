import subprocess,os,pathlib,json,tarfile,tempfile,platform,time,sys
out=pathlib.Path('/audit/validation/benchmark-audit')
root=pathlib.Path(tempfile.mkdtemp(prefix='bounded-core-'))
summary=[]
prefix='repeat-' if len(sys.argv)>1 else ''
for name in (['integration','main'] if prefix else ['main','integration']):
 dest=root/name;dest.mkdir()
 with tarfile.open(out/(name+'.tar')) as t:t.extractall(dest,filter='data')
 run=root/(name+'-runtime');run.mkdir()
 env={**os.environ,'DB_PATH':str(run/'data.db'),'PYTHONPATH':'src','PYTEST_DISABLE_PLUGIN_AUTOLOAD':'1'}
 cmd=['python3','-m','pytest','-p','pytest_asyncio.plugin','tests','-q','--junitxml='+str(out/(prefix+name+'-full.xml'))]
 started=time.time()
 with (out/(prefix+name+'-full.log')).open('w') as log:
  result=subprocess.run(cmd,cwd=dest/'agent-core',env=env,stdout=log,stderr=subprocess.STDOUT)
 summary.append({'variant':name,'cwd':str(dest/'agent-core'),'DB_PATH':env['DB_PATH'],'command':cmd,'exitCode':result.returncode,'seconds':round(time.time()-started,2)})
 (out/(prefix+'results.json')).write_text(json.dumps(summary,indent=2))
