"""Run from repository root. Full snapshots remain separate from worktrees."""
import io,subprocess,tarfile
from pathlib import Path
root=Path('validation/audit/snapshots');root.mkdir(exist_ok=True)
for name,sha in [('main','9681cf4'),('pr424','670f33c'),('pr392','d8aacc8'),('integration','b598453')]:
 p=root/name;p.mkdir(exist_ok=True)
 tarfile.open(fileobj=io.BytesIO(subprocess.check_output(['git','archive',sha]))).extractall(p,filter='data')
 for f in (p/'agent-core/web').rglob('*'):
  if f.suffix in ('.js','.mjs'): f.write_bytes(f.read_bytes().replace(b'\r\n',b'\n').replace(b'\n',b'\r\n'))
 for phase in ['original','source-lf']:
  if phase=='source-lf':
   f=p/'agent-core/web/js/canvas.js';f.write_bytes(f.read_bytes().replace(b'\r\n',b'\n'))
  result=subprocess.run(['node','--test','--test-reporter=tap',*map(str,(p/'agent-core/web/js').glob('*.test.mjs'))],capture_output=True,text=True,encoding='utf-8')
  Path('validation/audit',name+'-'+phase+'-node.tap').write_text(result.stdout+result.stderr,encoding='utf-8')
