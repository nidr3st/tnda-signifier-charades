set -e
cd /home/user/work9
cp /mnt/project-files/flowcharts-v8/source/build8.py build9.py
sed -i "s#file:///home/user/work8/panels/#file:///mnt/project-files/flowcharts-v8/source/panels/#; s#file:///home/user/work8/kit/#file:///mnt/project-files/art-v8/avatar-kit-v8/#" build9.py
python3 patch9.py > /dev/null
python3 - <<'P'
s=open('/home/user/work9/build9.py').read(); new=open('/home/user/work9/new9.py').read()
k="for f in [p0, p1, p2, p3, p4, p5, p6, p7, p8, f1, f2, f3, f4, pend_page, sim1, sim2, sim3]:"
s=s.replace(k,new+"\n\nfor f in [p0, p1, p2, p3, p4, p5, p6, p7, p8, f1, f2, f3, f4, f5, host_page, pend_page, sim1, sim2, sim3]:")
open('/home/user/work9/build9.py','w').write(s)
P
rm -rf out; python3 build9.py /home/user/work9/out v9 2>&1 | grep -v gvt1 | tail -2
