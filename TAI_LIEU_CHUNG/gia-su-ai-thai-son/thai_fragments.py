#!/usr/bin/env python3
"""Exact spoken fragments for internal mode, mirroring template buildQueue qParts/aParts."""
import base64, json, os, re
OUT=os.path.expanduser('~/workspace/gia-su-ai-do-bai')
def lessons():
    html=open(os.path.join(OUT,'index.html'),encoding='utf-8').read()
    b=base64.b64decode(re.search(r'DATA_B64="([^"]+)"',html).group(1)); k=b'HL-GIASU-2026'
    return json.loads(bytes(c^k[i%len(k)] for i,c in enumerate(b)))
def clean(t): return re.sub(r'\s+',' ',re.sub(r'%%HLIMG\d+%%','',str(t or ''))).strip()
def norm_speak(t):
    t=re.sub(r'%%HLIMG\d+%%','',str(t or ''))
    for a,b in [(r'\bSGK\b','sách giáo khoa'),(r'\bADN\b','a đê en'),(r'\bARN\b','a rờ en'),(r'\bATP\b','a tê pê'),(r'CO2','C O hai'),(r'H2O','H hai O'),(r'\bDNA\b','đê en a'),(r'\bRNA\b','rờ en a')]:
        t=re.sub(a,b,t,flags=re.I)
    # So khoanh tron doc thanh chu (chot 10/12/2026): doan le 1 ky tu khoanh tron
    # lam VieNeu tra WAV rong; chuan hoa khong doi noi dung cau hoi/dap an.
    for a,b in zip('①②③④⑤⑥⑦⑧⑨⑩⑪⑫⑬⑭⑮⑯⑰⑱⑲⑳',
                   ['một','hai','ba','bốn','năm','sáu','bảy','tám','chín','mười',
                    'mười một','mười hai','mười ba','mười bốn','mười lăm','mười sáu',
                    'mười bảy','mười tám','mười chín','hai mươi']):
        t=t.replace(a,b)
    return re.sub(r'\s+',' ',t).strip()
def fragments(L):
    parts=[]
    mc=L.get('mc') or []
    if not mc:
        base=[f'Nêu nội dung chính của bài "{L["ten"]}".',f'Nêu 3 ý trọng tâm em nhớ nhất trong bài "{L["ten"]}".',f'Giải thích một khái niệm quan trọng trong bài "{L["ten"]}".',f'Nêu ví dụ thực tế liên quan bài "{L["ten"]}".',f'Bài "{L["ten"]}" giúp em vận dụng điều gì vào học tập/đời sống?']
        parts += base + [L['ten'],'Đúng.']
        for i,q in enumerate(base[:3]):
            parts += [f'Tình huống {i+1}: {q}',f'Nhận định: Nội dung bài "{L["ten"]}" cần nắm ý chính và vận dụng vào thực tế. Đúng hay Sai? Giải thích.']
    else:
        # Level 1 and 2 use first five MC; fillers only if fewer.
        for q in mc[:5]:
            parts += [clean(q[0]),clean(q[1][q[2]])]
        if len(mc)<5:
            for x in (L.get('sa') or []):
                if len(mc)+len([1])>=5: pass
                parts += [clean(x[0]),clean(x[1])]
            parts.append('Nhắc lại kiến thức trọng tâm:')
        parts.append('Giải thích cơ chế, ý nghĩa và phân biệt các ý trong tư liệu sau:')
        tf=L.get('tf')
        if len(mc)<5 and tf:
            parts.append('Nhận định sau Đúng hay Sai? Giải thích, nếu sai hãy sửa lại:')
            for t,d in zip(tf[1],tf[2]): parts += [clean(t),'Đúng.' if d else 'Sai.']
        sits=[]
        if tf: sits.append((tf[0],[(t,bool(d)) for t,d in zip(tf[1],tf[2])]))
        if L.get('tf2'): sits.append((L['tf2'][0],[(t,bool(d)) for t,d in zip(L['tf2'][1],L['tf2'][2])]))
        idx=0
        while len(sits)<3:
            q=mc[idx%len(mc)]; items=[(clean(o),j==q[2]) for j,o in enumerate(q[1])]
            items=items[idx%len(items):]+items[:idx%len(items)]
            sits.append((f"Tình huống thực tiễn liên quan bài {L['ten']}: {clean(q[0])} Xét tính đúng/sai của mỗi nhận định và giải thích ngắn.",items)); idx+=1
        for si,(sit,items) in enumerate(sits[:3]):
            parts.append(f'Tình huống {si+1}: {clean(sit)}')
            for ii,(t,d) in enumerate(items):
                parts += [f"Nhận định {'abcd'[ii]}: {clean(t)}",'Nhận định này Đúng hay Sai? Giải thích ngắn.','Đúng.' if d else 'Sai.',clean(t)]
    parts.append('Đáp án chuẩn:')
    seen=set(); out=[]
    for p in parts:
        x=norm_speak(p)
        if x and x not in seen: seen.add(x); out.append(x)
    return out
if __name__=='__main__':
    import collections
    ls=lessons(); allf=[]; by=collections.Counter(); chars=collections.Counter()
    for L in ls:
        f=fragments(L); allf+=f; by[L['mon']]+=len(f); chars[L['mon']]+=sum(map(len,f))
    u=set(allf)
    print('lessons',len(ls),'instances',len(allf),'unique',len(u),'unique_chars',sum(map(len,u)))
    for m in by: print(m,by[m],chars[m])
