import sys; sys.path.insert(0,'.')
import engine35 as E, specs_stat as P
if sys.argv[1]=='thumb': E.thumb(P.S,'../out3/thumb')
else: print(E.render(P.S,'../out3/v.mp4'))
