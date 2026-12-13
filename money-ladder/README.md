# 💰 Money Ladder

**Financial literacy for classrooms, from kindergarten through a bachelor's degree: how money
works, how the debt system works, credit and leverage, investing, taxes, and starting a real
business. Students play short games and read quick lessons, and every answer updates a skill
rating on one continuous scale.**

Most personal-finance classes stop at budgets and credit cards. Money Ladder goes on to what people
usually learn the hard way: what happens when you stop paying a debt, how banks create money when
they lend, what leverage does to gains *and* losses, how to form an LLC, and why you never pay a
website for an EIN (it's free at IRS.gov).

*Education, not legal, tax, or financial advice. The app says so on every screen. Rules change and
vary by state, and questions that depend on current rules point students to official sources.*

**Strategy and pilot plan:** see [PLAN.md](PLAN.md).

## Run it

```bash
cd money-ladder
python3 server.py          # open http://localhost:8080
python3 test_ladder.py     # tests: content, money math, grading, ratings, calibration, full classroom flow
python3 calibrate.py       # after a pilot: measure real question difficulty + list flagged questions
```

Only Python 3.9+ is required: no packages, no build step, no internet. With Docker:

```bash
docker build -t money-ladder money-ladder
docker run -p 8080:8080 -v ladder-data:/data money-ladder
```

## Six levels (122 challenges, 13 lessons)

| Level | Name | Grades | Examples |
|---|---|---|---|
| 1 | Saver | K-2 | What money is (why trading needed it), needs vs wants, saving up, borrowing is a promise (debt), lemonade-stand steps, "win a prize" scams. |
| 2 | Earner | 3-5 | Why a paper dollar has value, inflation, interest and why lenders charge it, budgets, owning a "share", money in vs out. |
| 3 | Planner | 6-8 | Gross vs net pay, emergency funds, 50/30/20, how banks earn the spread, credit scores, debit vs credit, paying a card in full = $0 interest, **what happens step by step when you stop paying a debt**. |
| 4 | Builder | 9-12 | W-2 vs 1099, FDIC, the Fed and interest rates, credit-score factors, payday-loan APR (~390%), mortgage amortization, debt-to-income, Rule of 72, **steps to form an LLC**, **what an EIN is**, **paying a site $199 for an EIN (it's free at IRS.gov)**. |
| 5 | Founder | College yr 1-2 | **Leverage: how a loan multiplies gains *and* losses**, how bank lending creates money, real vs nominal returns, avalanche vs snowball, student loans in bankruptcy, self-employment tax (15.3%), quarterly estimates, building business credit, personal guarantees, piercing the corporate veil, 401(k) match, compound growth. |
| 6 | Owner | College yr 3-4 | How the government borrows (Treasuries), bond prices vs rates, Chapter 7 vs 13 bankruptcy, inflation and fixed-rate debt, bank leverage and 2008, DSCR, S-corp election, runway, equity and valuation, cap tables, operating agreements, commingling, indemnification. |

Six skills: 💵 Earning & Income · 🏦 How Money Works · 💳 Credit, Debt & Leverage ·
📈 Investing & Growth · 🏢 Starting a Business · 🛡️ Taxes, Law & Protection.

## Quick lessons

Lessons teach before the questions test. Each is 4-5 picture-book slides with read-aloud: "What is
money?", "Borrowing is a promise", "Why prices go up", "How banks work", "Credit cards: tool or
trap?", "The Fed and interest rates", "How the credit system works", "Leverage: a magnifying glass",
"Start an LLC, step by step", "Where money really comes from", "Getting out of debt", and "When debt
goes wrong". A challenge shows a link to its lesson, and a student who misses one gets a "Learn it"
button.

## Kinds of challenges

| Type | What the student does |
|---|---|
| Multiple choice | Tap an answer (auto-submits, which suits little kids). |
| Sort | Put each card in the right bin ("Need" / "Want", "W-2" / "1099", "Chapter 7" / "Chapter 13"). |
| Order | Tap steps into the right order: the LLC steps, what happens after missed payments (partial credit for near-misses). |
| Number | Type the answer to real money math: interest, APR, leverage losses, debt-to-income. Every worked answer is recomputed by the tests. |
| Plan builder | Build a one-page business plan from parts; scored against a rubric, with a stronger option shown for each part. |

## Built to be fun for kids

- **Penny the pig 🐷** cheers, encourages after misses, and calls out streaks.
- **Rounds of 5** with progress dots and a finish-line celebration, so sessions are short.
- **Stars** (⭐ to ⭐⭐⭐ per challenge), **🔥 streaks**, and a **sticker book** that reveals the next
  three stickers to chase.
- **Confetti and sounds** made in the browser (no downloads). A 🔊/🔇 button mutes them, and confetti
  turns off for anyone who has "reduce motion" set.
- **Gentler for K-5:** bigger text, read-aloud, and no percentages or rating numbers, just stars and
  "Not quite — let's learn why!"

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

Three features make Money Ladder fit around real lessons:

- **Practice focus.** Just taught the credit unit? Set the focus to Credit, Debt & Leverage, and
  practice sticks to that skill until you clear it.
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
- **No trackers, ads, or CDNs.** Everything is served from your own server, under
  a strict Content-Security-Policy. The app works on filtered school networks, locked-down
  Chromebooks, iPads, and phones.
- **Accessible.** Keyboard navigable, large touch targets, read-aloud via the browser's built-in
  speech, dark mode, and reduced reading load at the youngest level.
- **Cheap to host.** One process and one SQLite file. A $5/month box or a school server handles a
  whole building.

## Files

| File | Contents |
|---|---|
| `course_money.py` | Every challenge and lesson. Add or fix content here. |
| `challenges.py` | Helpers for writing challenges. |
| `content.py` | Indexes the course: levels, skills, check-in selection. |
| `grading.py` | Serves shuffled challenges and grades them on the server. |
| `rating.py` | The Elo rating scale, levels, and adaptive targeting. |
| `server.py` | HTTP API and SQLite storage, standard library only. |
| `calibrate.py` | Measures real question difficulty after students play. |
| `static/` | The single-page web app (plain JavaScript). |
| `test_ladder.py` | Tests. |

## What's next (not built yet)

- **Content review** by a personal-finance teacher and a CPA or small-business attorney (see PLAN.md).
- **Simulations:** run a business for a "month", or watch a credit card balance over "years" of
  minimum payments.
- **Standards report:** map challenges to the national personal-finance standards and each state's
  course requirements, plus a printable progress report for parents.
- **Clever / ClassLink / Google Classroom sign-in.** Most districts need one to adopt at scale.
- **Spanish**, and **school and district admin accounts**.
