import sys; sys.path.insert(0,'.')
import engine38 as E, specs_statlong as P
if sys.argv[1]=='thumb': E.thumb(P.S,'../out6/thumb')
else: print(E.render(P.S,'../out6/v.mp4'))
