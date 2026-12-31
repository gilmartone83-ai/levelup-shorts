import sys; sys.path[:0]=['.','../specs']
import engine32 as E, specs_vault as S
E.thumb(S.S,'../v32/thumb')
E.render(S.S,'../v32/v.mp4'); print('done',flush=True)
