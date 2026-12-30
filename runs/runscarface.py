import sys; sys.path.insert(0,'.')
import engine35 as E, specs_scarface as S
E.thumb(S.S,'out/thumb_scarface'); E.render(S.S,'out/v_scarface.mp4'); print('done',flush=True)
