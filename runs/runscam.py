import sys; sys.path.insert(0,'.')
import engine32 as E, specs_scam as S
E.thumb(S.S,'out/thumb_scam'); E.render(S.S,'out/v_scam.mp4'); print('done',flush=True)
