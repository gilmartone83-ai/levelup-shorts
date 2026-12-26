import sys; sys.path.insert(0,'../engines'); sys.path.insert(0,'../specs')
import engine32 as E, specs_deathloop as S
E.thumb(S.S,'thumb_deathloop')
d=E.render(S.S,'v_deathloop.mp4'); print('done',d,flush=True)
