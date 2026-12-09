#!/usr/bin/env python3
"""Resumable Thai Son pack generator. Run with vieneu_spike venv python.
Usage: gen_thai_batch.py [--subject NAME] [--grade N] [--limit N] [--offset N]
Priority order is lesson order in index data (CNNN, Sinh, Vat li, Toan, ... CNCN last).
A lesson is marked complete in audio/packs.json only after its pack is built and
every exact spoken fragment is present in audio/manifest.json.
"""
import argparse, hashlib, json, os, re, subprocess, sys, time, unicodedata
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from thai_fragments import lessons, fragments
OUT=os.path.expanduser('~/workspace/gia-su-ai-do-bai'); AUD=os.path.join(OUT,'audio')
CACHE=os.path.join(OUT,'work','thai_cache'); os.makedirs(CACHE,exist_ok=True); os.makedirs(AUD,exist_ok=True)
def imul(a,b):
    r=(a&0xffffffff)*(b&0xffffffff)&0xffffffff
    return r-0x100000000 if r>=0x80000000 else r
def cyrb53(s):
    h1=0xdeadbeef-0x100000000; h2=0x41c6ce57
    for ch in s:
        c=ord(ch); h1=imul(h1^c,2654435761); h2=imul(h2^c,1597334677)
    h1=imul(h1^((h1&0xffffffff)>>16),2246822507)^imul(h2^((h2&0xffffffff)>>13),3266489909)
    h2=imul(h2^((h2&0xffffffff)>>16),2246822507)^imul(h1^((h1&0xffffffff)>>13),3266489909)
    return f"{h2&0xffffffff:08x}{h1&0xffffffff:08x}"
def slug(s):
    s=unicodedata.normalize('NFD',s).encode('ascii','ignore').decode().lower()
    return re.sub(r'[^a-z0-9]+','-',s).strip('-')
def key(L): return f"{L['mon']}|{L['khoi']}|{L['so']}"
def pack_name(L): return f"pack-{slug(L['mon'])}-{L['khoi']}-bai{slug(str(L['so']))}.mp3"
def load_json(p,default):
    try: return json.load(open(p,encoding='utf-8'))
    except Exception: return default
def save_json(p,obj):
    tmp=p+'.tmp'; json.dump(obj,open(tmp,'w',encoding='utf-8'),ensure_ascii=False,separators=(',',':')); os.replace(tmp,p)
def duration(p):
    return float(subprocess.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',p]).decode().strip())
def main():
    ap=argparse.ArgumentParser(); ap.add_argument('--subject'); ap.add_argument('--grade',type=int)
    ap.add_argument('--limit',type=int,default=1); ap.add_argument('--offset',type=int,default=0)
    ap.add_argument('--batch-size',type=int,default=4); ap.add_argument('--cache-only',action='store_true'); a=ap.parse_args()
    ls=lessons()
    order=["Công nghệ nông nghiệp","Sinh học","Vật lí","Toán","Ngữ văn","Hoá học","Lịch sử","Địa lí","Kinh tế & Pháp luật","Tin học","Quốc phòng – An ninh","Hoạt động trải nghiệm, hướng nghiệp","Thể dục","Công nghệ công nghiệp"]
    def lesson_no(x):
        m=re.search(r'\d+',str(x['so'])); return int(m.group()) if m else 999
    ls.sort(key=lambda x:(order.index(x['mon']) if x['mon'] in order else 99,x['khoi'],lesson_no(x),str(x['so'])))
    if a.subject: ls=[x for x in ls if x['mon']==a.subject]
    if a.grade: ls=[x for x in ls if x['khoi']==a.grade]
    man_path=os.path.join(AUD,'manifest.json'); packs_path=os.path.join(AUD,'packs.json')
    manifest=load_json(man_path,{}); packs=load_json(packs_path,{'complete':[]})
    complete=set(packs.get('complete',[]))
    # Seed the two pre-existing verified packs if manifest covers them.
    for L in lessons():
        if all(cyrb53(x) in manifest for x in fragments(L)): complete.add(key(L))
    todo=[L for L in ls if key(L) not in complete][a.offset:a.offset+a.limit]
    print('complete_before',len(complete),'todo',[(x['mon'],x['khoi'],x['so']) for x in todo],flush=True)
    if not todo:
        packs['complete']=sorted(complete); save_json(packs_path,packs); return
    from vieneu import Vieneu
    tts=Vieneu()
    silence=os.path.join(CACHE,'silence.mp3')
    if not os.path.exists(silence):
        subprocess.run(['ffmpeg','-y','-v','error','-f','lavfi','-i','anullsrc=r=24000:cl=mono','-t','0.3','-codec:a','libmp3lame','-b:a','32k',silence],check=True)
    for L in todo:
        frags=fragments(L); pack=pack_name(L); t0=time.time(); parts=[]; entries={}; offset=0.0
        print('LESSON',key(L),L['ten'],'fragments',len(frags),'pack',pack,flush=True)
        # Generate missing cached fragments in small batches; reuse duplicates across lessons.
        missing=[x for x in frags if not os.path.exists(os.path.join(CACHE,cyrb53(x)+'.mp3'))]
        for i in range(0,len(missing),a.batch_size):
            chunk=missing[i:i+a.batch_size]; bt=time.time()
            try:
                audios=tts.infer_batch(chunk,voice='Thái Sơn',max_batch_size=a.batch_size)
                if len(audios)!=len(chunk): raise RuntimeError('batch length mismatch')
            except Exception as e:
                print('batch fallback',repr(e),flush=True); audios=[tts.infer(x,voice='Thái Sơn') for x in chunk]
            for text,audio in zip(chunk,audios):
                h=cyrb53(text); wav=os.path.join(CACHE,h+'.wav'); mp3=os.path.join(CACHE,h+'.mp3')
                tts.save(audio,wav)
                subprocess.run(['ffmpeg','-y','-v','error','-i',wav,'-codec:a','libmp3lame','-b:a','32k','-ac','1',mp3],check=True)
                os.remove(wav)
            print(' generated',min(i+a.batch_size,len(missing)),'/',len(missing),round(time.time()-bt,1),'s',flush=True)
        if a.cache_only:
            print('CACHE_DONE',key(L),'sec',round(time.time()-t0,1),flush=True); continue
        for text in frags:
            mp3=os.path.join(CACHE,cyrb53(text)+'.mp3'); dur=duration(mp3)
            entries[cyrb53(text)]=[pack,round(offset,3),round(dur,3)]; parts.append(mp3); offset+=dur+0.3
        lst=os.path.join(CACHE,pack+'.txt')
        with open(lst,'w',encoding='utf-8') as f:
            for p in parts: f.write(f"file '{p}'\nfile '{silence}'\n")
        tmp_pack=os.path.join(AUD,pack+'.tmp.mp3')
        subprocess.run(['ffmpeg','-y','-v','error','-f','concat','-safe','0','-i',lst,'-codec:a','libmp3lame','-b:a','32k','-ac','1',tmp_pack],check=True)
        os.replace(tmp_pack,os.path.join(AUD,pack))
        manifest.update(entries); complete.add(key(L))
        save_json(man_path,manifest); packs['complete']=sorted(complete); save_json(packs_path,packs)
        print('PACK_DONE',key(L),pack,os.path.getsize(os.path.join(AUD,pack)),'sec',round(time.time()-t0,1),'complete',len(complete),flush=True)
    print('ALL_DONE complete',len(complete),flush=True)
if __name__=='__main__': main()
