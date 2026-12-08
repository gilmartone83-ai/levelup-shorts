import sys; sys.path.insert(0,'.')
import engine as E, specs as S
for sp in S.ALL:
    E.thumb(sp, f"out/thumb_{sp['key']}")
    E.render(sp, f"out/v_{sp['key']}.mp4")
    print('done', sp['key'], flush=True)
