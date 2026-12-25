import sys; sys.path.insert(0,'.')
import engine33 as E33, specs_bank as S
E33.thumb(S.S,'../out/thumb_bank')
print('dur',E33.render(S.S,'../out/v_bank.mp4'),flush=True)
