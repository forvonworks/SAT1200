# English series • proposal for review

[Decision sheet](decision.pdf) · [Method](prototypes/01-method.pdf) · [Practice](prototypes/02-practice.pdf) · [Vocabulary](prototypes/03-vocabulary.pdf)

**Start with two books.** Give students three activities from day one. They learn a move, try it under time pressure, and recall the language later. Put vocabulary beside the skill that first needs it and collect the review pages into a detachable section. A learner can finish a lesson even if they only have the first book. These are planning estimates and original layout studies. No manuscript has started.

## Two ways to package the same course

| Decision | A • two volumes | B • three volumes |
|---|---|---|
| Comprehension & Writing | 24 lessons × 6 pp, four 4-page checks, 16 pp for diagnostic, navigation and index, 24 pp of word review = 200 pp | Same lessons and essential glosses, separate word review = 176 pp |
| Tests & Review | 6 full Reading and Writing practices × about 32 pp including review, plus 16 pp for instructions, sheets and logs = 208 pp | Same 208 pp |
| Vocabulary | One review page per lesson, linked by skill code | About 80 pp including 24 two-page units, eight cumulative two-page reviews and 16 pp for index, self-tests and setup |
| Trade-off | 408 pp, fewer items to carry, words stay in context | 464 pp, room for daily writing and extra contexts, one more purchase and a risk of missed cross-references |

The third book earns its space if teachers use it separately or students actually return to it more often. Page estimates assume A4 and require a print trial with long texts and charts. If the test keys feel crowded, allow more pages. Do not shrink the explanations.

## What students would do

**Book 1 • Comprehension & Writing** (working title). Start with a short diagnostic and a four-way error map. Each part ends with a mixed check, including earlier skills. The ten official skill headings split into these proposed 24 teachable lessons.

| Part | Lessons in order | What students mark |
|---|---|---|
| I. Craft and Structure • 6 | 1 Context clues, 2 secondary meanings, 3 overall purpose, 4 sentence function, 5 text organization, 6 paired texts | Target word, contrast, role of a sentence, each writer’s position |
| II. Information and Ideas • 6 | 7 Main ideas, 8 details and paraphrase, 9 inference, 10 textual evidence, 11 support or weaken, 12 charts and tables | Exact claim, limits, evidence and units |
| III. Standard English Conventions • 8 | 13 Complete clauses, 14 joining clauses, 15 supplements, 16 lists and colons, 17 agreement, 18 tense and verb forms, 19 modifiers, 20 pronouns and possessives | Clause boundaries, true subject and referent |
| IV. Expression of Ideas • 4 | 21 Transition relationships, 22 subtle transitions, 23 goal and audience, 24 comparing and synthesizing notes | Logical link and what the prompt asks the writer to accomplish |

**Six-page trial format.** Page 1 gives one short description, a worked example, three actions and one trap. Page 2 gives a hint, then removes it. Pages 3–4 add three short sets for near misses, timed work and a mixed return. Pages 5–6 give readable worked answers and space to retry. Keep five short sets in the Math tradition, with the first two as single attempts. Move optional depth to the video or review page. Let a student attempt something within two minutes. This is a design target to test.

**Book 2 • Tests & Review.** Use one baseline, three progress checks and two final rehearsals. Each has two 27-question, 32-minute modules. Total 324 original items. Across 50 blueprint slots aim for 14 Craft, 13 Information, 13 Conventions and 10 Expression, plus four rotating extra practice items. Mix all domains in each module. Put answer sheets and explanations together at the back. Report raw accuracy by skill and time, flag lucky guesses, link each miss to a lesson and a fresh retry. The prototype puts review directly behind the drill for inspection. Printed forms follow fixed routes. Use Bluebook for real adaptive practice. Do not convert a raw total to a predicted SAT score.

**Vocabulary track.** Start with 8 targets per lesson (192 slots including planned repeats). Select by recurrence across distinct passages, useful second meanings and common confusions, after deduplicating. Count question language separately from passage language. The sample uses three words to test readability. Keep glosses short and sense-specific, with Uzbek teacher review. Have students hide the headword, recall it tomorrow, then apply it a week later in another subject. For example, a repeated result *corroborates* a claim, a condition *qualifies* it, and suspect data *undermine* it. Record meaning errors separately from failures to notice a contrast.

## What the sources changed

