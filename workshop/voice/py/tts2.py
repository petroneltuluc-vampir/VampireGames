import sherpa_onnx as so, soundfile as sf, numpy as np
S='/tmp/claude-0/-home-user/e392792f-a61d-5883-a532-8dc523d4cbba/scratchpad/voice/'; D=S+'dl/tts/kokoro-multi-lang-v1_0/'
c=so.OfflineTtsConfig(model=so.OfflineTtsModelConfig(kokoro=so.OfflineTtsKokoroModelConfig(model=D+'model.onnx',voices=D+'voices.bin',tokens=D+'tokens.txt',data_dir=D+'espeak-ng-data',dict_dir=D+'dict',lexicon=D+'lexicon-us-en.txt,'+D+'lexicon-zh.txt'),num_threads=2,provider='cpu'),max_num_sentences=1)
t=so.OfflineTts(c)
for n,x,v,sp in (('h1','I want HIM dead! Now!',14,.8),('h2','I want him... dead! Now!',14,.8),('h3','I want... him... DEAD! NOW!',14,.85),('h4','I want him dead! Now!',14,.7),('h5','I want him DEAD! NOW!',16,.8),('h6','I want HIM, dead! Now!',14,.8)):
    a=t.generate(x,sid=v,speed=sp); y=np.array(a.samples); sf.write(S+'raw/%s.wav'%n,y,a.sample_rate); print(n,'%.2f'%(len(y)/a.sample_rate))
