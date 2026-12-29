# apk.py FILE.apk REPO name...: are these files in the app the same as in the repo?
import sys, zipfile, hashlib, os
z=zipfile.ZipFile(sys.argv[1]); R=sys.argv[2]; bad=0; n=0
for i in z.infolist():
    if not i.filename.startswith('assets/www/') or i.is_dir(): continue
    f=os.path.join(R,i.filename[11:]); n+=1
    if not os.path.exists(f): print('only in the app',i.filename); continue
    if hashlib.sha1(open(f,'rb').read()).digest()!=hashlib.sha1(z.read(i)).digest(): bad+=1; print('different',i.filename)
names={i.filename[11:] for i in z.infolist()}; print(n,'files,',bad,'different;','missing:',[x for x in sys.argv[3:] if x not in names])
