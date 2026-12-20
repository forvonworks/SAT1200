"""Check review records against print order and screen stimuli before release."""
import sys
sys.dont_write_bytecode = True
import re
from itertools import combinations
from build import ROOT, key, read, vocab

def screen(ids):
    triples = {}
    words = {}
    for n in ids:
        d = read(n)
        letters = key(n, d)
        report = ROOT.parent / f'research/english/audit/{n:02}.md'
        rows = re.findall(r'^\|\s*(W|T|\d+)\s*\|\s*([ABCD])(?: [^|]*)?\|([^|]+)\|([^|]+)\|',report.read_text(),re.M)
        assert len(rows)==47 and [r[0] for r in rows[:2]]==['W','T'], n
        assert [int(r[0]) for r in rows[2:]]==list(range(1,46)),n
        for (i,answer,reason,other),letter in zip(rows,letters):
            assert answer==letter and reason.strip() and other.strip(),(n,i)
            rejected=set(re.findall(r'\b[A-D]\b',other))
            assert set('ABCD')-{letter} <= rejected,(n,i)
        for word,_,_ in vocab(n):
            w=word.casefold().strip()
            assert w not in words,(n,w,words.get(w))
            words[w]=n
        # Lesson 01 has a separately verified fixed TeX opening.
        items=d['practice'] if n==1 else [d['worked'],d['try']]+d['practice']
        for i,r in enumerate(items,1 if n==1 else -1):
            text=re.sub('[*~]','',r[0])
            assert 150<=len(text)<=900,(n,i,len(text))
            t=re.findall('[a-z]+',text.lower())
            triples[n,i]=set(zip(t,t[1:],t[2:]))
    for a,b in combinations(triples,2):
        left,right=triples[a],triples[b]
        score=len(left & right)/len(left | right)
        if score>0.18:
            print('Review repeated wording',a,b,round(score,2))
    print(len(ids)*47,'audit rows checked,',len(words),'unique headwords')

if __name__=='__main__':
    screen(list(map(int,sys.argv[1:])) or list(range(1,29)))
