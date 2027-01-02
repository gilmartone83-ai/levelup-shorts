import sys; sys.path.insert(0,'.')
import engine37 as E, specs_atto3long as P
if sys.argv[1]=='thumb': E.thumb(P.S,'../out5/thumb')
else: print(E.render(P.S,'../out5/v.mp4'))
