import sys; sys.path.insert(0,'.')
import engine8 as E8, specs_vice as S
E8.thumb(S.S,'v/thumb')
E8.render(S.S,'v/v.mp4'); print('done',flush=True)
