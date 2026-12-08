import engine21 as E, specs_amiga as P, sys
if sys.argv[1]=='thumb': E.thumb(P.S,'a/thumb')
else: print(E.render(P.S,'a/v.mp4'))
