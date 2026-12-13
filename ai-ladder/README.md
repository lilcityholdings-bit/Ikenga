# 🪜 AI Ladder

**Classroom software that teaches the skills school skips — using AI, and real money & business
skills — from kindergarten through a bachelor's degree, and ranks each student's learning on one
continuous scale.**

Two courses share one engine: **🤖 AI Literacy** and **💰 Money & Business** (credit and leverage,
starting an LLC, getting an EIN, taxes, investing, business finance). A teacher picks the course
when creating a class.

Students play short, age-appropriate games and challenges. Every answer updates a skill rating, so
teachers see at a glance where each student is working ("3rd grader, but reasoning at a middle-school
level") and which skill the class needs next.

## Run it

```bash
cd ai-ladder
python3 server.py          # open http://localhost:8080
python3 test_ladder.py     # 28 tests: content, grading, ratings, calibration, full HTTP classroom flow
python3 calibrate.py       # after a pilot: measure real question difficulty + list flagged questions
```

Only Python 3.9+ is required: no packages, no build step, no internet. With Docker:

```bash
docker build -t ai-ladder ai-ladder
docker run -p 8080:8080 -v ladder-data:/data ai-ladder
```

## AI Literacy course

### Six levels

| Level | Name | Grades | What it feels like |
|---|---|---|---|
| 1 | Spark | K-2 | Big text, emoji, read-aloud 🔊, tap-to-answer. "Teach the robot which animals fly." |
| 2 | Explorer | 3-5 | Pixels, training data, safe sharing, first prompts. |
| 3 | Builder | 6-8 | Build a spam filter, spot AI hallucinations, bias in hiring AI, deepfakes. |
| 4 | Engineer | 9-12 | CNNs, embeddings, imbalanced data, PII, few-shot prompting. |
| 5 | Scholar | College yr 1-2 | Convolution math, A*, precision/recall, tune gradient descent, RAG, fairness metrics. |
| 6 | Researcher | College yr 3-4 | ViT, CLIP, Bayes, Adam, RLHF, fairness impossibility results, EU AI Act, agent security. |

### Six skills

Five come from the **AI4K12 "Five Big Ideas in AI"**, the framework most US state AI-education
guidance builds on. The sixth covers hands-on use of AI tools:

👁️ Perception · 🧩 Representation & Reasoning · 📈 Learning · 💬 Natural Interaction ·
⚖️ Societal Impact · 🛠️ Using AI Tools (prompting, checking AI's work)

## 💰 Money & Business course (122 challenges, 13 lessons)

Personal-finance classes (required in about 30 states) cover budgeting and saving. This course
goes further, into what business owners actually use: credit as leverage, forming an LLC, EINs,
business credit, taxes for the self-employed, and reading a business's numbers.

| Level | Name | Grades | Examples |
|---|---|---|---|
| 1 | Saver | K-2 | What money is (why trading needed it), needs vs wants, saving up, borrowing is a promise (debt), lemonade-stand steps, "win a prize" scams. |
| 2 | Earner | 3-5 | Why a paper dollar has value, inflation, interest and why lenders charge it, budgets, owning a "share", money in vs out. |
| 3 | Planner | 6-8 | Gross vs net pay, emergency funds, 50/30/20, how banks earn the spread, credit scores, debit vs credit, paying a card in full = $0 interest, **what happens step by step when you stop paying a debt**. |
| 4 | Builder | 9-12 | W-2 vs 1099, FDIC, the Fed and interest rates, credit-score factors, payday-loan APR (~390%), mortgage amortization, debt-to-income, Rule of 72, **steps to form an LLC**, **what an EIN is**, **paying a site $199 for an EIN (it's free at IRS.gov)**. |
| 5 | Founder | College yr 1-2 | **Leverage: how a loan multiplies gains *and* losses**, how bank lending creates money, real vs nominal returns, avalanche vs snowball, student loans in bankruptcy, self-employment tax (15.3%), quarterly estimates, building business credit, personal guarantees, piercing the corporate veil, 401(k) match, compound growth. |
| 6 | Owner | College yr 3-4 | How the government borrows (Treasuries), bond prices vs rates, Chapter 7 vs 13 bankruptcy, inflation and fixed-rate debt, bank leverage and 2008, DSCR, S-corp election, runway, equity and valuation, cap tables, operating agreements, commingling, indemnification. |

Six skills: 💵 Earning · 🏦 How Money Works · 💳 Credit, Debt & Leverage · 📈 Investing ·
🏢 Starting a Business · 🛡️ Taxes, Law & Protection.

**Quick lessons** teach before they test: short picture-book slides with read-aloud ("What is money?",
"Credit cards: tool or trap?", "Where money really comes from", "When debt goes wrong"). A student who
misses a question gets a "Learn it" button for the matching lesson.

Money challenges include **number** questions (type the answer: "You borrow $40,000 and the
investment drops 50%. How much of your own money is gone?"). Every worked answer is recomputed in
the tests. The app shows a note on money screens: *education, not legal, tax, or financial advice;
rules change and vary by state.* Content should get a review from a finance/business educator before
a pilot.

## Eight kinds of challenges

| Type | What the student does |
|---|---|
| Multiple choice | Tap an answer (auto-submits, which suits little kids). |
| Sort | Put each card in the right bin ("Safe to share" / "Keep private"). |
| Order | Tap steps into the right order (partial credit for near-misses). |
| Spot the hallucination | Tap every false sentence in an AI-written answer. |
| Prompt builder | Assemble a prompt from parts; scored against a rubric, with a stronger option shown for each part. |
| **Teach the robot** | Label training examples; a **real nearest-neighbour model** trained on *your* labels is tested on new examples. Mislabel, and the robot learns your mistakes. |
| **Tune gradient descent** | Pick a learning rate and watch the loss curve converge or blow up. |
| Number | Type a numeric answer (money math), graded with a tolerance. |

**Strategy and pilot plan:** see [PLAN.md](PLAN.md).

## Built to be fun for kids

- **A buddy** (🤖 Bolt in AI, 🐷 Penny in Money) cheers, encourages after misses, and calls out streaks.
- **Rounds of 5** with progress dots and a finish-line celebration, so sessions are short.
- **Stars** (⭐ to ⭐⭐⭐ per challenge), **🔥 streaks**, and a **sticker book** that reveals the next
  three stickers to chase.
- **Confetti and sounds** made in the browser (no downloads). A 🔊/🔇 button mutes them, and confetti
  turns off for anyone who has "reduce motion" set.
- **Gentler for K-5:** no percentages or rating numbers, just stars and "Not quite — let's learn why!"

## How ranking works

Levels are **estimates**, and the app says so. Treat them as feedback, not grades, until a class has
played for a few weeks and difficulties have been calibrated.

- Every student has a rating per skill, and every challenge a difficulty, on **one scale**:
  K-2 starts at 500, a bachelor's degree at 2000.
- Challenge difficulties start as the author's guesses. After real students play,
  **`calibrate.py` measures each challenge's true difficulty** from their results (30+ attempts by
  default) and, with `--apply`, the rating system uses the measured values.
- Ratings update **Elo-style** with partial credit: beating a hard challenge moves you up a lot,
  missing an easy one moves you down. New students move fast (placement), then settle.
- The next challenge is **adaptive**. It picks the skill you've practised least, at a difficulty
  slightly below your rating (about 64% expected success), from one level below your class band to
  two above. It won't repeat a challenge you saw in your last 20.
- The **overall level** is the average of all six skills, so breadth matters.
- **The class board ranks by growth, not score**, and never shows classmates' raw ratings. It's off
  by default for K-5, and teachers can toggle it for any class.
- Answers never reach the browser before submission, grading happens on the server, and each
  student can only answer the one challenge they were issued. A student can't farm their rating by
  resubmitting.

## Teacher features

Create a class in 30 seconds and share a 6-letter class code. The dashboard shows:

- every student's estimated level and growth
- a per-skill heatmap
- the class's weakest skill
- **Active this week:** the pilot's main usage measure
- a CSV export for gradebooks
- printable login cards
- one-click permanent deletion of a student's data

Three features make AI Ladder fit around real lessons:

- **Practice focus.** Just taught a lesson on bias? Set the focus to Societal Impact, and practice
  sticks to that skill until you clear it.
- **Before / after check-ins.** Every student gets the same 6 questions (one per skill, at the class's
  level). Answers aren't revealed and ratings don't change, so the "after" check-in is a fair
  comparison. Check-in questions are also held out of normal practice so students can't memorize
  them. The dashboard shows each student's change.
- **Flagged questions.** After answering, a student can flag a question as wrong, confusing, or too
  hard to read, choosing from 3 fixed reasons (no free text, so no personal info). Teachers see the
  flags, and `calibrate.py` lists them as the content-review queue.

Students (and their families) can **download their full learning record** as a file at any time.

## Privacy and school adoption

- **No PII collected.** Students have a nickname and a login code. There's no email, birthday,
  real name, or third-party login. This keeps the design inside the spirit of **COPPA** (under-13)
  and **FERPA** (education records). A district should still run its own review and sign a data
  privacy agreement before deployment.
- **No outside AI calls, trackers, ads, or CDNs.** Everything is served from your own server, under
  a strict Content-Security-Policy. The app works on filtered school networks, locked-down
  Chromebooks, iPads, and phones.
- **Accessible.** Keyboard navigable, large touch targets, read-aloud via the browser's built-in
  speech, dark mode, and reduced reading load at the youngest level.
- **Cheap to host.** One process and one SQLite file. A $5/month box or a school server handles a
  whole building.

## Files

| File | Contents |
|---|---|
| `content.py` | Course registry: levels, courses, check-in selection. |
| `challenges.py` | Challenge-building helpers shared by all courses. |
| `course_ai.py` | AI Literacy challenges. |
| `course_money.py` | Money & Business challenges. Add a course by adding a `course_*.py` file. |
| `grading.py` | Serves shuffled challenges and grades them, including the kNN and gradient-descent simulators. |
| `rating.py` | The Elo rating scale, levels, and adaptive targeting. |
| `server.py` | HTTP API and SQLite storage, standard library only. |
| `static/` | The single-page web app (plain JavaScript). |
| `test_ladder.py` | Tests. |

## What's next (not built yet)

- **Clever / ClassLink / Google Classroom rostering and SSO.** Most US districts require one of
  these to adopt at scale.
- **Live AI sandbox.** A moderated chatbot for grades 6+ where students practise prompting against
  a real model, gated by teacher approval and a district-signed data agreement.
- **Content growth.** 97 challenges per course is a working core. Target 50+ per level, with educator review,
  plus Spanish translation.
- **Standards mapping report.** Map challenges to each state's CS/AI standards and to the
  CSTA K-12 standards, and give teachers a printable per-student progress report for parents.
- **Multi-teacher schools.** School and district admin accounts, aggregate reporting, and teacher
  key rotation.
