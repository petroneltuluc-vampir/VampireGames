import patch, os
for f in ['film.py','house1.py','house2.py','house3.py','house4.py','house5.py']:
    if os.path.exists(f): exec(compile(open(f).read(),f,'exec'))
patch.save()
