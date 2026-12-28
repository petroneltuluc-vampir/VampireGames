import patch, os
for f in ['p1.py','p2.py','p3.py','p4.py']:
    if os.path.exists(f): exec(compile(open(f).read(),f,'exec'))
patch.save()
