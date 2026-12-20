"""Build one self-contained PDF with XeLaTeX. Run python build.py 01."""
import sys, os, json, tempfile, re, random, math, subprocess, shutil
from pathlib import Path
from string import ascii_uppercase as ABC
ROOT=Path(__file__).resolve().parent
def read(n):
    return json.loads((ROOT/f'lesson-{n:02}.json').read_text())
def vocab(n):
    rows=[s.split('\t') for s in (ROOT/f'vocab/{n:02}.tsv').read_text().splitlines() if s.strip()]
    assert len(rows)==15 and all(len(r)==3 for r in rows), (n,rows)
    return rows
def key(n,d):
    if n==1:return 'CB'+d['order']
    gen=random.Random(1200+n)
    result=gen.choices('ABCD',k=2)
    for k in range(3):
        a=list('ABCD'*3+'ABCD'[k:]+ 'ABCD'[:k])
        a.pop((k+n)%4)
        while True:
            gen.shuffle(a)
            if not re.search(r'(.)\1\1',''.join(result[-2:]+a)):break
        result+=a
    return ''.join(result)
def arrange(n,i,r,letter):
    opts=r[3:6]
    if n!=1:random.Random(1000*n+i).shuffle(opts)
    opts.insert(ABC.index(letter),r[2])
    assert len(set(x.strip().casefold() for x in opts))==4,(n,i,r)
    return opts
def clean(x):
    return re.sub(r'([&%$#{}])',r'\\\1',str(x)).replace('−',r'\ensuremath{-}').replace('×',r'\ensuremath{\times}').replace('°',r'\textdegree{}').replace('≥',r'\ensuremath{\geq}').replace('≤',r'\ensuremath{\leq}').replace('→',r'\ensuremath{\rightarrow}').replace('≈',r'\ensuremath{\approx}').replace('²',r'\textsuperscript{2}').replace('³',r'\textsuperscript{3}')
def tex(s):
    x=clean(s.strip())
    x=re.sub(r'_+',lambda m:r'\rule{10mm}{0.45pt}',x)
    def marked(m):
        cmd=r'\markit' if m[1]=='**' else r'\underline'
        return ' '.join(cmd+'{'+w+'}' for w in m[2].split())
    return re.sub(r'(\*\*|~)(.+?)\1',marked,x).replace('\n',r'\par\vskip1mm\noindent ')
def graphic(g):
    rows=g['rows']
    cols=len(g['headers'])
    if g.get('chart')=='bar':
        v=[float(r[1]) for r in rows]
        mx=max(v)
        s=r'\par\vskip2mm{\centering\textbf{'+tex(g['caption'])+r'}\par\vskip1mm\begin{tikzpicture}[x=1mm,y=1mm]'
        for j,(name,val) in enumerate(rows):
            y=-7*j
            s+=r'\node[anchor=east] at (0,%s) {%s};\fill[accent] (0,%s) rectangle (%.2f,%s);\node[anchor=west] at (%.2f,%s){%s};'%(y,tex(name),y-2,48*v[j]/mx,y+2,48*v[j]/mx,y,tex(str(val)))
        s+=r'\draw[ink] (0,3)--(0,%s);\end{tikzpicture}\par '%(-7*len(rows)+4)
        return s+tex(g['headers'][1])+r'\par}\vskip1mm '
    assert all(len(x)==cols for x in rows)
    s=r'\par\vskip2mm{\centering\textbf{'+tex(g['caption'])+r'}\par\vskip1mm\setlength{\tabcolsep}{1.2mm}\renewcommand{\arraystretch}{1.25}\begin{tabularx}{\linewidth}{*{'+str(cols)+r'}{>{\centering\arraybackslash}X}}'
    s+=r'\rowcolor{accent}'+'&'.join(r'\color{white}\bfseries '+tex(str(h)) for h in g['headers'])+r'\\'
    for j,row in enumerate(rows):
        s+=(r'\rowcolor{badge!45}' if j%2==0 else '')+'&'.join(tex(str(v)) for v in row)+r'\\'
    return s+r'\end{tabularx}\par}\vskip2mm '
def question(n,i,r,letter):
    assert len(r) in (6,7),(i,len(r))
    s=(r'\pnum{'+str(i)+'}' if i>0 else '')+tex(r[0])
    if len(r)==7:s+=graphic(r[6])
    if r[1].strip():s+=r'\par\vskip2mm '+tex(r[1])
    opts=arrange(n,i,r,letter)
    return s+r'\par\vskip2mm '+r'\vskip1.6mm '.join(r'\answerline{'+c+'}{'+tex(t)+'}' for c,t in zip(ABC,opts))
def vocabulary(n):
    s=r'''\fontsize{10.5}{12}\selectfont\setlength{\tabcolsep}{2.2mm}\renewcommand{\arraystretch}{1.65}
\begin{tabular}{>{\bfseries}p{32mm}p{71mm}>{\itshape}p{41mm}}
\rowcolor{accent}\textcolor{white}{\sffamily Word}&\textcolor{white}{\sffamily\bfseries Simple English definition}&\textcolor{white}{\sffamily\bfseries\upshape Uzbek translation}\\
'''
    for i,r in enumerate(vocab(n)):
        s+=(r'\rowcolor{badge!45} ' if i%2==0 else '')+' & '.join(map(tex,r))+r'\\'+'\n'
    return s+r'\end{tabular}'
