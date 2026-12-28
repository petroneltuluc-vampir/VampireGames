# patches the game page: every old text must stand there exactly once
import sys
SRC='/tmp/claude-0/-home-user/e392792f-a61d-5883-a532-8dc523d4cbba/scratchpad/dev/p/base-1.106.html'; OUT='/tmp/claude-0/-home-user/e392792f-a61d-5883-a532-8dc523d4cbba/scratchpad/dev/vampire.html'
T=[open(SRC).read()]
def rep(a,b,n=1):
    c=T[0].count(a)
    if c!=n: print('NOT FOUND' if not c else f'{c} TIMES',repr(a[:140])); sys.exit(1)
    T[0]=T[0].replace(a,b)
css=rep
def body(): return T[0]
def save(): open(OUT,'w').write(T[0]); print(len(T[0]),'characters')
