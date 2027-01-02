import sys; sys.path.insert(0,'.')
import engine33 as E, specs_date27 as P
if sys.argv[1]=='thumb': E.thumb(P.S,'../out/thumb')
else: print(E.render(P.S,'../out/v.mp4'))