def run(folder,src):
    f=folder/'module.tex'
    f.write_text(src+'\n'+r'\end{document}')
    env=os.environ.copy()
    if Path('/workspace/.sat1200/share').exists():
        env.update(XDG_DATA_HOME='/workspace/.sat1200/share',XDG_CACHE_HOME='/workspace/.sat1200/cache')
    x=subprocess.run(['xelatex','-no-shell-escape','-interaction=nonstopmode','-halt-on-error','module.tex'],cwd=folder,env=env,stdout=subprocess.PIPE,stderr=subprocess.STDOUT)
    log=x.stdout.decode(errors='replace')
    if x.returncode:raise ValueError(log[-1800:])
    return log
def build(n,folder):
    d=read(n)
    k=key(n,d)
    assert len(d['practice'])==45 and len(k)==47
    top=(ROOT/'style.tex').read_text()+r'\begin{document}'+'\n'
    def page(num,slug=None):
        s=(r'\clearpage' if num>1 else '')+r'\mbox{}\topicheader{'+str(n)+'}{'+tex(d['title'])+r'}\pagefooter{'+str(num)+'}\n'
        if slug:s+=r'\pagekicker{English ~·~ Book 1 ~·~ '+clean(slug)+'}\n'
        return s
    cards={}
    style=r'\color{ink}\emergencystretch=2em\fontsize{11}{14}\selectfont '
    practice=r'\color{ink}\emergencystretch=2em\fontsize{10}{12.5}\selectfont '
    if n!=1:
        assert len(d['steps'])==len(d['notes'])
        def lines(a,mark):
            return r'\par\vskip2.7mm '.join(mark+'{'+str(i)+'} '+tex(t) for i,t in enumerate(a,1))
        cards['meaning']=('RECOGNIZE THE QUESTION',style+tex(d['definition']))
        cards['method']=('HOW TO SOLVE IT',style+lines(d['steps'],r'\step'))
        cards['worked']=('WORKED EXAMPLE',style+question(n,-1,d['worked'],k[0])+r'\vskip4mm '+lines(d['notes'],r'\point')+r'\par\vskip3mm\textbf{\color{accent}Answer '+k[0]+'}')
        cards['try']=('YOUR TURN',style+r'\textbf{Try it yourself using the steps.}\par\vskip4mm '+question(n,0,d['try'],k[1])+r'\vskip4mm\textit{My choice}\enspace\underline{\hspace{10mm}}\qquad\textit{Words that prove it}\enspace\underline{\hspace{76mm}}')
    cards['vocab']=("NEW WORDS ~·~ YANGI SO'ZLAR",vocabulary(n))
    tiers={1:'Easy 1–15',16:'Medium 16–30',31:'Hard 31–45'}
    q={i:practice+((r'{\sffamily\bfseries\fontsize{12}{14}\selectfont '+tiers[i]+r'}\par\vskip2mm ') if i in tiers else '')+question(n,i,r,k[i+1]) for i,r in enumerate(d['practice'],1)}
    def measure(blocks):
        log=run(folder,top+'\n'.join(r'\measure{%s}{%s}{%s}'%(name,w,block) for name,w,block in blocks)+r'\mbox{}')
        return {name:float(h)*25.4/72.27 for name,h in re.findall(r'MEASURE (\w+) ([\d.]+)pt',log)}
    sizes=measure([(name,158,b) for name,(_,b) in cards.items()]+[(i,83,b) for i,b in q.items()])
    wide=[i for i in q if sizes[str(i)]>249]
    if wide:sizes.update(measure([(i,178,q[i]) for i in wide]))
    src=top
    if n==1:
        src+=(ROOT/'lesson-01-intro.tex').read_text()+r'\txt{158}{'+vocabulary(n)+'}\n'
        pageid=2
    else:
        domain=('Standard English Conventions' if 4<=n<=15 else 'Expression of Ideas' if n in (3,16) else 'Craft and Structure' if n in (17,18,20,21,22,28) else 'Information and Ideas')
        pageid=0
        for group in [('meaning','method','worked'),('try','vocab')]:
            groups=[]
            for name in group:
                h=sizes[name]+21
                if h>247:raise ValueError((n,name,h))
                if not groups or sum(sizes[a]+29 for a in groups[-1])+h>247:groups.append([])
                groups[-1].append(name)
            for names in groups:
                pageid+=1
                src+=page(pageid,domain)
                y=35
                gap=min(9,(247-sum(sizes[a]+21 for a in names)-8*(len(names)-1))/len(names))
                for name in names:
                    title,b=cards[name]
                    h=sizes[name]+21+gap
                    src+=r'\cardbg{16}{%.2f}{178}{%.2f}\pillw{26}{%.2f}{%s}\place{158}{26}{%.2f}{%s}'%(y,h,y+3,title,y+15+gap*.3,b)+'\n'
                    y+=h+8
    col=2
    for i,b in q.items():
        h=sizes[str(i)]
        assert h<=249,(i,h)
        if col<2 and y+h>281:col+=1;y=32
        if i in wide or col>=2:
            pageid+=1
            y=32
            col=0
            src+=page(pageid)
            if i not in wide:src+=r'\colrule{32}{249}'+'\n'
        w,x=(178,16) if i in wide else (83,16+95*col)
        src+=r'\place{%s}{%s}{%.3f}{%s}'%(w,x,y,b)+'\n'
        y+=h+5.5
        if i in wide:col=2
    log=run(folder,src)
    errors=re.findall(r'(?:Overfull|Missing character|LaTeX Font Warning).*',log)
    if errors:raise ValueError((n,errors[:8]))
    target=ROOT/f'lesson-{n:02}.pdf'
    shutil.copyfile(folder/'module.pdf',target)
    print(target.name,pageid,'pages',wide,'dedicated')
if __name__=='__main__':
    for num in sys.argv[1:]:
        with tempfile.TemporaryDirectory() as tmp:build(int(num),Path(tmp))
