import engine18 as E, specs_randy as P, sys
if sys.argv[1]=='thumb': E.thumb(P.S,'q/thumb')
else: print(E.render(P.S,'q/v.mp4'))
