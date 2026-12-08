import engine20 as E, specs_tga as P, sys
if sys.argv[1]=='thumb': E.thumb(P.S,'t/thumb')
else: print(E.render(P.S,'t/v.mp4'))
