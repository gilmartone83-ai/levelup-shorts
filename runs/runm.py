import sys; sys.path.insert(0,'.')
import engine7 as E, specs_money as S
E.thumb(S.S,'m/thumb')
E.render(S.S,'m/v.mp4'); print('done',flush=True)
