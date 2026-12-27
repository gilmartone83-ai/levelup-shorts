import sys; sys.path.insert(0,'engines'); sys.path.insert(0,'specs')
import engine32 as E, specs_tank as S
E.thumb(S.S,'out/thumb_tank')
d=E.render(S.S,'out/v_tank.mp4'); print('done',d,flush=True)
