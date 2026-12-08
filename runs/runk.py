import engine17 as E, specs_kelly as P, sys
if sys.argv[1]=='thumb': E.thumb(P.S,'k/thumb')
else: print(E.render(P.S,'k/v.mp4'))
