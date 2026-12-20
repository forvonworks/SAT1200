"""Check final PDFs and export the single review sheet. No solutions in the PDFs."""
import sys
sys.dont_write_bytecode=True
import re, unicodedata, subprocess, json, hashlib
from pathlib import Path
import fitz
from build import ROOT, read, vocab, key, arrange
from PIL import Image
def canon(s):
    return re.sub(r'[^a-z0-9]','',unicodedata.normalize('NFKD',s).lower())
def verify(n,render=None):
    d=read(n)
    k=key(n,d)
    pdf=ROOT/f'lesson-{n:02}.pdf'
    doc=fitz.open(pdf)
    assert not doc.is_repaired
    text='';nums=[];labels=[];cols=[]
    for page in doc:
        content=page.get_text()
        text+=content
        assert 'Explicit Detail' in content or d['title'] in content or canon(d['title']) in canon(content)
        if render:
            render.mkdir(exist_ok=True,parents=True)
            page.get_pixmap(matrix=fitz.Matrix(1.35,1.35)).save(str(render/f'{page.number+1}.png'))
        if not nums and 'Easy 1–15' not in content:continue
        spans=[s for b in page.get_text('dict')['blocks'] for l in b['lines'] for s in l['spans'] if 76<s['bbox'][1]<800 and s['text'].strip()]
        full=not any(abs(w['rect'].x0-297.64)<1 and w['rect'].height>500 for w in page.get_drawings())
        for side in ([0] if full else [0,1]):
            pending=None
            for s in spans:
                x,y,x1,y1=s['bbox'];t=s['text'].strip()
                if not full and (x>297)!=side:continue
                assert y1<804 and x>40 and x1<555 and (full or side or x1<286),(n,page.number,t,s['bbox'])
                if 7.8<s['size']<8.1 and t.isdigit():
                    if pending is not None:assert pending=='D',(n,nums[-1],pending)
                    nums.append(int(t));pending=''
                elif re.fullmatch('(Easy|Medium|Hard) [0-9]+–[0-9]+',t):
                    labels.append((t,len(nums)+1))
                elif re.match(r'^\([ABCD]\)',t):
                    assert pending is not None and t[1]=='ABCD'[' ABCD'.index(pending or ' ')],(n,page.number,t,pending)
                    pending=t[1]
            assert pending=='D' or (side==1 and pending is None and nums[-1]==45),(n,page.number,pending,nums[-2:])
    assert nums==list(range(1,46)),(n,nums)
    assert labels==[('Easy 1–15',1),('Medium 16–30',16),('Hard 31–45',31)],(n,labels)
    assert 'Try it yourself using the steps.' in text
    assert text.count('(D)')==47 and 'ANSWER KEY' not in text.upper()
    assert all(text.count(tag)==1 for tag,num in labels)
    source=([d['worked'],d['try']] if n!=1 else [])+d['practice']
    assert len(set(canon(q[0]+q[1]) for q in source))==len(source)
    raw=subprocess.check_output(['pdftotext','-raw',str(pdf),'-']).decode()
    if n==1:
        old=ROOT.parent/'research/english/prototypes/lesson-01-sample-v2.pdf'
        proof=subprocess.check_output(['pdftotext','-raw',str(old),'-']).decode()
        def normalize(t):return canon(re.sub(r'1 Explicit Detail\nSAT 1200\+ \d+\n|Question \d+ continued\n','',t))
        assert normalize(raw.split('Easy 1–15')[0])==normalize(proof.split('Easy 1–15')[0])
    ct=canon(raw)
    # Include punctuation in final answer matching. PDF extraction adds line hyphens.
    def tokens(s):
        s=unicodedata.normalize('NFKC',s)
        return re.sub(r'[\s_~*‐-]','',s).replace("'",'’').replace('−','').replace('“','"').replace('”','"')
    blocks=re.split(r'(?m)^\(A\) ',raw)
    assert len(blocks)==48,(n,len(blocks))
    for i,r in enumerate(source,1 if n==1 else -1):
        rendered=tokens('(A) '+blocks[i+2])
        expected=tokens(''.join('('+letter+') '+s for letter,s in zip('ABCD',arrange(n,i,r,k[i+1]))))
        assert rendered.startswith(expected),(n,i,rendered[:120],expected[:120])
    for i,r in enumerate(source,1 if n==1 else -1):
        options=arrange(n,i,r,k[i+1])
        for field in r[:2]+options:
            assert canon(field) in ct,(n,i,field)
        assert options[ord(k[i+1])-65]==r[2]
    for word,definition,uz in vocab(n):
        assert canon(word+definition+uz) in ct,(n,word)
    print(f'{n:02} OK {len(doc)} pages')
    return len(doc)
def export(ids):
    seen={};unique={}
    sheet=['# SAT1200 English Book 1 · Answer sheet','', 'Teacher reference. Practice numbering restarts with each lesson. The worked example is explained in the lesson.','']
    for n in ids:
        d=read(n);k=key(n,d)
        for w,_,_ in vocab(n):
            assert canon(w) not in seen,(n,w,seen.get(canon(w)))
            seen[canon(w)]=n
        for r in d['practice']:
            sig=canon(' '.join(r[:2]))
            assert sig not in unique,(n,unique.get(sig))
            unique[sig]=n
        sheet += [f"## Lesson {n:02} · {d['title']}",'',f'**Try It Yourself** — {k[1]}','', '| Easy | Answer | Medium | Answer | Hard | Answer |','|---:|:---:|---:|:---:|---:|:---:|']
        for j in range(1,16):
            sheet.append('| '+' | '.join(f'{i} | {k[i+1]}' for i in (j,j+15,j+30))+' |')
        sheet.append('')
    (ROOT/'ANSWER-SHEET.md').write_text('\n'.join(sheet))
if __name__=='__main__':
    ids=list(map(int,sys.argv[1:]))
    for n in ids:verify(n,Path('/tmp/english-review')/str(n))
