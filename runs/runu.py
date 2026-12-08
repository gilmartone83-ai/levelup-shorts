import engine19 as E, specs_patch as P, sys
if sys.argv[1]=='thumb': E.thumb(P.S,'u/thumb')
else: print(E.render(P.S,'u/v.mp4'))
