import sys, os; sys.path.insert(0,'/mnt/project-files/art-v8/src')
import scene_khh as K, scene_ams as A, paper_real as R
for m in (K,A):
    m.sheet = R.sheet_real; m.ROOT='/mnt/project-files/art-v8/avatar-kit-v9'
K.build('/tmp/td3/work/bg_khh.png', avatar=False); A.build('/tmp/td3/work/bg_ams.png', avatar=False)
