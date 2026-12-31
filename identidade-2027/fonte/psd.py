"""Gera PSD em 2x a partir das pecas: python psd.py A-feliz2027 B-capa ..."""
import sys,subprocess,os,shutil
N=sys.argv[1:]
for n in N: shutil.rmtree('cam/'+n,ignore_errors=True); shutil.copy(n+'.png',n+'.bak.png')
print(subprocess.run(['node','rend.js','1','2',*N],capture_output=True,text=True).stdout)
for n in N: os.replace(n+'.png',n+'@psd.png'); os.replace(n+'.bak.png',n+'.png')
r=subprocess.run(['node','--max-old-space-size=6000','psd.js','psd',*N],capture_output=True,text=True); print(r.stdout,r.stderr[-1500:])
