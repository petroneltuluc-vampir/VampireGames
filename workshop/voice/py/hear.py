# what a speech recognition understands
import sherpa_onnx as so, soundfile as sf, numpy as np, sys
from scipy.signal import resample_poly
S='/tmp/claude-0/-home-user/e392792f-a61d-5883-a532-8dc523d4cbba/scratchpad/voice/'; D=S+'dl/asr/sherpa-onnx-whisper-base.en/base.en-'
r=so.OfflineRecognizer.from_whisper(encoder=D+'encoder.int8.onnx',decoder=D+'decoder.int8.onnx',tokens=D+'tokens.txt',num_threads=2,language='en',task='transcribe')
def hear(y,fs):
    y=np.asarray(y,np.float32); y=y.mean(1) if y.ndim>1 else y
    if fs!=16000: g=np.gcd(int(fs),16000); y=resample_poly(y,16000//g,int(fs)//g).astype(np.float32)
    s=r.create_stream(); s.accept_waveform(16000,np.concatenate([np.zeros(3200,np.float32),y/(np.abs(y).max()+1e-9)*.8,np.zeros(6400,np.float32)])); r.decode_stream(s); return s.result.text.strip()
if __name__=='__main__':
    for f in sys.argv[1:]: y,fs=sf.read(f); print(f.split('/')[-1],'|',hear(y,fs))
