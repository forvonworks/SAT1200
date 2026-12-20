# SAT1200 English · Book 1

Open [progress and lesson links](PROGRESS.md) or the [consolidated answer sheet](ANSWER-SHEET.md). Each PDF stands alone with page numbers starting at one. No volume assignments.

## Editing and building

From this directory run `python3 build.py 02` to replace only Lesson 02. Substitute any completed number. Requires Python 3.10+, XeLaTeX (TeX Live with TikZ, textpos, fontspec, unicode-math, colortbl and tabularx) and Libertinus Serif, Sans and Math registered in fontconfig. The SAT1200 cloud font directory is detected automatically.

Each lesson has its own editable JSON, vocabulary file in vocab/ and PDF. The first lesson also keeps its approved opening separately in lesson-01-intro.tex. Shared style.tex and build.py supply layout only. Each question has a passage, stem, correct answer and three distractors, optionally followed by table or chart data. In source, **double stars** mark a highlight, ~tildes~ mark underlining and three underscores indicate a blank. Use plain text. Options are shuffled deterministically when building. Lesson 01 keeps its proof order. Do not distribute source files to students. The first two letters of the build key are worked and try respectively.

Each practice block, including any tier heading, is measured using its actual typeset height at 83 mm width. Greedy packing uses a 249 mm vertical budget with 5.5 mm between questions. If too tall, the block gets a dedicated 178 mm page. If it still doesn't fit or overflows horizontally the build fails. Always inspect a proof after editing.

Run `python3 verify.py 02` with Poppler, PyMuPDF and Pillow installed. It renders all pages under /tmp/english-review and checks the printed order, choices, section labels, content and vocabulary against source. For 01 it also checks the opening against the existing v2 proof in this repository. To regenerate the teacher sheet after changes run `python3 -B -c "from verify import export; export(range(1,29))"` once all 28 lessons are present. Keep the sheet separate from student PDFs. Difficulty labels reflect editorial assessment, without student calibration.

Run `python3 audit.py 06 07` for selected lessons or `python3 audit.py` for the full set after checkout. It compares the editorial records with the answer order, checks stimulus lengths and vocabulary uniqueness, and flags overlapping word sequences for review. It cannot determine semantic correctness. The [item audit](../research/english/book1-item-quality.md) explains the review process.
