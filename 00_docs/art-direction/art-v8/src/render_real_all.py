import sys, os, time; sys.path.insert(0, os.path.dirname(__file__))
import paper_real as R, parts as PT, scene_khh as S
PT.paper = lambda w, h, c, seed=1, mott=0.028, fiber=0.03: R.paper_real(w, h, c, seed, max(mott, 0.04), 1.0)
PT.place = R.place_real
t = time.time()
PT.build_all('/mnt/project-files/art-v8/avatar-kit-v9')
print('parts', round(time.time() - t))
S.sheet = R.sheet_real
import pose
S.build.__globals__['figure']  # ensure
src = open(S.__file__).read()
