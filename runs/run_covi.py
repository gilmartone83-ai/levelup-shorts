import sys; sys.path.insert(0,'.')
import engine32 as E, specs_covi as P
if sys.argv[1]=='thumb': E.thumb(P.S,'out/thumb')
else: print(E.render(P.S,'out/v.mp4'))
