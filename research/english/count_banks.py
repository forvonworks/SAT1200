"""Run from repository root with Python 3 and Poppler. Prints aggregate CSV only."""
from pathlib import Path
from collections import Counter
import csv
import re
import subprocess
import sys

skills = ['Words in Context', 'Text Structure and Purpose', 'Cross-Text Connections',
          'Central Ideas and Details', 'Inferences', 'Command of Evidence',
          'Boundaries', 'Form, Structure, and Sense', 'Transitions', 'Rhetorical Synthesis']
writer = csv.writer(sys.stdout, lineterminator='\n')
writer.writerow(['Assessment','Skill','Easy','Medium','Hard','Total'])
bodies = {}
for suffix, name in [('2','SAT'),('2 (1)','PSAT 10/NMSQT'),('3','PSAT 8/9')]:
    pdf = Path('Materials/English') / f'questionbank-export-2026-12-{suffix}.pdf'
    text = subprocess.check_output(['pdftotext','-layout',str(pdf),'-']).decode()
    counts = Counter()
    seen = set()
    bodies[name] = set()
    for page, raw in enumerate(text.split('\f'),1):
        if 'Question ID:' not in raw[:120]:
            continue
        key = re.search(r'Question ID:\s*(\w+)',raw)[1]
        if key in seen:
            raise ValueError((name,page,key))
        seen.add(key)
        # Compare only the first-page question text and options, without the key.
        body = ' '.join(raw.split()).split('Question ', 2)[2].split('Correct Answer')[0]
        bodies[name].add(re.sub('[^a-z]', '', body.lower()))
        header = ' '.join(raw.split()).split('Reading and Writing',1)[1].split('Question')[0]
        level = re.search(r'\b(Easy|Medium|Hard)\b',header)[1]
        # Wrapped headings put the last word of some skills below the difficulty.
        matches = [s for s in skills if ' ' in s and s.lower().rsplit(' ',1)[0] in header.lower()]
        matches += [s for s in skills if ' ' not in s and s in header]
        if len(matches) != 1:
            raise ValueError((name,page,header))
        counts[matches[0],level] += 1
    for skill in skills:
        row = [counts[skill,k] for k in ('Easy','Medium','Hard')]
        writer.writerow([name,skill,*row,sum(row)])

for name in ('PSAT 10/NMSQT', 'PSAT 8/9'):
    print(name, len(bodies[name] & bodies['SAT']), 'shared first-page fingerprints', file=sys.stderr)
