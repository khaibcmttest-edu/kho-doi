#!/usr/bin/env python3
"""Sinh lai doan SGK (doc 'sach giao khoa') cho cac bai da co pack trong audio/packs.json,
dong lai pack bang cache doan cu. Chay bang python co vieneu, trong thu muc gia-su-ai-do-bai.
Chi doan thieu trong manifest (doan SGK chuan cu) moi sinh moi; doan khac cat tu pack cu."""
import json,os,subprocess,sys
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from thai_fragments import lessons,fragments
from gen_thai_batch import cyrb53,duration
OUT=os.path.expanduser('~/workspace/gia-su-ai-do-bai'); AUD=os.path.join(OUT,'audio')
CACHE=os.path.join(OUT,'work','thai_cache'); TMP=os.path.join(OUT,'work','repack_sgk_tmp')
os.makedirs(CACHE,exist_ok=True); os.makedirs(TMP,exist_ok=True)
man=json.load(open(os.path.join(AUD,'manifest.json'),encoding='utf-8'))
packs=json.load(open(os.path.join(AUD,'packs.json'),encoding='utf-8'))
bykey={f"{L['mon']}|{L['khoi']}|{L['so']}":L for L in lessons()}
todo=[]
for key in packs.get('complete',[]):
    L=bykey.get(key)
    if not L: continue
    miss=[f for f in fragments(L) if cyrb53(f) not in man]
    if miss: todo.append((key,L,miss))
print('lessons need repack',len(todo),'missing segments',sum(len(m) for _,_,m in todo),flush=True)
missing=[]
for _,_,miss in todo:
    for f in miss:
        if f not in missing and not os.path.exists(os.path.join(CACHE,cyrb53(f)+'.mp3')): missing.append(f)
print('segments to generate',len(missing),flush=True)
if missing:
    from vieneu import Vieneu
    tts=Vieneu()
    for i in range(0,len(missing),4):
        chunk=missing[i:i+4]
        try: audios=tts.infer_batch(chunk,voice='Thái Sơn',max_batch_size=4)
        except Exception as e:
            print('batch fallback',repr(e),flush=True); audios=[tts.infer(x,voice='Thái Sơn') for x in chunk]
        for text,audio in zip(chunk,audios):
            h=cyrb53(text); wav=os.path.join(CACHE,h+'.wav'); mp3=os.path.join(CACHE,h+'.mp3')
            tts.save(audio,wav)
            subprocess.run(['ffmpeg','-y','-v','error','-i',wav,'-codec:a','libmp3lame','-b:a','32k','-ac','1',mp3],check=True)
            os.remove(wav); print('generated',h,text[:80],flush=True)
silence=os.path.join(CACHE,'silence.mp3')
if not os.path.exists(silence):
    subprocess.run(['ffmpeg','-y','-v','error','-f','lavfi','-i','anullsrc=r=24000:cl=mono','-t','0.3','-codec:a','libmp3lame','-b:a','32k',silence],check=True)
done=[]
for key,L,miss in todo:
    frags=fragments(L); pack=None
    for f in frags:
        e=man.get(cyrb53(f))
        if e: pack=e[0]; break
    if not pack or not os.path.exists(os.path.join(AUD,pack)):
        print('SKIP no pack',key,pack,flush=True); continue
    parts=[]; entries={}; offset=0.0
    for idx,f in enumerate(frags):
        h=cyrb53(f); seg=os.path.join(TMP,f"{pack}-{idx}.mp3")
        if h in man and man[h][0]==pack:
            start,dur=man[h][1],man[h][2]
            subprocess.run(['ffmpeg','-y','-v','error','-ss',str(start),'-t',str(dur),'-i',os.path.join(AUD,pack),'-codec:a','libmp3lame','-b:a','32k','-ac','1',seg],check=True)
        else:
            seg=os.path.join(CACHE,h+'.mp3'); assert os.path.exists(seg),f
        d=duration(seg); entries[h]=[pack,round(offset,3),round(d,3)]; parts.append(seg); offset+=d+0.3
    lst=os.path.join(TMP,pack+'.txt')
    with open(lst,'w',encoding='utf-8') as fh:
        for p in parts: fh.write(f"file '{p}'\nfile '{silence}'\n")
    tmp_pack=os.path.join(AUD,pack+'.tmp.mp3')
    subprocess.run(['ffmpeg','-y','-v','error','-f','concat','-safe','0','-i',lst,'-codec:a','libmp3lame','-b:a','32k','-ac','1',tmp_pack],check=True)
    os.replace(tmp_pack,os.path.join(AUD,pack)); man.update(entries); done.append(pack)
    print('REPACKED',key,pack,os.path.getsize(os.path.join(AUD,pack)),flush=True)
json.dump(man,open(os.path.join(AUD,'manifest.json'),'w',encoding='utf-8'),ensure_ascii=False,separators=(',',':'))
print('REPACK_DONE packs',len(done)); print('\n'.join(done))
