import engine16 as E, specs_poe as P, sys
if sys.argv[1]=='thumb': E.thumb(P.S,'p/thumb')
else: print(E.render(P.S,'p/v.mp4'))
