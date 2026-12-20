# voice slice(s) + ducked music + sound effects -> -14 LUFS.  audio.json: {"voice":[{"src":s,"dur":s,"at":s}],"music":{"file":"a.wav","from":s,"gain":-18},"sfx":[{"file":"04_Whoosh.wav","at":s,"gain":-8}]}
import json,sys,os,subprocess as sp
d,v,o=sys.argv[1:4]; root=sys.argv[4]
dur=json.load(open(d+'/spec.json'))['duration']; p=d+'/audio.json'
if not os.path.exists(p): sp.check_call(['ffmpeg','-v','error','-y','-i',v,'-c','copy',o]); print('no audio.json, silent'); sys.exit()
a=json.load(open(p)); inp=['-i',v]; fc=[]; mix=[]; n=1
def add(path,chain,l):
    global n; inp.extend(['-i',path]); fc.append(f'[{n}:a]aformat=sample_rates=48000:channel_layouts=stereo,{chain}[{l}]'); n+=1
vs=[]
for i,x in enumerate(a.get('voice',[])):
    add(root+'/kit/voice.wav',f"atrim={x['src']}:{x['src']+x['dur']},asetpts=PTS-STARTPTS,afade=t=in:d=0.01,afade=t=out:st={max(0,x['dur']-0.02)}:d=0.02,adelay={int(x['at']*1000)}:all=1",f'v{i}'); vs.append(f'[v{i}]')
if vs: fc.append(''.join(vs)+f'amix=inputs={len(vs)}:normalize=0,apad=whole_dur={dur},asplit[vo][sc]'); mix.append('[vo]')
m=a.get('music')
if m:
    add(root+'/kit/'+os.path.basename(m['file']),f"atrim={m.get('from',0)}:{m.get('from',0)+dur},asetpts=PTS-STARTPTS,volume={m.get('gain',-18)}dB,afade=t=out:st={dur-0.5}:d=0.5",'mu')
    if vs: fc.append('[mu][sc]sidechaincompress=threshold=0.03:ratio=4:attack=15:release=250[mm]')
    else: fc.append('[mu]anull[mm]')
    mix.append('[mm]')
elif vs: fc.append('[sc]anullsink')
for i,x in enumerate(a.get('sfx',[])[:60]):
    add(root+'/kit/sfx/'+os.path.basename(x['file']),f"volume={x.get('gain',-10)}dB,adelay={int(max(0,x['at'])*1000)}:all=1",f's{i}'); mix.append(f'[s{i}]')
fc.append(''.join(mix)+f'amix=inputs={len(mix)}:normalize=0,apad=whole_dur={dur},atrim=0:{dur},loudnorm=I=-14:TP=-1.5:LRA=9[a]')
sp.check_call(['ffmpeg','-v','error','-y',*inp,'-filter_complex',';'.join(fc),'-map','0:v','-map','[a]','-c:v','copy','-c:a','aac','-b:a','256k','-ar','48000','-t',str(dur),'-movflags','+faststart',o]); print('mixed',os.path.basename(o))
