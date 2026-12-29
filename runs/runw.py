import sys, os, subprocess
sys.path.insert(0, 'engines'); sys.path.insert(0, 'specs')
OUT = sys.argv[1]
import engine32 as E, specs_gta25 as S
os.makedirs(OUT, exist_ok=True)
E.thumb(S.S, OUT + '/thumb')
dur = E.render(S.S, OUT + '/v.mp4'); print('dur', dur, flush=True)
subprocess.run(['python3', '-I', 'music/chip28.py', OUT + '/m.wav', str(dur + .5)], check=True)
