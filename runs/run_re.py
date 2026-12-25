import sys; sys.path.insert(0,'.')
import engine32 as E32, specs_re as S
E32.thumb(S.S,'out/thumb_re')
print('dur',E32.render(S.S,'out/v_re.mp4'),flush=True)
