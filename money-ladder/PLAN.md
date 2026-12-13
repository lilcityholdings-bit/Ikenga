# Money Ladder — the plan

One subject: **financial literacy**, from "what is money?" in kindergarten to leverage, LLCs, and
bankruptcy law in college. One customer first, one measurable question first.

## Year 1 in one sentence

**Money Ladder is the 10-minute practice-and-measurement layer for personal-finance classes. Students
play short games and read quick lessons after each unit, and the teacher sees what the class
actually learned.**

## Why this lane

- **There is class time for it.** About 30 states now require a personal-finance course before
  high-school graduation (more count it inside other courses), and the number keeps rising. A
  required course needs practice, homework, and evidence that it works.
- **Free curricula already exist** (for example Next Gen Personal Finance and EVERFI). We don't
  replace them. We sit next to them as the practice and measurement layer, like a workbook that
  grades itself.
- **Our content goes where school stops.** Typical courses cover budgets, saving, and credit cards.
  We also teach **how the debt system works** (interest, APR, collections, amortization, payday
  loans, bankruptcy), **how money itself works** (banks, the Fed, how lending creates money,
  inflation), and **business**: forming an LLC, getting an EIN for free, business credit, taxes for
  the self-employed, leverage.
- **One scale from K to college,** so a district can start in elementary school and keep using
  the same tool through high school.

## The pilot (months 0-3)

**Who:** 3 classrooms. Ideally 2 high-school personal-finance classes (the required course) and 1
grades 3-5 class, in at least 2 schools.

**How:**
1. Week 0: the teacher opens a "Before" check-in (6 questions, about 5 minutes).
2. Weeks 1-6: 2-3 sessions a week of 10-15 minutes (two rounds of 5). The teacher sets the
   practice focus to match the week's unit (credit and debt, taxes, starting a business...).
3. Week 6: an "After" check-in with the same questions. The dashboard shows each student's change.
4. Run `calibrate.py` and fix every flagged question.

**Pass if all of these are true** (starting targets: agree on them with the pilot teachers
before week 0, not after):

| Measure | Target | Where you see it |
|---|---|---|
| Students active in a typical week | at least 60% of each class, through week 6 | Dashboard: "Active this week" |
| Before → after check-in, class average | up by at least 15 percentage points | Dashboard: check-in table |
| Teachers who want to keep using it | at least 2 of 3 | Ask them |
| Flagged questions left unresolved | 0 | Dashboard and `calibrate.py` |

Three classrooms can't prove learning gains the way a proper study can, and part of any
before-to-after gain is just practice. The pilot shows whether teachers and kids will use it and
whether results point the right way.

**If it fails,** change one thing and pilot again. Low activity is a classroom-fit problem (talk to
the teachers). Low gains are a content problem (look at which skills didn't move).

## Content review (before any pilot)

Money content can be wrong in ways that cost people real money, and some rules change.

- **A personal-finance teacher** reviews all 122 challenges and 13 lessons for accuracy, grade fit,
  and wording.
- **A CPA or small-business attorney** reviews the tax, LLC, EIN, bankruptcy, and legal items.
- Items that depend on current rules (filing requirements, contribution limits, tax rates) are
  re-checked every year. The app already tells students these change and points to IRS.gov and
  their Secretary of State.
- Every worked number is recomputed by the test suite, so a math error can't ship.

## Parked until the evidence exists

| Idea | Unpark when |
|---|---|
| Simulations (run a lemonade stand for a "month", pay off a credit card over "years") | The pilot passes and teachers ask for longer activities |
| State-standards alignment report (Jump$tart national standards, each state's course standards) | A district asks for it during a sale |
| Clever / ClassLink / Google sign-in, district reports | A district asks to pay, or a grant requires it |
| Spanish | A pilot school needs it |
| Family accounts | Parents ask for it, and a privacy lawyer approves the design |

## Team and money (rough estimates — check them before relying on them)

- **People:** you (teacher relationships and running the pilot), a part-time developer (or sessions
  like this one), and **two paid reviewers** (a finance teacher and a CPA or attorney).
- **Costs:** hosting is small (one server). The real costs are the reviewers, a short
  education-privacy legal review, and your time.
- **Funding paths:** financial-literacy grants from foundations, banks, and credit unions (many
  fund school financial education), state grants tied to the new graduation requirements, and
  education-innovation competitions. Apply with pilot results in hand. If a bank or credit union
  sponsors it, keep the content free of their products.
- **District sales are slow** (often 6-18 months plus a data-privacy agreement per district).
  Realistic first revenue is year 2.

## Before any real child uses it

- [ ] Content review above is done.
- [ ] Short consult with an education-privacy lawyer (COPPA, FERPA, your pilot states' student-data laws).
- [ ] A one-page parent letter: what's collected (a nickname and answers), what's not (names,
      emails, birthdays), how to delete it.
- [ ] Each pilot school's approval process (often a standard student data privacy agreement).
- [ ] US hosting with backups and a named owner.
- [ ] An accessibility pass (keyboard, screen reader, contrast) with a written summary.

## Needs you

1. **The name.** "Money Ladder" is a working name. It's in the header, page title, and README, so
   it's quick to change.
2. **Recruit the 3 pilot teachers and the 2 reviewers.**
3. **Book the privacy-lawyer consult.**
4. **Approve moving the app to its own repository** (it lives inside the unrelated Ikenga repo).
5. **Set a budget** for the time before year-2 revenue.

## Next 30 days

| Week | Do |
|---|---|
| 1 | Talk to 5-10 personal-finance teachers. Test the one-sentence pitch. Pick the name. |
| 2 | Reviewers start. Lawyer consult. Move the repo. Host a pilot server. |
| 3 | Fix reviewer findings. Draft the parent letter. Confirm the 3 classrooms. |
| 4 | Train the teachers (30 minutes each). Pilot week 0: the "Before" check-in. |
