set -e
cd /home/user/work91
cp /mnt/project-files/flowcharts-v8/source/build8.py build9.py
sed -i "s#file:///home/user/work8/panels/#file:///mnt/project-files/flowcharts-v8/source/panels/#; s#file:///home/user/work8/kit/#file:///mnt/project-files/art-v8/avatar-kit-v8/#" build9.py
sed -i "s#CR = 'file:///mnt/project-files/flowcharts-v9/source/crops/'#CR = 'file:///mnt/project-files/flowcharts-v9-1/source/crops/'#" new9.py
python3 patch91.py > /dev/null
python3 - <<'P'
import re
s=open('/home/user/work91/build9.py').read(); new=open('/home/user/work91/new9.py').read(); n91=open('/home/user/work91/new91.py').read()
new=new.replace("page(14, TOTAL, 'F5","page(15, TOTAL, 'F5").replace("'13-F5在線沒動作'","'14-F5在線沒動作'").replace("page(15, TOTAL, '主持控台","page(17, TOTAL, '主持控台").replace("'14-主持控台'","'16-主持控台'")
for a,b in [('05-S5完成下一段','05-S5同框演10秒'),('06-S6解鎖','07-S6解鎖'),('07-S7鏡頭同框','08-S7鏡頭同框'),('08-S8換邊','09-S8換邊'),('09-F1斷線','10-F1斷線'),('10-F2鏡頭','11-F2鏡頭'),('11-F3骨架','12-F3骨架')]: new=new.replace(a,b)
k="for f in [p0, p1, p2, p3, p4, p5, p6, p7, p8, f1, f2, f3, f4, pend_page, sim1, sim2, sim3]:"
assert k in s
s=s.replace(k,new+"\n"+n91+"\n\nfor f in [p0, p1, p2, p3, p4, p5, p5b, p6, p7, p8, f1, f2, f3, f4, f5, f6, host_page, pend_page, sim1, sim2, sim3]:")
open('/home/user/work91/build9.py','w').write(s)
P
rm -rf out; python3 build9.py /home/user/work91/out v9.1 2>&1 | grep -v gvt1 | tail -3
