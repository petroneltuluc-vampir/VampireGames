# raw takes of the three sentences with several free voices
import sherpa_onnx as so, soundfile as sf, numpy as np, sys, time
S='/tmp/claude-0/-home-user/e392792f-a61d-5883-a532-8dc523d4cbba/scratchpad/voice/'; D=S+'dl/tts/kokoro-multi-lang-v1_0/'
c=so.OfflineTtsConfig(model=so.OfflineTtsModelConfig(kokoro=so.OfflineTtsKokoroModelConfig(model=D+'model.onnx',voices=D+'voices.bin',tokens=D+'tokens.txt',data_dir=D+'espeak-ng-data',dict_dir=D+'dict',lexicon=D+'lexicon-gb-en.txt,'+D+'lexicon-zh.txt'),num_threads=2,provider='cpu'),max_num_sentences=1)
t=so.OfflineTts(c); print('speakers',t.num_speakers,t.sample_rate)
V=dict(fenrir=14,onyx=17,michael=16,adam=11,daniel=24,fable=25,george=26,lewis=27,alex=29,nicola=36)
L=dict(a='Where is he?',b='Where is he?!',c='WHERE is he?!',d='I want him dead! Now!',e='I want him dead now!!!',f='I want him DEAD! NOW!')
for v,i in V.items():
    for k,x in L.items():
        a=t.generate(x,sid=i,speed=.92); y=np.array(a.samples); sf.write(S+'raw/%s-%s.wav'%(v,k),y,a.sample_rate)
    print(v,'%.2f s'%(len(y)/a.sample_rate),flush=True)
