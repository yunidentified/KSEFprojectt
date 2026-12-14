"""Regenerate the fixed-seed scenarios and repeat the published policy search."""
from pathlib import Path
import argparse,subprocess,sys,os,shutil
ROOT=Path(__file__).resolve().parent
ap=argparse.ArgumentParser();ap.add_argument('--node',default='node');ap.add_argument('--audit-only',action='store_true')
args=ap.parse_args()
node=shutil.which(args.node) or str(Path(args.node).resolve())
env=os.environ.copy();env['PATH']=str(Path(node).parent)+os.pathsep+env.get('PATH','')
def run(name,*options):
    subprocess.run([sys.executable,'-X','utf8',str(ROOT/'code'/name),*options],cwd=ROOT,env=env,check=True)
if not args.audit_only:
    run('validate_partial_engine.py')
    run('generate_fixed.py','--seed','20261130','--paths','100')
    run('validate_real_scenarios.py','--node',node)
    run('run_optimization.py','--node',node,'--budget','25')
    run('analyze_reexecution.py','--node',node)
for script in ['audit_optimization_independent.py','audit_gp_choices.py','audit_log_ei.py']:
    run(script)
print('All requested numerical checks passed.')
