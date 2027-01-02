import sys; sys.path.insert(0,'.')
import engine34 as E, specs_fantasma as P
if sys.argv[1]=='thumb': E.thumb(P.S,'../out2/thumb')
else: print(E.render(P.S,'../out2/v.mp4'))
