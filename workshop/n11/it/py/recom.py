# makes the comic pictures again from the stored layers: recom.py name name ... (or all)
import sys,os,glob; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); import numpy as np,post
O='/tmp/claude-0/-home-user/e392792f-a61d-5883-a532-8dc523d4cbba/scratchpad/n11/it/out/'; P=set(open(O+'paper.txt').read().split()) if os.path.exists(O+'paper.txt') else set()
for n in sys.argv[1:] or sorted(os.path.basename(f)[:-4] for f in glob.glob(O+'*.npz')): im=post.load(O+n+'.png'); post.save(post.comic(im,np.load(O+n+'.npz'),n in P),O+n+'.c.webp'); post.save(post.real(im),O+n+'.r.webp')