The [College Board overview](https://satsuite.collegeboard.org/sat/whats-on-the-test/reading-writing), [test structure](https://satsuite.collegeboard.org/sat/whats-on-the-test/structure) and [assessment framework, tables 7 and 10](https://satsuite.collegeboard.org/media/pdf/assessment-framework-for-digital-sat-suite.pdf) describe short passages of 25–150 words, adaptive routing, 25 operational plus 2 pretest questions per module, and approximate operational weights. Bank supply differs from test weighting.

| SAT group | Bank items | Hard | Approx. test weight |
|---|---:|---:|---:|
| Craft and Structure | 521 | 138 | 28% |
| Information and Ideas | 609 | 257 | 26% |
| Standard English Conventions | 462 | 166 | 26% |
| Expression of Ideas | 438 | 92 | 20% |

[Full skill counts](banks.csv). Run `python3 research/english/count_banks.py` at the repository root with Poppler and hydrated PDFs. Counts use question-start pages and reject duplicate IDs within each export. SAT has 2,030 items (701 easy, 676 medium, 653 hard) on 2,177 pages. PSAT 10/NMSQT has 2,029 and PSAT 8/9 has 1,717. Comparing lowercased letters from first-page question bodies and options before the answer key yields 2,006 and 1,715 matches with SAT respectively. This screening ignores digits, punctuation, images and continuation pages. It flags possible reuse without proving identical items. Never pool the counts as independent questions or use familiar prompts to measure growth.

**Teaching implications.** Words in Context has 292 entries, including 65 hard. Command of Evidence has 304, including 131 hard. Cross-Text Connections has just 65 overall, 27 hard. Start with vocabulary for accessibility, protect time for evidence and paired reasoning, and avoid treating memorization as the entire Craft domain. These counts measure the export, not student error rates.

### First close reading of hard items

PDF page numbers in the SAT export, one illustrative case per skill. These are observations for designing original items, not estimates of trap frequency.

| Pages | What to teach | A tempting mistake |
|---|---|---|
| 906 | Predict the opposite editorial stance before seeing words | Choose by tone alone |
| 907 | Identify the opening question’s role in setting up a contrast | Answer the question inside the passage |
| 926 | Apply the first text’s model to the second text’s observations | Merely summarize both texts |
| 1461 | Tie the setting to the audience effect | Add a benefit the author never claimed |
| 1452 | Compare what two counting methods could miss | Turn a possible inference into certainty |
| 1459 | Name the groups and predicted difference before inspecting bars | Compare the wrong categories |
| 5 | Keep a necessary title and name together | Insert a comma at a spoken pause |
| 6 | Match the opening modifier to its subject | Pick a grammatical phrase with the wrong actor |
| 463 | Recognize recurrence across successive events | Use a generic example marker |
| 471 | Filter notes by audience and goal | Select accurate but already familiar background |

### Reference shelf and learning research

This is a targeted review of contents, examples and page designs, not a cover-to-cover review. Page references below are PDF positions in Materials/English.

- **Erica Reading, part 1, pp. 8–9, 20–30.** Keep the question-type map and explicit elimination. Pages 20–28 yield roughly 480–610 extracted tokens separated by whitespace per page, including OCR noise. Test a single visible decision followed immediately by an attempt. Density is observable. Boredom needs a student trial.
- **Erica Grammar, pp. 6, 9–10, and Panda Writing, p. 5.** Preserve quick lookup and narrow grammar skills. Use one visible correction at a time. Check older categories against the digital framework.
- **SAToplam, pp. 3–9.** Thematic blocks make targeted drilling easy. Remove the topic label in mixed checks so students have to identify the task. **3W1R** Reading and Writing annual collections predate the digital format. Use as historical references only.
- **Vocabook editions 1 and 2, part 1 opening sets and edition 2 part 2 opening practice.** Keep the shift from learning to testing. Add delayed recall and contrast near-neighbors rather than assigning a long list. **Atlas, pp. 4–9** is an essay-writing reference. Borrow attention to purpose for synthesis, skip essay composition.
- The [IES study guide](https://ies.ed.gov/ncee/wwc/PracticeGuide/1) supports spacing, alternating worked examples with problems and retrieval. The [IES English learner guide](https://ies.ed.gov/ncee/wwc/PracticeGuide/19) recommends varied academic vocabulary work across several days. The second guide concerns younger learners. Our chosen intervals and Uzbek supports are hypotheses for SAT students.
- Reuse the Math team's [self-study research](../06-concept-explanation-pedagogy.md), [language context](../05-uzbek-student-considerations.md) and [design baseline](../14-design-spec.md). Test understanding of English prompts independently from the underlying skill. Avoid assuming all Uzbek learners make the same errors.

## Approval and pilot

Cobalt #264ABE marks the method, terracotta #A23B20 marks timed practice, teal #006963 marks word review. Use text labels for grayscale copies. With two covers, keep teal as an internal tab. With three, promote it to the third cover.

Before production, test the same word sets in bound and loose formats with two small groups of Uzbek learners, swapping formats for the next matched set. Record time to first attempt, unaided accuracy, voluntary return, lesson completion and one-week transfer to unfamiliar sentences. Ask students to point to the exact line where they got stuck. Keep two volumes unless the separate format earns better return and recall without hurting completion. A small pilot guides revision, not a general efficacy claim.

If approved, expand the hard-item review to a stratified sample per skill before finalizing scope. Independently check each original answer and name the error in every distractor. No series title, palette, print count or manuscript is approved yet.
