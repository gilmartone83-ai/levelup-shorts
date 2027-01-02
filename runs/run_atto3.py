import sys; sys.path.insert(0,'.')
import engine36 as E, specs_atto3 as P
if sys.argv[1]=='thumb': E.thumb(P.S,'../out4/thumb')
else: print(E.render(P.S,'../out4/v.mp4'))
