"""Course: Money & Business — real financial literacy, kindergarten to business owner.

Most states now require a high-school personal-finance class, but those cover
budgets and credit cards. This course goes further, into what people usually
learn the hard way: how credit and leverage really work, how to form an LLC,
get an EIN, separate business money, build business credit, and stay legal.

Education, not legal, tax, or financial advice. Laws and limits change and
vary by state; challenges that depend on current rules say so and point to the
official source.
"""
from challenges import begin, mc, number, order, plan_builder, sort

ID = "money"
NAME = "Money & Business"
ICON = "💰"
BLURB = "Earning, saving, credit, investing, and starting a real business — the money skills school skips."
LEVEL_NAMES = ["Saver", "Earner", "Planner", "Builder", "Founder", "Owner"]

SKILLS = [
    {"id": "earn", "name": "Earning & Income", "icon": "💵",
     "blurb": "Jobs, pay, side hustles, and what actually lands in your pocket."},
    {"id": "save", "name": "How Money Works", "icon": "🏦",
     "blurb": "What money is, how banks and the Fed work, inflation, budgets, and saving."},
    {"id": "credit", "name": "Credit, Debt & Leverage", "icon": "💳",
     "blurb": "How the debt system works: interest, credit scores, collections, getting out of debt, and leverage."},
    {"id": "invest", "name": "Investing & Growth", "icon": "📈",
     "blurb": "Compound growth, stocks, funds, retirement accounts, and raising money."},
    {"id": "business", "name": "Starting a Business", "icon": "🏢",
     "blurb": "Profit, LLCs, EINs, business bank accounts, and business credit."},
    {"id": "protect", "name": "Taxes, Law & Protection", "icon": "🛡️",
     "blurb": "Taxes, insurance, contracts, scams, and keeping your business legally protected."},
]

begin(ID)

# ─────────────────────────── Level 0 · Saver · K-2 ───────────────────────────

mc("me0a", 0, "earn", 1, "How do most grown-ups get money?",
   ["By working at a job 💼", "It grows on trees 🌳", "The TV gives it to them 📺"], 0,
   "People earn money by doing work that helps others. That's called a job.")
sort("me0b", 0, "earn", 2, "Is this a way a kid could earn money?",
     ["Earning 💵", "Not earning 🙅"],
     [("Selling lemonade 🍋", 0), ("Watching cartoons 📺", 1), ("Walking a neighbor's dog 🐕", 0),
      ("Sleeping 😴", 1), ("Raking leaves for a neighbor 🍂", 0)],
     "You earn money when you do something useful that someone is willing to pay for.")
mc("ms0a", 0, "save", 1, "You want a $10 toy 🧸 but you only have $4. What can you do?",
   ["Save a little each week until you have $10 🐷", "Take it without paying", "Cry until someone buys it"], 0,
   "Saving means keeping some money instead of spending it, so you can buy bigger things later.")
sort("ms0b", 0, "save", 2, "Is this a NEED or a WANT?",
     ["Need 🏠", "Want 🎮"],
     [("Food 🍎", 0), ("Video game 🎮", 1), ("Warm coat in winter 🧥", 0), ("Candy 🍬", 1),
      ("Water 💧", 0), ("New toy car 🚗", 1)],
     "Needs are things you must have to live and be safe. Wants are nice to have. Smart savers pay for needs first.")
mc("mc0a", 0, "credit", 1, "You borrow a pencil ✏️ from a friend. What should you do?",
   ["Give it back like you promised", "Keep it forever", "Lose it on purpose"], 0,
   "Borrowing means promising to give something back. When grown-ups borrow money, keeping that promise is called good credit.")
mc("mc0b", 0, "credit", 2,
   "Your friend borrows your ball ⚽ and always gives it back on time. Will you lend to them again?",
   ["Yes — they keep their promises 👍", "No way 👎"], 0,
   "People lend to those who pay back on time. For grown-ups, a credit score keeps track of that trust.")
mc("mi0a", 0, "invest", 1, "You plant one seed 🌱 and take care of it. What happens over time?",
   ["It grows into a plant with lots more seeds 🌻", "It disappears", "It turns into a rock 🪨"], 0,
   "Investing is like planting: you put money in now, take care of it, and over time it can grow.")
mc("mi0b", 0, "invest", 2,
   "A bank pays you extra for keeping your money there 🏦. What is that extra called?",
   ["Interest 💰", "A fine", "A gift card"], 0,
   "Interest is extra money paid for using money. Banks pay you interest on savings.")
mc("mb0a", 0, "business", 1, "You want to run a lemonade stand 🍋. What do you need to get first?",
   ["Lemons, sugar, and cups", "A car", "A puppy"], 0,
   "Every business spends money on supplies before it can sell anything.")
order("mb0b", 0, "business", 2, "Put the lemonade stand steps in order!",
      ["Buy lemons and cups 🛒", "Make the lemonade 🍋", "Sell cups to customers 💵", "Count your money 🔢"],
      "Businesses buy supplies, make something, sell it, then check how they did.")
mc("mp0a", 0, "protect", 1,
   "Someone online says: “Tell me your parent's credit card number and win a prize!” 🎁 What do you do?",
   ["Don't tell — get a grown-up right away", "Tell them fast to win", "Guess the number"], 0,
   "Prizes that ask for card numbers or passwords are tricks called scams. Always tell a grown-up.")
mc("mp0b", 0, "protect", 2, "Why do people keep money in a bank instead of under their bed?",
   ["The bank keeps it safe 🏦", "Beds are too soft", "Banks give out candy"], 0,
   "Money at home can be lost or stolen. Banks keep it safe, and the government insures most bank accounts.")

# ────────────────────────── Level 1 · Earner · 3-5 ──────────────────────────

number("me1a", 1, "earn", 2,
       "You walk dogs for $5 per dog. You walk 3 dogs a day for 4 days. How much do you earn?",
       60, "$5 × 3 dogs = $15 a day. $15 × 4 days = $60.", prefix="$")
mc("me1b", 1, "earn", 1, "Why do doctors earn more money than babysitters?",
   ["Their job takes many years of training, and fewer people can do it", "They work less",
    "Babysitting isn't a real job"], 0,
   "Pay often depends on how much skill and training a job needs and how many people can do it.")
mc("ms1a", 1, "save", 1, "What is a budget?",
   ["A plan for how you'll spend and save your money", "A kind of bank", "A bill you must pay"], 0,
   "A budget tells your money where to go before you spend it, so you don't run out.")
number("ms1b", 1, "save", 2,
       "You get $10 allowance each week and save half of it. How many weeks until you can buy a $45 game?",
       9, "Half of $10 is $5 a week. $45 ÷ $5 = 9 weeks.", unit="weeks")
mc("mc1a", 1, "credit", 1, "You borrow $10 and agree to pay back $11. What is the extra $1 called?",
   ["Interest", "A tip", "Change"], 0,
   "Interest is the price of borrowing money. The more interest, the more borrowing costs you.")
mc("mc1b", 1, "credit", 2, "You need to borrow $100. Which deal is better for you?",
   ["Pay back $105", "Pay back $130"], 0,
   "Lower interest means borrowing costs you less. Always compare the total you'll pay back.")
mc("mi1a", 1, "invest", 1,
   "You put $100 in a savings account that pays interest. A year later you have…",
   ["A little more than $100", "Exactly $100", "Less than $100"], 0,
   "Interest makes savings grow. Money in a piggy bank stays the same.")
mc("mi1b", 1, "invest", 2, "What does it mean to own a “share” of a company?",
   ["You own a tiny piece of that company", "You get free toys forever", "You work there"], 0,
   "A share (also called stock) is a small piece of ownership. If the company grows, your piece can be worth more.")
mc("mb1a", 1, "business", 1, "You sell bracelets for $3 each. The beads for each one cost $1. How much do you keep from each bracelet?",
   ["$2", "$3", "$4", "$1"], 0,
   "Price minus cost is profit. $3 − $1 = $2 profit per bracelet.")
sort("mb1b", 1, "business", 2, "For your lemonade stand, is this money coming IN or going OUT?",
     ["Money out (cost) 💸", "Money in (income) 💵"],
     [("Buying lemons", 0), ("A customer buys a cup", 1), ("Paying for a poster", 0), ("Selling cookies too", 1)],
     "Income is money coming in. Costs are money going out. Profit is what's left.")
mc("mb1c", 1, "business", 3, "Your cookies sell out by 10 a.m. every day. What might a smart business owner do?",
   ["Make more cookies, or raise the price a little", "Close the business", "Make fewer cookies"], 0,
   "When lots of people want something (high demand), you can make more of it or charge more. That's supply and demand.")
mc("mp1a", 1, "protect", 1, "An email says: “You won $1,000,000! Just pay $50 to claim it.” This is…",
   ["A scam — real prizes don't make you pay", "A great deal", "A message from your bank"], 0,
   "If you have to pay to get a prize, it's a scam.")
mc("mp1b", 1, "protect", 2, "You buy a $10 toy and pay $10.70. What is the extra 70¢?",
   ["Sales tax — money that goes to the government for things like roads and schools", "A tip for the toy",
    "A mistake"], 0,
   "Most states charge sales tax on things you buy. The rate is different in different places.")

# ────────────────────────── Level 2 · Planner · 6-8 ──────────────────────────

number("me2a", 2, "earn", 1, "You earn $12 an hour and work 15 hours. What is your gross pay?",
       180, "$12 × 15 = $180. Gross pay is what you earn before anything is taken out.", prefix="$")
mc("me2b", 2, "earn", 2, "Your first paycheck is smaller than hours × pay rate. Why?",
   ["Taxes and other deductions are taken out first", "Your boss made a mistake on purpose", "You were fined"], 0,
   "Gross pay is before deductions; net pay is what you take home after taxes like income tax, Social Security, and Medicare.")
mc("me2c", 2, "earn", 3, "Which is the best description of net pay?",
   ["What you actually take home after taxes and deductions", "Your pay before taxes",
    "Pay for working on the internet"], 0,
   "Always budget with net pay — that's the money you really have.")
mc("ms2a", 2, "save", 1, "What is an emergency fund?",
   ["Money saved for surprises, like a broken phone or losing a job", "Money for vacations", "A loan from the bank"], 0,
   "An emergency fund keeps a surprise from turning into debt. Many experts suggest 3-6 months of expenses for adults.")
mc("ms2b", 2, "save", 2, "The 50/30/20 budget puts about 20% of take-home pay toward…",
   ["Savings and paying down debt", "Fun stuff", "Rent"], 0,
   "50/30/20: about 50% needs, 30% wants, 20% savings and debt payoff. It's a starting point, not a law.")
sort("ms2c", 2, "save", 2, "Fixed expense (same each month) or variable expense (changes)?",
     ["Fixed", "Variable"],
     [("Rent", 0), ("Phone plan", 0), ("Groceries", 1), ("Eating out", 1), ("Gas for the car", 1)],
     "Fixed costs are predictable. Variable costs are where most people can find savings.")
mc("mc2a", 2, "credit", 1, "What is a credit score?",
   ["A number showing lenders how reliably you've paid back what you borrowed", "How much money you have",
    "Your grade in math"], 0,
   "Lenders, landlords, and some employers use credit scores to decide how much to trust you with money.")
mc("mc2b", 2, "credit", 2, "Which habit hurts a credit score the MOST?",
   ["Paying bills late", "Checking your own credit score", "Having a savings account"], 0,
   "Payment history is the biggest factor in credit scores. Checking your own score does not hurt it.")
mc("mc2c", 2, "credit", 1, "What's the difference between a debit card and a credit card?",
   ["Debit spends your own money now; credit borrows money you must pay back",
    "They're the same thing", "Credit cards are free money"], 0,
   "A credit card is a loan. If you don't pay the full balance each month, you pay interest.")
number("mi2a", 2, "invest", 2,
       "$100 earns 10% interest per year, added once a year (compounded). How much do you have after 2 years?",
       121, "Year 1: $100 + $10 = $110. Year 2: $110 + $11 = $121. Interest on interest is compounding.",
       tolerance=0.5, prefix="$")
mc("mi2b", 2, "invest", 1, "Why does starting to invest young matter so much?",
   ["Compound growth has more years to snowball", "Young people get special prices",
    "It doesn't matter when you start"], 0,
   "Time is the most powerful part of compounding. Starting 10 years earlier can roughly double the result.")
mc("mi2c", 2, "invest", 3, "Diversification means…",
   ["Spreading money across many investments so one loss doesn't sink you",
    "Putting everything into one hot stock", "Keeping all your money in cash"], 0,
   "Don't put all your eggs in one basket. Owning many investments lowers the risk from any single one.")
number("mb2a", 2, "business", 1, "Your business brought in $500 (revenue) and spent $350 (costs). What is your profit?",
       150, "Profit = revenue − costs. $500 − $350 = $150.", prefix="$")
mc("mb2b", 2, "business", 2, "What is a sole proprietorship?",
   ["A business owned by one person with no separate legal company", "A big corporation",
    "A government agency"], 0,
   "It's the default when you start selling on your own. You and the business are legally the same — so your personal money is at risk if the business is sued.")
mc("mb2c", 2, "business", 3, "Why do businesses keep a separate bank account?",
   ["To track business money clearly and keep it apart from personal money",
    "It's illegal to have only one account", "Banks require everyone to have two accounts"], 0,
   "Separate accounts make taxes easier, show what the business really earns, and (for an LLC) help protect your personal assets.")
mc("mp2a", 2, "protect", 1,
   "A text says: “Your bank account is locked. Click this link and enter your password.” You should…",
   ["Not click — contact the bank using the number on your card or its official website", "Click quickly",
    "Reply with your password"], 0,
   "This is phishing. Banks don't ask for passwords by text. Go to the source yourself.")
mc("mp2b", 2, "protect", 2, "What does insurance do?",
   ["You pay a small amount regularly so a big, unexpected cost gets covered", "It makes you rich",
    "It's a kind of savings account"], 0,
   "Insurance trades a small, certain cost (the premium) for protection against a large, uncertain one.")

# ────────────────────────── Level 3 · Builder · 9-12 ─────────────────────────

sort("me3a", 3, "earn", 2, "W-2 employee or 1099 independent contractor?",
     ["W-2 employee", "1099 contractor"],
     [("Works set shifts at a store; taxes withheld from each paycheck", 0),
      ("Freelance graphic designer paid per project", 1), ("Rideshare driver using their own car", 1),
      ("Shift manager at a restaurant", 0)],
     "Employers withhold taxes for W-2 employees. 1099 contractors get paid in full and must pay their own taxes.")
mc("me3b", 3, "earn", 3, "A 1099 contractor earns $10,000 and nothing was withheld. What's true?",
   ["They must set money aside and pay their own income and self-employment taxes",
    "They owe no tax because nothing was withheld", "Their client pays all the tax"], 0,
   "Freelancers owe income tax plus self-employment tax (Social Security and Medicare). Setting aside 25-30% is a common habit.")
mc("me3c", 3, "earn", 1,
   "A $15/hour job vs. a $35,000/year salary, both full-time (about 2,080 hours a year). Which pays more before overtime?",
   ["The $35,000 salary", "The $15/hour job", "They're equal"], 0,
   "$15 × 2,080 = $31,200. Convert pay to the same unit before comparing offers.")
mc("ms3a", 3, "save", 2, "FDIC insurance protects money in a U.S. bank account…",
   ["Up to $250,000 per depositor, per insured bank, per ownership category, if the bank fails",
    "Against you spending it", "Only for businesses"], 0,
   "If an FDIC-insured bank fails, your deposits are protected up to the limit. Credit unions have similar NCUA insurance.")
mc("ms3b", 3, "save", 1, "What's the main advantage of a high-yield savings account over a regular checking account?",
   ["It pays more interest on money you don't need every day", "Unlimited free checks",
    "It has no rules at all"], 0,
   "Keep spending money in checking and savings in a high-yield account. Check that it's FDIC- or NCUA-insured.")
number("ms3c", 3, "save", 3,
       "Your take-home pay is $2,000 a month. Following 50/30/20, how much goes to savings and debt payoff each month?",
       400, "20% of $2,000 = $400.", prefix="$")
order("mc3a", 3, "credit", 2, "Order these credit-score factors from BIGGEST to smallest impact (FICO model).",
      ["Payment history (paying on time)", "Amounts owed (credit utilization)", "Length of credit history",
       "New credit (recent applications)"],
      "FICO weights roughly: payment history 35%, amounts owed 30%, length of history 15%, new credit 10%, credit mix 10%.")
number("mc3b", 3, "credit", 1,
       "Your credit card limit is $1,000 and your balance is $300. What is your credit utilization?",
       30, "$300 ÷ $1,000 = 30%. Lower is better; many people aim to stay under 30%, and under 10% is even better.",
       unit="%")
mc("mc3c", 3, "credit", 2, "What's a smart way for a teen to start building credit, with a parent's help?",
   ["Become an authorized user on a parent's well-managed card, or get a secured card at 18",
    "Apply for 10 cards at once", "Avoid all credit until age 30"], 0,
   "Starting early with good habits builds a long history. Many applications at once can lower your score.")
mc("mc3d", 3, "credit", 3, "Under federal law (the CARD Act), someone under 21 can get their own credit card only if they…",
   ["Show independent income to repay it, or have a cosigner (where the issuer allows one)",
    "Are in high school", "Get a teacher's signature"], 0,
   "The CARD Act protects young adults from debt they can't repay. Not all card issuers allow cosigners.")
mc("mi3a", 3, "invest", 1, "An index fund is…",
   ["A fund that owns many companies at once, tracking a market index like the S&P 500",
    "A single company's stock", "A savings account"], 0,
   "Index funds offer instant diversification, usually with low fees.")
number("mi3b", 3, "invest", 2, "Rule of 72: at an 8% yearly return, about how many years does it take money to double?",
       9, "72 ÷ 8 = 9 years. The Rule of 72 is a quick estimate for doubling time.", unit="years")
mc("mi3c", 3, "invest", 3, "To put money in a Roth IRA, a teenager needs…",
   ["Earned income from work — they can contribute up to what they earned, up to the yearly limit",
    "To be 18", "A parent with a job"], 0,
   "Minors can have a custodial Roth IRA if they have earned income. Growth can be tax-free in retirement. Check IRS.gov for this year's limit.")
order("mb3a", 3, "business", 3, "Put the steps to start an LLC in order.",
      ["Choose a business name and check it's available in your state",
       "File Articles of Organization with your Secretary of State (and pay the state fee)",
       "Get an EIN from the IRS (free at IRS.gov)",
       "Open a business bank account using your formation papers and EIN"],
      "The LLC must legally exist before the IRS will issue an EIN, and banks need both to open a business account. Most LLCs should also sign an operating agreement, and you may need local licenses.")
mc("mb3b", 3, "business", 2, "What's the main protection an LLC gives its owner?",
   ["Limited liability: business debts and lawsuits generally can't reach your personal assets, if you keep finances separate",
    "No taxes ever", "Guaranteed profit"], 0,
   "LLC means Limited Liability Company. The protection weakens if you mix personal and business money.")
mc("mb3c", 3, "business", 3, "What is an EIN?",
   ["A free, 9-digit federal tax ID number for a business, issued by the IRS", "A business license",
    "A credit card for businesses"], 0,
   "An EIN (Employer Identification Number) is like a Social Security number for your business. Banks, clients, and the IRS ask for it.")
mc("mp3a", 3, "protect", 1, "A website charges $199 to “get you an EIN.” What should you know?",
   ["The IRS issues EINs free at IRS.gov — you never have to pay for one", "That's the official price",
    "EINs cost $199 by law"], 0,
   "Applying online at IRS.gov is free, and approved applicants get the number right away. Many paid sites just fill out the same free form.")
mc("mp3b", 3, "protect", 2, "Before you sign a lease or contract, the most important thing is to…",
   ["Read it fully, ask about anything unclear, and keep a copy", "Sign fast so you don't lose the deal",
    "Read only the first page"], 0,
   "A signature makes you legally responsible for everything in the contract, including the fine print.")
mc("mp3c", 3, "protect", 3, "What's the strongest free protection against someone opening credit in your name?",
   ["Freeze your credit at all three bureaus (Equifax, Experian, TransUnion)",
    "Post your SSN only on private accounts", "Change your name"], 0,
   "Credit freezes are free by law and stop new accounts being opened in your name. You can lift a freeze when you apply for credit.")

# ───────────────────── Level 4 · Founder · College years 1-2 ─────────────────────

mc("me4a", 4, "earn", 2, "Self-employment tax pays for Social Security and Medicare. The combined rate for the self-employed is about…",
   ["15.3%", "2%", "50%", "0% — the client pays it"], 0,
   "Employees and employers each pay 7.65%. Self-employed people pay both halves (15.3%), and can deduct half of it. The Social Security part stops above a yearly wage cap.")
mc("me4b", 4, "earn", 3, "You freelance and expect to owe at least $1,000 in federal tax this year. The IRS generally expects you to…",
   ["Pay estimated taxes quarterly", "Pay whenever you want in the next 5 years", "Pay nothing until audited"], 0,
   "Without withholding, you pay as you go with quarterly estimated taxes, or risk penalties. See IRS Form 1040-ES.")
number("me4c", 4, "earn", 1,
       "You charge $40 an hour. Your business costs are $800 a month. How many billable hours a month do you need to clear $3,200 after costs (before tax)?",
       100, "You need $3,200 + $800 = $4,000 in revenue. $4,000 ÷ $40 = 100 hours.", unit="hours")
mc("ms4a", 4, "save", 1, "“Pay yourself first” means…",
   ["Automatically move savings out of each paycheck before you spend anything", "Buy what you want first",
    "Pay your bills last"], 0,
   "Automating savings removes willpower from the equation. What you don't see, you don't spend.")
number("ms4b", 4, "save", 2, "Your essential expenses are $2,500 a month. How big is a 6-month emergency fund?",
       15000, "$2,500 × 6 = $15,000.", prefix="$")
number("mc4a", 4, "credit", 1,
       "You carry a $5,000 credit card balance at 24% APR. Roughly how much interest is charged in the first month if you pay nothing? (Use APR ÷ 12.)",
       100, "24% ÷ 12 = 2% a month. 2% of $5,000 = $100 — every month, for nothing new.", tolerance=1, prefix="$")
mc("mc4b", 4, "credit", 1, "Leverage means…",
   ["Using borrowed money to control a bigger asset — it multiplies gains AND losses", "Free money from a bank",
    "Paying cash for everything"], 0,
   "Leverage is a tool, not a strategy. It makes good bets better and bad bets much worse.")
number("mc4c", 4, "credit", 3,
       "You buy a $200,000 rental property with $40,000 down and borrow the rest. Its value rises 10%. Ignoring costs, what % return is that on your $40,000?",
       50, "Value rises $20,000. $20,000 ÷ $40,000 = 50% — leverage turned a 10% gain into 50%.", unit="%")
mc("mc4d", 4, "credit", 3,
   "Same property, $40,000 down. Its value instead FALLS 10%. Ignoring costs, what happened to your $40,000?",
   ["You lost $20,000 — half your money", "You lost $4,000", "Nothing — the bank takes the loss"], 0,
   "Leverage cuts both ways: a 10% drop wiped out 50% of your money. You still owe the full loan.")
sort("mc4e", 4, "credit", 2, "Is this debt more likely to build wealth, or to drain it?",
     ["Can build wealth (if managed) 📈", "Usually drains wealth 📉"],
     [("A low-rate loan for equipment that earns your business money", 0),
      ("Carrying a credit card balance for clothes", 1), ("A mortgage on a home you can afford", 0),
      ("A payday loan for concert tickets", 1), ("Buy-now-pay-later for a console you can't afford", 1)],
     "Debt that buys something that earns money or grows in value can build wealth. High-interest debt for things you consume drains it.")
number("mi4a", 4, "invest", 3,
       "You invest $10,000 at 7% a year, compounded yearly, for 10 years. About how much do you have? (Nearest dollar.)",
       19672, "$10,000 × 1.07¹⁰ ≈ $19,672. Your money nearly doubled without you adding a dollar.",
       tolerance=50, prefix="$")
mc("mi4b", 4, "invest", 1, "Your employer matches 50% of your 401(k) contributions, up to 6% of salary. You should usually…",
   ["Contribute at least 6% to get the full match — it's an instant 50% return", "Skip it", "Contribute 1%"], 0,
   "An employer match is part of your pay. Leaving it unclaimed is leaving money on the table.")
mc("mi4c", 4, "invest", 2, "Why do fund expense ratios matter so much?",
   ["Fees come out every year and compound against you", "They're charged only once",
    "Higher fees guarantee higher returns"], 0,
   "A 1% yearly fee can eat a large share of your growth over decades. Low-cost index funds keep more for you.")
mc("mb4a", 4, "business", 2, "By default, the IRS taxes a single-member LLC as…",
   ["A “disregarded entity” — profit goes on the owner's personal return (Schedule C), like a sole proprietorship",
    "A C corporation", "Tax-free"], 0,
   "LLCs are a legal structure. For taxes, a one-owner LLC is treated like a sole proprietorship unless it elects otherwise.")
order("mb4b", 4, "business", 2, "Put these steps for building business credit in order.",
      ["Form the LLC and get an EIN", "Open a business bank account",
       "Open net-30 vendor accounts that report to business credit bureaus, and pay early",
       "Apply for a business credit card"],
      "Business credit is built like personal credit: an established, separate business that pays on time. A free D-U-N-S number from Dun & Bradstreet helps bureaus track you.")
mc("mb4c", 4, "business", 3, "What is a personal guarantee on a business loan?",
   ["A promise that you'll repay personally if the business can't, so the LLC's protection doesn't cover that debt",
    "A guarantee the business will make a profit", "A kind of government insurance"], 0,
   "Most new-business loans require one. Know which debts you've personally guaranteed.")
mc("mb4d", 4, "business", 1, "Dun & Bradstreet's PAYDEX score is…",
   ["A business credit score (1-100) based mostly on how promptly you pay suppliers",
    "A personal credit score", "An IRS form"], 0,
   "A PAYDEX of 80 means you pay on time. Paying early can push it higher.")
mc("mp4a", 4, "protect", 2, "When can a court hold LLC owners personally liable (“pierce the corporate veil”)?",
   ["When owners mix personal and business money or treat the LLC like a personal piggy bank",
    "Whenever the LLC makes a profit", "Never"], 0,
   "Keep separate accounts, sign contracts in the LLC's name, and keep basic records.")
mc("mp4b", 4, "protect", 1, "General liability insurance for a small business mainly covers…",
   ["Claims that your business injured someone or damaged their property", "Your personal car",
    "Your own lost profits from slow sales"], 0,
   "Liability insurance protects the business when someone else is hurt. Other policies cover your own property or income.")
mc("mp4c", 4, "protect", 3, "Small-business filing rules change. Where should you confirm what your business must file?",
   ["Official sources (IRS.gov, your state's Secretary of State, FinCEN.gov) or a licensed professional",
    "A random social media video", "A site that charges for free government forms"], 0,
   "Example: U.S. companies were told to file beneficial ownership reports with FinCEN, then a 2026 rule exempted them. State rules can differ. Always check the source.")

# ───────────────── Level 5 · Owner · College years 3-4 (Bachelor's) ─────────────────

mc("me5a", 5, "earn", 2, "An S-corp election (IRS Form 2553) can lower taxes for a profitable LLC owner because…",
   ["The owner takes a reasonable salary through payroll, and remaining profit can be paid as distributions not subject to self-employment tax",
    "S-corps pay no taxes at all", "It eliminates income tax"], 0,
   "The salary must be reasonable for the work. Payroll, extra tax returns, and bookkeeping add cost.")
mc("me5b", 5, "earn", 3, "When does an S-corp election usually NOT make sense?",
   ["When profits are low, so payroll, extra filings, and accounting costs outweigh the tax savings",
    "It always makes sense", "When you have employees"], 0,
   "Run the numbers with a tax professional. A common rule of thumb is to look at it once profit is well above a reasonable salary.")
mc("ms5a", 5, "save", 1, "How can a profitable business still fail?",
   ["It runs out of cash — for example, customers pay in 60 days but bills are due in 30",
    "It can't — profit always means cash", "Banks close profitable businesses"], 0,
   "Profit is on paper; cash pays bills. Watch cash flow, not just profit.")
number("ms5b", 5, "save", 2,
       "Your startup spends $20,000 a month, has $90,000 in the bank, and no revenue yet. How many months of runway?",
       4.5, "$90,000 ÷ $20,000 = 4.5 months. Most founders start raising money or cutting costs long before runway hits zero.",
       tolerance=0.05, unit="months")
mc("mc5a", 5, "credit", 2,
   "DSCR (debt service coverage ratio) = net operating income ÷ debt payments. Lenders commonly want at least about…",
   ["1.2-1.25 — income covers the payments with a cushion", "0.5", "Exactly 0"], 0,
   "Below 1.0, income doesn't even cover the loan payments. Lenders want a cushion.")
number("mc5b", 5, "credit", 1,
       "A property earns $60,000 a year in net operating income. Annual loan payments are $48,000. What is the DSCR?",
       1.25, "$60,000 ÷ $48,000 = 1.25.", tolerance=0.01)
mc("mc5c", 5, "credit", 3, "Why can too much leverage sink an otherwise good business?",
   ["Debt payments stay fixed when revenue drops, so one slow year can cause a default",
    "Debt always gets forgiven", "Leverage lowers risk"], 0,
   "Leverage removes your margin for error. Stress-test: could you still pay if revenue fell 30%?")
mc("mi5a", 5, "invest", 1, "To fund your startup, you sell equity instead of taking a loan. That means…",
   ["Investors get ownership: no repayment, but you share profits and some control", "You must repay with interest",
    "You keep 100% ownership"], 0,
   "Debt costs interest; equity costs ownership. Founders often use both at different stages.")
number("mi5b", 5, "invest", 3,
       "An investor puts $250,000 into your company for 20% ownership. What is the post-money valuation?",
       1250000, "$250,000 ÷ 20% = $1,250,000 post-money ($1,000,000 pre-money + $250,000 invested).",
       tolerance=1, prefix="$")
mc("mi5c", 5, "invest", 2, "Dollar-cost averaging means…",
   ["Investing a fixed amount on a regular schedule, whatever the price", "Buying only at the lowest price",
    "Selling a little every month"], 0,
   "It removes the impossible job of timing the market and builds a steady habit.")
mc("mb5a", 5, "business", 1, "A cap table shows…",
   ["Who owns what percentage of the company", "Monthly expenses", "Credit limits"], 0,
   "Every investment, option grant, and co-founder deal changes the cap table. Keep it accurate from day one.")
plan_builder("mb5b", 5, "business", 3,
               "Build a one-page plan for a lawn-care LLC. Pick the strongest choice for each section.", [
    ("Customer", [("Homeowners in 3 nearby zip codes who want weekly mowing (about 400 homes)", 2),
                  ("Everyone with a yard", 1), ("(skip this)", 0)]),
    ("Pricing", [("$45 a visit: 1 hour of labor + gas + equipment wear, with a 30% margin", 2),
                 ("Cheaper than everyone else", 1), ("(skip this)", 0)]),
    ("Startup costs", [("$3,500 mower and trailer: $2,000 equipment loan + $1,500 savings", 2),
                       ("A lot of money", 1), ("(skip this)", 0)]),
    ("Legal setup", [("LLC, EIN, business bank account, general liability insurance, local business license", 2),
                     ("An LLC", 1), ("Just start mowing", 0)]),
], "A real plan names a specific customer, prices from actual costs, says where the money comes from, and sets up legal protection before the first job.",
   preview="Your plan")
number("mb5c", 5, "business", 2,
       "Revenue is $200,000 and cost of goods sold is $120,000. What is the gross margin?",
       40, "($200,000 − $120,000) ÷ $200,000 = 40%.", unit="%")
mc("mp5a", 5, "protect", 2, "Two friends start an LLC with no written operating agreement. What's the biggest risk?",
   ["Ownership, decisions, and exits get decided by your state's default rules instead of what you agreed",
    "Nothing", "An automatic IRS audit"], 0,
   "Write down who owns what, who decides, and what happens if someone leaves — while you're still friends.")
mc("mp5b", 5, "protect", 1, "“Commingling funds” means…",
   ["Mixing personal and business money — it weakens LLC protection and makes taxes messy",
    "Legally pooling money with investors", "Using two banks"], 0,
   "One business account, one business card, and clear records keep the LLC's protection intact.")
mc("mp5c", 5, "protect", 3, "In a business contract, an indemnification clause…",
   ["Makes one party cover the other's losses from certain claims", "Sets the price",
    "Lets either party end the contract early"], 0,
   "Indemnity clauses can shift big risks onto you. Have a lawyer review contracts with significant exposure.")


# ═════════════════ How money works & how the debt system works ═════════════════
# One strand per level so every grade band learns where money comes from and
# what happens, step by step, when people borrow.

# Level 0 · K-2
mc("ms0w", 0, "save", 1,
   "Long ago there was no money. A baker 🍞 wanted shoes, but the shoemaker 👞 didn't want bread. What problem does money fix?",
   ["Money lets anyone trade with anyone 🔄", "Money makes bread taste better", "Money makes shoes bigger"], 0,
   "Trading things for things (called barter) only works if both people want what the other has. "
   "Money is something everyone accepts, so the baker can sell bread to anyone and use the money to buy shoes.")
mc("mc0w", 0, "credit", 1, "You borrow $5 from your big sister. What is the $5 now?",
   ["A debt — money you owe and must pay back 🤝", "A present you can keep 🎁", "Free money 🤑"], 0,
   "Money you borrow and still have to pay back is called debt. Paying it back keeps people's trust.")

# Level 1 · 3-5
mc("ms1w", 1, "save", 2, "A $1 bill is just paper. Why can it still buy things?",
   ["Everyone agrees it's worth $1 and trusts they can spend it", "The paper is made of gold",
    "Stores have to give everything away"], 0,
   "Money works because people trust it. In the U.S. the government stands behind the dollar and accepts it for taxes, "
   "so everyone agrees to take it.")
mc("ms1x", 1, "save", 2,
   "A candy bar cost 50¢ when your grandma was little. Now it costs much more. Prices rising over time is called…",
   ["Inflation 🎈", "Saving", "A sale"], 0,
   "Inflation means prices slowly go up over time, so each dollar buys a bit less. That's one reason grown-ups invest "
   "money instead of only keeping it in a piggy bank.")
number("mc1w", 1, "credit", 1,
       "You borrow $50. The lender says you must pay back $5 extra as interest. How much do you pay back in total?",
       55, "You pay back the amount you borrowed ($50, called the principal) plus the interest ($5) = $55.", prefix="$")
mc("mc1x", 1, "credit", 3, "Why do lenders charge interest?",
   ["They can't use that money while you have it, and you might not pay it back",
    "Because they're mean", "The law says every loan must cost double"], 0,
   "Interest pays the lender for waiting and for the risk that a borrower won't pay. Riskier borrowers usually pay more interest.")

# Level 2 · 6-8
mc("ms2w", 2, "save", 2, "A bank pays savers 1% interest and charges borrowers 8%. How does the bank make money?",
   ["From the difference between the two rates", "From the government for free", "By keeping savers' money forever"], 0,
   "Banks take in deposits and make loans. The gap between what they charge borrowers and pay savers (the “spread”) "
   "pays for the bank and its profit. That's why savings rates are usually lower than loan rates.")
number("ms2x", 2, "save", 1,
       "Prices rise 3% this year. A cart of groceries costs $100 today. About how much will the same cart cost next year?",
       103, "3% of $100 is $3, so the same groceries cost about $103. Your money buys a little less each year.", prefix="$")
number("mc2w", 2, "credit", 1,
       "You borrow $200 at 10% simple interest for one year. How much interest do you owe?",
       20, "10% of $200 = $20 of interest, so you'd pay back $220 total.", prefix="$")
mc("mc2x", 2, "credit", 2, "You pay your credit card bill IN FULL and on time every month. How much interest do you usually pay on purchases?",
   ["$0 — interest only hits the balance you carry over", "About 24% of everything you buy", "$5 every time you swipe"], 0,
   "Most cards give a grace period: pay the full statement balance on time and purchases cost no interest. "
   "Carry a balance and interest starts piling up.")
order("mc2y", 2, "credit", 3, "Someone stops paying a credit card. Put what usually happens in order.",
      ["A late fee is charged", "After 30+ days, the late payment is reported to the credit bureaus",
       "The card company closes the account and writes it off", "The debt is sent or sold to a collection agency"],
      "Missing payments snowballs: fees, then a credit-report mark, then default and collections. "
      "Late payments and collections can stay on a credit report for up to 7 years, and you still owe the debt.")

# Level 3 · 9-12
mc("ms3w", 3, "save", 2, "When the Federal Reserve raises interest rates to fight inflation, what usually happens?",
   ["Borrowing gets more expensive, so people and businesses borrow and spend less",
    "Everyone gets a raise", "Prices drop to zero"], 0,
   "The Fed (the U.S. central bank) moves short-term interest rates. Higher rates make loans, mortgages, and credit cards "
   "cost more, which cools spending and slows price increases. Lower rates do the opposite.")
number("mc3w", 3, "credit", 1,
       "You carry a $1,000 credit card balance at 24% APR. About how much interest is added in one month? (Hint: 24% ÷ 12 months)",
       20, "24% a year ÷ 12 = 2% a month. 2% of $1,000 = $20 — and next month you pay interest on the interest too.",
       prefix="$")
mc("mc3x", 3, "credit", 2, "A payday loan charges $15 for every $100 borrowed for two weeks. Roughly what APR is that?",
   ["About 390%", "About 15%", "About 39%"], 0,
   "$15 per $100 is 15% for two weeks. There are 26 two-week periods in a year: 15% × 26 = 390% APR. "
   "That's why payday loans trap people — a credit card is around 20-30%.")
mc("mc3y", 3, "credit", 2, "In the first years of a 30-year mortgage, most of each monthly payment goes to…",
   ["Interest", "Paying down the loan amount (principal)", "Property taxes only"], 0,
   "Loans like mortgages are “amortized”: early payments are mostly interest because the balance is large. "
   "Over time more of each payment goes to principal. Extra principal payments early save the most interest.")
number("mc3z", 3, "credit", 3,
       "Your debt payments are $1,500 a month and your income before taxes is $5,000 a month. What is your debt-to-income ratio?",
       30, "$1,500 ÷ $5,000 = 0.30 = 30%. Lenders check this number; many mortgage lenders want it under about 36-43%.",
       unit="%")

# Level 4 · College 1-2
mc("ms4w", 4, "save", 3, "A bank approves your $10,000 loan. Where does the money that appears in your account come from?",
   ["The bank creates a new deposit for you — most money in the economy is created this way when banks lend",
    "It's moved out of another customer's savings account", "The government prints $10,000 of new bills"], 0,
   "When a bank lends, it adds a new deposit to the borrower's account: new money. Repaying loans removes it. "
   "Banks are limited by capital rules, regulators, interest rates, and how many good borrowers there are, not by a vault of cash.")
number("ms4x", 4, "save", 1,
       "Your savings account pays 4% a year and inflation is 3%. About what is your REAL return (what you gain in buying power)?",
       1, "Real return ≈ interest rate − inflation = 4% − 3% = 1%. If inflation beats your rate, you lose buying power.",
       unit="%")
mc("mc4w", 4, "credit", 2,
   "You have several debts. Which payoff plan saves the MOST interest?",
   ["Avalanche: extra money to the highest interest rate first", "Snowball: smallest balance first",
    "Pay every debt only its minimum forever"], 0,
   "Avalanche saves the most money. Snowball can feel better because debts disappear faster, which helps some people stick with it. "
   "Either beats minimums only.")
mc("mc4x", 4, "credit", 3, "Can most federal student loans be wiped out by filing for bankruptcy?",
   ["Rarely — you must prove “undue hardship” in a separate court case", "Yes, always, after one year",
    "Yes, if you change your name"], 0,
   "Unlike most credit card debt, student loans are very hard to discharge in bankruptcy. Borrow carefully and look at "
   "income-driven repayment options instead.")

# Level 5 · College 3-4
mc("ms5w", 5, "save", 2, "How does the U.S. federal government borrow money when it spends more than it collects in taxes?",
   ["By selling Treasury bills, notes, and bonds to investors", "By taking money from people's bank accounts",
    "It can't borrow — the budget is always balanced"], 0,
   "Deficits are financed by selling Treasury securities. Investors, banks, foreign governments, and the Fed hold them, "
   "and the interest paid on them is part of the federal budget.")
mc("ms5x", 5, "save", 3, "Interest rates rise. What happens to the price of an existing bond that pays a lower fixed rate?",
   ["It falls, so its yield matches new bonds", "It rises", "It doesn't change"], 0,
   "New bonds now pay more, so nobody pays full price for an old low-rate bond. Its price drops until its yield is competitive. "
   "Rising rates hurt bondholders — and banks holding lots of long bonds.")
sort("mc5w", 5, "credit", 2, "Chapter 7 or Chapter 13 bankruptcy?",
     ["Chapter 7", "Chapter 13"],
     [("Non-exempt assets can be sold to pay creditors", 0), ("A court-approved repayment plan over 3 to 5 years", 1),
      ("Can stay on a credit report for up to 10 years", 0), ("Often used to keep a house while catching up on missed payments", 1)],
     "Chapter 7 is liquidation: fast, but assets not protected by exemptions can be sold. Chapter 13 is a repayment plan. "
     "Both damage credit for years, and some debts (most taxes, child support, most student loans) usually survive.")
mc("mc5x", 5, "credit", 3, "You have a fixed-rate 3% mortgage and inflation runs at 5% for several years. In real terms your debt…",
   ["Shrinks — you repay it with dollars that buy less", "Grows by 5% a year", "Stays exactly the same"], 0,
   "Inflation helps borrowers with fixed-rate debt and hurts lenders. That's one reason businesses and governments borrow long-term at fixed rates.")
number("mc5y", 5, "credit", 3,
       "A bank holds $100 of assets funded with only $3 of its own money (the rest is borrowed). By what percent can its assets fall before its own money is wiped out?",
       3, "Its cushion is $3 out of $100 = 3%. High leverage (about 33×) is why small losses in 2008 sank big banks. "
       "Capital rules now force banks to keep bigger cushions.", unit="%")

# ═══════════ Modern money: fiat, crypto, blockchain, global payments ═══════════
# Neutral and risk-forward. Crypto is explained, not recommended; every mention
# of it names the volatility and the lack of insurance.

mc("mfiat2a", 2, "save", 1, "What makes a $20 bill actually worth $20 today?",
   ["The government says it's legal money and people trust it — that's fiat money",
    "You can trade it at any bank for $20 worth of gold",
    "The paper and ink in it are worth $20"], 0,
   "Fiat money isn't backed by gold or silver. It has value because the government backs it, accepts it for taxes, and people trust it.")
mc("mfiat3a", 3, "save", 3, "The U.S. dollar is “fiat” money. That means…",
   ["It's money by government declaration and trust, not backed by a physical metal like gold",
    "It can be traded for a fixed amount of gold, dollar for dollar",
    "It is a type of cryptocurrency"], 0,
   "Since 1971 the dollar hasn't been redeemable for gold. “Fiat” (Latin for “let it be done”) money runs on law and trust.")
mc("midef3a", 3, "save", 1, "An INFLATIONARY asset is one whose…",
   ["Supply can keep growing, which tends to lower the value of each unit over time",
    "Supply is fixed and can never grow",
    "Value is guaranteed by the FDIC"], 0,
   "When more of something can always be made — like fiat money a central bank prints — each unit tends to buy a little less over time.")
sort("midef3b", 3, "save", 3, "Inflationary (supply can grow) or deflationary (supply is capped or shrinking)?",
     ["Inflationary 🎈", "Deflationary 🧊"],
     [("Dollars a central bank can print more of", 0),
      ("Bitcoin, with a hard cap of 21 million coins", 1),
      ("A country's fiat currency", 0),
      ("A coin whose code can never create more than a fixed amount", 1)],
     "Inflationary assets can grow in supply (fiat money). Deflationary assets have a fixed or shrinking supply, so scarcity can support value — but only if people still want them.")
mc("mbc3a", 3, "invest", 3, "A blockchain is best described as…",
   ["A shared digital record, copied across many computers, that's very hard to change",
    "A single company's private spreadsheet",
    "A government savings bond"], 0,
   "Transactions are grouped into “blocks” and linked in a chain. Because thousands of computers hold the same copy, rewriting history is extremely hard.")
mc("mbc3b", 3, "invest", 3, "Why is a blockchain called “decentralized”?",
   ["No single bank, company, or government is in charge of it",
    "It is run from one central office",
    "Only licensed banks are allowed to see it"], 0,
   "Decentralized means control is spread across many independent computers (nodes) instead of one owner. That idea is the heart of cryptocurrencies.")
mc("mbtc4a", 4, "invest", 1, "Bitcoin's supply is…",
   ["Capped near 21 million coins, written into its code",
    "Unlimited — more can always be created",
    "Set each year by the U.S. Treasury"], 0,
   "New bitcoins are released on a shrinking schedule that stops near 21 million. That fixed cap is why it's often called deflationary, unlike fiat money.")
mc("mbtc4b", 4, "invest", 3, "You're thinking of putting your savings into Bitcoin. What's the honest risk?",
   ["Its price is very volatile and it isn't insured — you could lose a lot, fast",
    "None — a fixed supply means the price can only go up",
    "The government will refund you if it drops"], 0,
   "Crypto can swing 50% or more. It isn't FDIC-insured; lost keys or scams mean lost money; and many cryptocurrencies have gone to zero. Never invest money you can't afford to lose.")
mc("mswift4a", 4, "save", 3, "SWIFT is…",
   ["A secure messaging network banks use to send payment instructions across borders",
    "A cryptocurrency that competes with Bitcoin",
    "A U.S. federal tax form"], 0,
   "SWIFT links more than 11,000 banks in over 200 countries. It sends the instructions; the money itself moves through accounts banks hold with each other. Transfers can take time and carry fees.")
mc("mswift4b", 4, "save", 3, "Why do newer systems and blockchains attract interest for sending money abroad?",
   ["Traditional cross-border transfers can be slow and costly; newer rails aim to be faster and cheaper",
    "Because the old systems are already free and instant",
    "Because using SWIFT is illegal"], 0,
   "Moving money between countries has long meant delays and fees. Faster payment systems — and blockchain networks — are competing to improve that.")
mc("mdefl5a", 5, "invest", 3, "Why might an investor who fears inflation want some of a fixed-supply asset?",
   ["Its supply can't be inflated away, so it may hold value if the currency's supply keeps growing",
    "Because the government guarantees its price",
    "Because fixed-supply assets can never fall in price"], 0,
   "A hard-capped asset can't be diluted by “printing more.” But a fixed supply doesn't guarantee a rising price — demand still drives value, and such assets can be very volatile.")

# ═══════════ Business basics, ways to make money, and balanced views ═══════════

mc("mbuy0", 0, "business", 1, "You pay a toy store $10 for a toy 🧸. What does the store do with your $10?",
   ["Uses it to buy more toys to sell and to pay its workers", "Throws it away", "Keeps it in a drawer forever"], 0,
   "Money keeps moving. The store spends what you paid on new things to sell and on its workers, who then spend it too.")
mc("minv1", 1, "earn", 3, "Three common ways to make money are a job, a business, and investing. Which one is INVESTING?",
   ["Putting money to work so it can grow over time", "Getting paid by the hour at a job", "Selling cookies at a stand"], 0,
   "A job pays you for your time. A business earns profit from what you sell. Investing puts money itself to work so it can grow.")
mc("msize2", 2, "business", 3, "How big can a business be?",
   ["Anything from one person to millions of workers", "Only a giant company with many workers", "Only ever one person"], 0,
   "A business can be just you (you make it, sell it, keep the profit) or grow to hire a few people — or thousands, even millions, worldwide.")
mc("mpass3", 3, "earn", 3, "What is PASSIVE income?",
   ["Money that keeps coming with little ongoing work, like rent or dividends",
    "The money from your hourly job", "Money you borrow from a bank"], 0,
   "Active income stops when you stop working (a paycheck). Passive income — from investments or a business that runs without you — can keep coming. It usually takes money or work to set up first.")
mc("mbcben3", 3, "invest", 1, "What is a benefit people see in blockchain technology?",
   ["No single bank or government controls it, and records are very hard to tamper with",
    "One big bank can change the records anytime", "It makes every payment secret and risk-free"], 0,
   "Supporters like that it needs no central middleman and is hard to alter or censor. It isn't magic, though — mistakes can be permanent and it isn't automatically private.")
mc("mbtcben4", 4, "invest", 1, "Supporters say a key benefit of Bitcoin's fixed supply is that…",
   ["No government can create more of it, so it can't be quietly 'printed' into losing value like fiat",
    "The government guarantees its price", "It can only ever go up"], 0,
   "A hard cap means no central bank can inflate it away. That's the appeal. The trade-off is high volatility and no insurance — strengths and risks together.")
mc("mfiatrisk4", 4, "save", 3, "What is a real risk of fiat money like the dollar?",
   ["A central bank can create too much, shrinking its value — the dollar has lost over 90% of its buying power since 1913",
    "Nothing — fiat money never loses value", "It stops working if you travel to another state"], 0,
   "Fiat is flexible but can be over-created. In extreme cases (Germany in the 1920s, Zimbabwe, Venezuela) too much printing destroyed savings. That's part of why some people hold scarce assets too.")

# ═══════════ Paths, entities, retirement, net worth, and risk of each ═══════════

mc("mrisk2", 2, "save", 3, "Which statement about making money is TRUE?",
   ["Every way to earn or grow money carries some risk", "A job is guaranteed to last forever",
    "Investments can never lose value"], 0,
   "Jobs can end, businesses can fail, investments can fall. The goal isn't to avoid all risk — it's to understand it and never bet more than you can afford to lose.")
sort("mentity3", 3, "business", 3, "Sole proprietorship or LLC?",
     ["Sole proprietor", "LLC"],
     [("Just you; you and the business are legally the same", 0),
      ("A separate legal company that can protect your personal assets", 1),
      ("Easiest and cheapest way to start", 0),
      ("Limited liability, if you keep business and personal money separate", 1)],
     "A sole proprietorship is the simple default — but no legal separation. An LLC is a legal company that shields your personal assets if the business is sued or owes money.")
number("mnet3", 3, "save", 1,
       "You own $8,000 in savings and stuff, and you owe $3,000 on a loan. What is your net worth?",
       5000, "Net worth = what you own − what you owe = $8,000 − $3,000 = $5,000.", prefix="$")
mc("mfree3", 3, "save", 3, "Financial freedom mostly comes from…",
   ["Spending less than you earn and buying assets that earn money over time",
    "Winning the lottery", "Earning a big salary and spending all of it"], 0,
   "Freedom isn't about a huge income — it's the gap between what you earn and spend, invested into assets until they can cover your bills.")
mc("mroth4", 4, "invest", 3, "The main difference between a Roth and a traditional IRA is…",
   ["When you pay taxes — Roth is taxed now and grows tax-free; traditional is taxed later",
    "One is a stock and one is cash", "Only the name is different"], 0,
   "Roth: pay tax now, withdraw tax-free in retirement. Traditional: deduct now, pay tax on withdrawals. Which wins depends on your tax rate now vs. later.")
mc("mpaths4", 4, "earn", 1, "Why do many wealthy people invest, not just earn a salary?",
   ["Investments can earn money without trading more of their time",
    "Salaries are illegal to keep", "Investing carries no risk at all"], 0,
   "A salary stops when you stop working. Owning assets (stocks, real estate, a business) lets money work for you — though every investment carries risk.")
mc("mccorp5", 5, "business", 3, "Startups that raise big investment are often C-corporations because a C-corp…",
   ["Can sell stock to many investors — though its profits can be taxed twice",
    "Never pays any tax", "Is the simplest and cheapest way to start"], 0,
   "C-corps can issue stock to many investors (what venture capital needs), but profits can be taxed at the company level and again as dividends. Most small businesses pick an LLC instead.")
mc("mjobrisk5", 5, "protect", 3, "What's a real risk of relying on a single job for all your income?",
   ["If you lose it, your income can stop — savings and other income streams reduce that risk",
    "Jobs never end", "A job is the only option with no downside"], 0,
   "One income source is one point of failure. An emergency fund, in-demand skills, and some investment income make you more resilient.")

# ═══════════ Early-elementary (grades 3-5) foundations ═══════════

sort("mneed1", 1, "save", 3, "Need or want?",
     ["Need", "Want"],
     [("Food to eat", 0), ("A new video game", 1), ("A warm coat in winter", 0), ("Extra candy", 1)],
     "A NEED is something you must have to live and be okay. A WANT is something fun to have. Paying for needs first is a smart habit.")
number("mprof1", 1, "business", 1,
       "You sell $12 of lemonade. Your lemons and cups cost you $4. What is your profit?",
       8, "Profit = sales - costs = $12 - $4 = $8. Profit is what's left after you pay for what you used.", prefix="$")
mc("mplan1", 1, "save", 3, "Why make a money plan?",
   ["So each dollar has a job: some to spend, some to save, some to share",
    "So you can spend it all in one day", "Plans are only for grown-ups"], 0,
   "A plan means your money goes where you choose instead of just disappearing. A simple one: spend some, save some, share some.")

# ═══════════ Adult-life depth: insurance, housing, investing, economy ═══════════

mc("mins3", 3, "protect", 3, "How does insurance actually work?",
   ["Many people pay premiums into a shared pool, and it pays out when a covered loss hits someone",
    "It makes bad things stop happening", "It's free money handed out by the government"], 0,
   "Insurance spreads risk across many people. You pay a small, predictable premium so a single large loss doesn't wipe you out.")
mc("mscam3", 3, "protect", 3, "A text says you won a prize, but you must send a gift-card code first to claim it. You should…",
   ["Stop — it's a scam. Never send codes or money to claim a 'prize'",
    "Send the code fast before the prize expires", "Share your bank password to prove it's you"], 0,
   "Real prizes never require you to pay first. Urgency, gift cards, and requests for codes or passwords are classic scam signs.")
sort("mdebt3", 3, "credit", 3, "Often 'good' debt or often 'bad' debt?",
     ["Often good debt", "Often bad debt"],
     [("A mortgage on a home you can comfortably afford", 0),
      ("Credit-card debt for things you don't need", 1),
      ("A student loan for a degree that clearly raises your income", 0),
      ("A high-interest payday loan", 1)],
     "'Good' debt tends to buy things that grow in value or income; 'bad' debt is high-interest borrowing for things that lose value. Even 'good' debt is only good if you can afford it.")
mc("mhome4", 4, "credit", 1, "On a conventional home loan, why do many buyers aim to put 20% down?",
   ["To avoid paying PMI (private mortgage insurance)", "Because the law requires exactly 20%",
    "So the house becomes free"], 0,
   "With a conventional loan and less than 20% down, lenders usually require PMI, an extra monthly cost. Reaching about 20-22% equity typically ends it.")
mc("mbonds4", 4, "invest", 3, "Compared with stocks, bonds usually…",
   ["Have lower expected returns but smaller ups and downs", "Always earn more than stocks",
    "Carry no risk at all"], 0,
   "A bond is a loan you make; it pays interest and is generally steadier. A stock is ownership; it can grow more but swings more. Higher reward tends to mean higher risk.")
mc("mdca4", 4, "invest", 1, "What is dollar-cost averaging?",
   ["Investing a set amount on a regular schedule, no matter the price",
    "Buying only when prices are at their highest", "Putting all your money in at a single moment"], 0,
   "Investing the same amount regularly means you buy more shares when prices are low and fewer when high — and you don't have to guess the perfect time.")
mc("mlife4", 4, "protect", 3, "Term life insurance is…",
   ["Coverage for a set number of years, usually cheaper than whole life",
    "A type of savings account", "Only available to business owners"], 0,
   "Term life covers you for a fixed period (say 20 years) and is typically the cheapest way to protect people who depend on your income.")
mc("mrec4", 4, "save", 3, "A recession is…",
   ["A period when the economy shrinks and jobs often get harder to find",
    "A time when prices are frozen by law", "Something caused only by the stock market"], 0,
   "The economy moves in cycles of growth and decline. In a downturn, spending and hiring slow — which is why an emergency fund matters.")

# ═══════════ Advanced: scaling, capital, allocation, real estate, estate ═══════════

mc("mscale5", 5, "business", 3, "What does it mean to 'scale' a business?",
   ["Grow output and customers faster than costs, usually with a team and systems",
    "Keep it exactly the same size forever", "Spend every dollar of profit the day it arrives"], 0,
   "Scaling means serving far more customers without costs rising just as fast — built on hiring, systems, and processes so the owner isn't the bottleneck.")
sort("mcapital5", 5, "business", 3, "Debt financing or equity financing?",
     ["Debt financing", "Equity financing"],
     [("A bank loan you repay with interest", 0),
      ("Selling shares of the company to investors", 1),
      ("You keep full ownership", 0),
      ("Causes dilution — your ownership share shrinks", 1)],
     "Debt: borrow and repay with interest, keep ownership. Equity: sell part of the company, no repayment, but you give up a share and control.")
mc("mcashflow4", 4, "business", 3, "A business can be profitable on paper yet still fail because…",
   ["It runs out of cash to pay its bills on time", "Profit and cash are always the same thing",
    "Profit never matters to a business"], 0,
   "Profit is revenue minus expenses over a period; cash flow is money actually in the bank. Slow-paying customers or big upfront costs can drain cash even when profit looks fine.")
mc("malloc5", 5, "invest", 3, "Asset allocation mainly refers to…",
   ["How you split money across stocks, bonds, cash, and other assets",
    "Picking the single best stock", "The exact day you buy"], 0,
   "Your mix of asset types drives most of your long-term risk and return — more than individual stock picks or timing.")
mc("mlever5", 5, "invest", 3, "Using a mortgage to invest in property is 'leverage.' Leverage…",
   ["Magnifies both gains and losses", "Removes all risk", "Can only ever increase your returns"], 0,
   "Borrowing lets you control a larger asset with less cash, so a rise multiplies your gain — but a fall multiplies your loss just the same.")
mc("mwill5", 5, "protect", 3, "If someone dies without a will…",
   ["The state's default rules decide who inherits", "Everything automatically goes to charity",
    "Nothing can ever be passed on to anyone"], 0,
   "With no will, 'intestacy' laws in your state decide who gets what — which may not match your wishes. A will (or trust) keeps the choice yours.")
mc("mloss5", 5, "invest", 3, "In behavioral finance, 'loss aversion' is the tendency to…",
   ["Feel losses more strongly than equal gains, which can trigger panic selling",
    "Love taking huge risks at all times", "Ignore money matters completely"], 0,
   "Because a loss stings more than the same-size gain feels good, people often sell in a panic at the bottom — exactly the wrong time. A plan made in calm times helps.")
mc("mnego4", 4, "earn", 3, "When negotiating a job offer, it helps to…",
   ["Research the typical pay range and weigh total compensation, not just salary",
    "Accept the very first number instantly", "Refuse to discuss benefits at all"], 0,
   "Knowing the market range and counting benefits, bonus, and retirement match (total comp) lets you negotiate from facts. A small early raise compounds over a career.")

# ═══════════ Teen essentials: college, credit, budgeting, banking, brackets ═══════════

mc("mcollege3", 3, "protect", 3, "Paying for college: which is usually FREE money you don't repay?",
   ["Grants and scholarships", "Federal student loans", "Private student loans"], 0,
   "Grants (like Pell) and scholarships don't have to be repaid — apply for as many as you can. Loans must be repaid with interest. The FAFSA unlocks federal aid.")
mc("mbuild3", 3, "credit", 3, "A solid way to build a good credit score is to…",
   ["Use a little credit and pay the bill on time, every time", "Max out every card you have",
    "Never pay any bill"], 0,
   "On-time payments are the biggest factor. Using a small part of your limit and paying in full builds a strong score over time.")
mc("mbank3", 3, "save", 3, "What's the difference between a debit card and a credit card?",
   ["A debit card spends your own money; a credit card borrows money you must repay",
    "They are exactly the same thing", "A debit card always charges interest"], 0,
   "Debit pulls from your checking balance. Credit is a short-term loan — handy, but it must be repaid, and carrying a balance costs interest.")
sort("mbudget3", 3, "save", 3, "In a 50/30/20 budget, which bucket does this belong in?",
     ["Needs (50%)", "Wants (30%)", "Save / pay off debt (20%)"],
     [("Rent and groceries", 0), ("Streaming and eating out", 1),
      ("Emergency fund and extra loan payments", 2), ("The electric bill", 0)],
     "50/30/20 is a popular guide: about half to needs, a third to wants, the rest to saving and paying down debt. It's a starting point, not a rule.")
mc("mbracket4", 4, "protect", 3, "Does moving into a higher tax bracket lower your total take-home pay?",
   ["No — only the income inside the higher bracket is taxed at the higher rate",
    "Yes, suddenly all your income is taxed more", "Yes, a raise always reduces your pay"], 0,
   "Brackets are tiered like steps. A raise is never a net loss: only the dollars that land in the new bracket are taxed at its higher rate.")

# ═════════════════════════════════ Lessons ═════════════════════════════════
# Short picture-book style explainers students read before (or after) the
# challenges on the same skill. Each slide is one idea in plain words.
LESSONS = [
    {"id": "what-is-money", "level": 0, "skill": "save", "icon": "🪙", "title": "What is money?", "slides": [
        "🍞👞 Long ago, people traded things. A baker gave bread to get shoes.",
        "😕 But what if the shoe maker did not want bread? No trade!",
        "🪙 So people made money. Everyone takes money for things.",
        "💵 Now the baker sells bread for money. Then he buys shoes.",
        "🐷 With money you can do three things: spend, save, or share.",
    ]},
    {"id": "borrowing-promise", "level": 0, "skill": "credit", "icon": "🤝", "title": "Borrowing is a promise", "slides": [
        "✏️ When you borrow a pencil, you promise to give it back.",
        "💵 Grown-ups borrow money too. Money you owe is called DEBT.",
        "👍 Pay it back on time, and people will trust you. They will lend again.",
        "📒 For grown-ups, that trust has a name: a CREDIT SCORE.",
    ]},
    {"id": "debt-and-interest", "level": 1, "skill": "credit", "icon": "💳", "title": "Debt and interest", "slides": [
        "💵 The money you borrow is called the PRINCIPAL.",
        "➕ Lenders charge extra for letting you use their money. That extra is INTEREST.",
        "🧮 Borrow $100 at 10% interest for a year → pay back $110.",
        "⏳ The longer you take to pay, the more interest you usually pay.",
        "🧠 Smart rule: borrow only when the thing is really worth the extra cost.",
    ]},
    {"id": "inflation", "level": 1, "skill": "save", "icon": "🎈", "title": "Why prices go up", "slides": [
        "🍫 Candy costs more today than when your grandparents were young.",
        "🎈 When prices slowly go up over time, that is INFLATION.",
        "📉 With inflation, the same dollar buys a little less each year.",
        "🌱 So people invest, to help their money grow faster than prices.",
    ]},
    {"id": "how-banks-work", "level": 2, "skill": "save", "icon": "🏦", "title": "How banks work", "slides": [
        "🏦 Savers put money in the bank. The bank pays them a little interest.",
        "🏠 The bank lends money to borrowers and charges them MORE interest.",
        "💰 The difference (the “spread”) is how the bank earns money.",
        "🛡️ In the U.S., the FDIC insures bank deposits up to $250,000 per depositor, per bank, per ownership category.",
        "⚠️ Some apps that look like banks aren't banks. Check that your money is FDIC-insured.",
    ]},
    {"id": "credit-cards", "level": 2, "skill": "credit", "icon": "💳", "title": "Credit cards: tool or trap?", "slides": [
        "💳 A credit card is a loan every time you swipe.",
        "✅ Pay the FULL balance by the due date → usually $0 interest, and your credit score grows.",
        "⚠️ Pay only the MINIMUM → interest piles up, often 20-30% a year.",
        "📉 Miss payments → late fees → a mark on your credit report → collections.",
        "📅 Late payments can stay on your credit report for up to 7 years.",
    ]},
    {"id": "the-fed", "level": 3, "skill": "save", "icon": "🏛️", "title": "The Fed and interest rates", "slides": [
        "🏛️ The Federal Reserve (“the Fed”) is the central bank of the United States.",
        "🎚️ It moves short-term interest rates up or down.",
        "⬆️ Higher rates → loans cost more → people borrow and spend less → inflation cools.",
        "⬇️ Lower rates → borrowing is cheaper → more spending and hiring.",
        "🏠 That's why mortgage and car-loan rates change when the Fed acts.",
    ]},
    {"id": "credit-system", "level": 3, "skill": "credit", "icon": "📒", "title": "How the credit system works", "slides": [
        "📒 Three credit bureaus (Equifax, Experian, TransUnion) keep reports on how you pay your debts.",
        "🔢 A credit score (like FICO) turns that report into a number, usually 300-850.",
        "🥇 Biggest factors: paying on time, then how much of your credit limits you use.",
        "🏠 Your score changes the interest rate you pay on cars, homes, and business loans.",
        "🆓 You can check your reports free at AnnualCreditReport.com.",
    ]},
    {"id": "leverage", "level": 3, "skill": "credit", "icon": "🔍", "title": "Leverage: a magnifying glass", "slides": [
        "🔍 Leverage means using borrowed money to control something bigger.",
        "📈 $10k of yours + $40k borrowed buys a $50k asset. If it rises 20%, you gain $10k — 100% on YOUR money.",
        "📉 If it falls 20%, you lose $10k — ALL of your money. And you still owe the $40k.",
        "🧠 Leverage magnifies gains AND losses. Use it only when the income can cover the payments.",
    ]},
    {"id": "start-an-llc", "level": 3, "skill": "business", "icon": "🏢", "title": "Start an LLC, step by step", "slides": [
        "1️⃣ Pick a name and check that it's available in your state.",
        "2️⃣ File Articles of Organization with your Secretary of State and pay the state fee.",
        "3️⃣ Get an EIN (your business's tax ID) free at IRS.gov. Never pay a site for it.",
        "4️⃣ Open a business bank account with your formation papers and EIN.",
        "📝 Also: write an operating agreement, check local licenses, and keep business and personal money separate.",
    ]},
    {"id": "where-money-comes-from", "level": 4, "skill": "save", "icon": "🌀", "title": "Where money really comes from", "slides": [
        "🌀 Most money isn't paper bills. It's numbers in bank accounts.",
        "🏦 When a bank makes a loan, it creates a brand-new deposit in the borrower's account.",
        "↩️ When the loan is repaid, that money disappears again.",
        "🏛️ The Fed influences how much lending happens by setting interest rates; regulators set capital rules.",
        "🧠 So the debt system and the money system are the same system.",
    ]},
    {"id": "getting-out-of-debt", "level": 4, "skill": "credit", "icon": "🧗", "title": "Getting out of debt", "slides": [
        "📋 List every debt: balance, interest rate, minimum payment.",
        "🏔️ Avalanche: extra money to the highest rate first. Saves the most.",
        "⛄ Snowball: smallest balance first. Quick wins keep you going.",
        "🚫 Avoid payday loans and “debt relief” companies that charge big fees up front.",
        "🎓 Student loans are very hard to erase in bankruptcy. Look at income-driven repayment.",
    ]},
    {"id": "when-debt-goes-wrong", "level": 5, "skill": "credit", "icon": "⚖️", "title": "When debt goes wrong", "slides": [
        "⚖️ Bankruptcy is a legal process for people or businesses that can't pay.",
        "🔨 Chapter 7 sells non-exempt assets; Chapter 13 sets a 3-to-5-year repayment plan.",
        "📉 Both hurt credit for years, and some debts usually survive (most taxes, child support, most student loans).",
        "🏦 In 2008, banks with ~30× leverage were wiped out by small losses. Leverage cuts both ways.",
    ]},

    # ── Earning ──
    {"id": "how-you-earn", "level": 0, "skill": "earn", "icon": "💼", "title": "How people earn money", "slides": [
        "💼 Most grown-ups get money by doing a JOB.",
        "🧑‍🍳 A job is work that helps other people. A cook makes food. A nurse helps sick people.",
        "⏰ The more hours you work, the more money you can earn.",
        "🧒 Kids can earn too: walk a dog, rake leaves, or help a neighbor.",
        "💡 You earn money by doing work that others will pay for.",
    ]},
    {"id": "your-paycheck", "level": 2, "skill": "earn", "icon": "💵", "title": "What's in a paycheck", "slides": [
        "💵 GROSS PAY is the money you earn before anything is taken out.",
        "✂️ Your employer takes out taxes before you see the money. This is called WITHHOLDING.",
        "🏛️ Some goes to income tax. Some goes to Social Security and Medicare (called FICA).",
        "🏠 NET PAY is what's left — the money that lands in your bank account.",
        "📊 Always build your budget from net pay, not gross pay.",
    ]},
    {"id": "work-for-yourself", "level": 3, "skill": "earn", "icon": "💻", "title": "Working for yourself", "slides": [
        "🧑‍💼 A W-2 EMPLOYEE works for a company that withholds taxes from each paycheck.",
        "🧑‍💻 A 1099 CONTRACTOR is self-employed and gets paid in full — no taxes taken out.",
        "💰 Sounds great? Contractors must pay their OWN taxes later, including self-employment tax.",
        "🧮 Smart habit: set aside about 25-30% of every payment for taxes.",
        "🚀 A SIDE HUSTLE (tutoring, reselling, a service) is a 1099 job you build on your own time.",
    ]},

    # ── Investing ──
    {"id": "money-can-grow", "level": 0, "skill": "invest", "icon": "🌱", "title": "Money can grow", "slides": [
        "🌱 Plant a seed, water it, and wait. It grows into a plant with MORE seeds.",
        "💰 Money can grow too. Put it somewhere safe and wait.",
        "🏦 A bank pays you a little extra for keeping money there. That extra is INTEREST.",
        "⏳ The longer you leave it, the more it grows.",
        "🐷 So saving early gives your money more time to grow.",
    ]},
    {"id": "compounding", "level": 2, "skill": "invest", "icon": "⛄", "title": "Compounding: the snowball", "slides": [
        "⛄ Roll a snowball downhill. It picks up more snow and gets bigger faster.",
        "💰 Money can do this too. You earn interest — then interest on that interest.",
        "🧮 $100 at 10% becomes $110, then $121, then $133… growing faster each year.",
        "⏳ The secret ingredient is TIME. Starting young matters more than starting big.",
        "🚀 This is called COMPOUNDING, and it turns small savings into large ones.",
    ]},
    {"id": "stocks-and-funds", "level": 3, "skill": "invest", "icon": "📊", "title": "Stocks, funds, and spreading risk", "slides": [
        "📈 A STOCK is a tiny piece of ownership in a company.",
        "🎢 One company's stock can soar or crash — risky if it's all you own.",
        "🧺 DIVERSIFICATION means spreading money across many investments, so one loss won't sink you.",
        "📊 An INDEX FUND buys a little of hundreds of companies at once — instant diversification, low fees.",
        "💡 For most people, low-cost index funds beat trying to pick the next winner.",
    ]},
    {"id": "investing-long-run", "level": 4, "skill": "invest", "icon": "⏳", "title": "Investing for the long run", "slides": [
        "🏢 Many employers offer a 401(k) and MATCH part of what you put in.",
        "🎁 A match is free money — a 50% match is an instant 50% return. Grab the full match.",
        "🧾 A ROTH IRA lets your money grow TAX-FREE for retirement (you pay tax now, not later).",
        "💸 Watch FEES: a 1% yearly fee quietly eats a big slice of your growth over decades.",
        "📅 DOLLAR-COST AVERAGING — investing the same amount on a schedule — beats timing the market.",
    ]},

    # ── Taxes ──
    {"id": "what-is-a-tax", "level": 1, "skill": "protect", "icon": "🧾", "title": "What is a tax?", "slides": [
        "🧾 A TAX is money people pay to the government.",
        "🏫 Taxes pay for things we all share: roads, schools, firefighters, and parks.",
        "🛒 When you buy a $10 toy, you might pay a little extra. That's SALES TAX.",
        "🗺️ Sales tax is different in different states — some have none at all.",
        "🤝 Taxes are how a town pays for things together.",
    ]},
    {"id": "taxes-on-earnings", "level": 3, "skill": "protect", "icon": "🧮", "title": "Taxes on what you earn", "slides": [
        "💵 When you work, you pay INCOME TAX on what you earn.",
        "🏛️ You also pay into Social Security and Medicare (FICA), which support older people.",
        "📄 A W-4 form tells your employer how much tax to withhold from each paycheck.",
        "🧾 Each spring you file a TAX RETURN to settle up. Too much withheld? You get a REFUND.",
        "⚖️ A refund isn't a gift — it's your own money the government held all year.",
    ]},
    {"id": "self-employed-taxes", "level": 4, "skill": "protect", "icon": "📄", "title": "Taxes when you work for yourself", "slides": [
        "🧑‍💻 No employer withholds your taxes when you're self-employed. That job is now yours.",
        "🧮 You owe SELF-EMPLOYMENT TAX: 15.3% for Social Security and Medicare, plus income tax.",
        "📅 You pay as you go with QUARTERLY ESTIMATED TAXES (IRS Form 1040-ES), four times a year.",
        "🧾 Track business expenses — many are DEDUCTIONS that lower what you owe.",
        "💡 Rule of thumb: set aside about 25-30% of income, and keep every receipt.",
    ]},

    # ── Modern money ──
    {"id": "fiat-money", "level": 2, "skill": "save", "icon": "💵", "title": "What is fiat money?", "slides": [
        "💵 FIAT MONEY is money a government declares is official and legal to use.",
        "📜 'Fiat' is Latin for 'let it be done.' The dollar isn't backed by gold anymore.",
        "✅ It's easy to use and accepted almost everywhere — that's its big strength.",
        "🖨️ But a central bank can create more of it. Make too much, and your money buys less.",
        "🌍 Almost all money today — dollars, euros, yen — is fiat money.",
    ]},
    {"id": "inflationary-deflationary", "level": 3, "skill": "save", "icon": "⚖️", "title": "Inflationary vs deflationary", "slides": [
        "🎈 An INFLATIONARY asset can grow in supply. Make more of it, and each unit tends to lose value.",
        "💵 Fiat money is inflationary: central banks can print more, so cash slowly loses buying power.",
        "🧊 A DEFLATIONARY asset has a fixed or shrinking supply, so scarcity can help it hold value.",
        "🏠 Hard-to-make things — gold, real estate, a capped digital coin — can't be printed at will.",
        "🧠 This is one reason people invest: to own assets that can outpace inflation.",
    ]},
    {"id": "blockchain", "level": 3, "skill": "invest", "icon": "⛓️", "title": "What is a blockchain?", "slides": [
        "⛓️ A BLOCKCHAIN is a digital record, or ledger, copied across thousands of computers.",
        "📝 Transactions are grouped into 'blocks' and linked in order, forming a chain.",
        "🔒 Once added, a block is very hard to change, because everyone holds a copy.",
        "🙅 No single bank or company is in charge — it's DECENTRALIZED, and hard to censor.",
        "⚖️ Upside: no middleman to trust. Downside: a mistake can be permanent, and it can be slow.",
    ]},
    {"id": "bitcoin", "level": 4, "skill": "invest", "icon": "🪙", "title": "Bitcoin and cryptocurrency", "slides": [
        "🪙 BITCOIN is digital money on a blockchain, with no bank or government in charge.",
        "🔢 Its supply is capped near 21 million, so no one can 'print' more and water it down.",
        "🌍 Upside: it's borderless, open to anyone with a phone, and you can hold it yourself.",
        "🎢 Downside: the price is very VOLATILE — it can rise or fall by half in a short time.",
        "🛡️ It's NOT insured. Lose your keys or get scammed, and the money is gone for good.",
        "🧠 Thousands of other cryptocurrencies exist, and many have failed. Learn before you leap.",
    ]},
    {"id": "sending-money-worldwide", "level": 4, "skill": "save", "icon": "🌍", "title": "Sending money across borders", "slides": [
        "🌍 To move money between countries, banks need a secure way to talk to each other.",
        "✉️ SWIFT is a global MESSAGING network linking more than 11,000 banks in over 200 countries.",
        "🔁 SWIFT sends the instructions. The money moves through accounts banks hold with each other.",
        "🐢 It's reliable, but a transfer can take time and carry fees.",
        "⚡ Newer payment systems and blockchains aim to make this faster and cheaper.",
    ]},

    # ── Adult-life depth (high school → college) ──
    {"id": "insurance-basics", "level": 3, "skill": "protect", "icon": "🛟", "title": "Insurance: sharing risk", "slides": [
        "🛟 INSURANCE shares risk. Many people pay in, and the pool pays out when one of them has a loss.",
        "💵 The regular payment you make is called a PREMIUM.",
        "🧾 When you file a claim, you often pay a DEDUCTIBLE first, then insurance covers the rest up to its limits.",
        "🚗 Common types: health, auto, renters or home, and life insurance.",
        "🧠 Insurance won't stop bad things, but it keeps one big event from wiping you out.",
    ]},
    {"id": "scams-and-fraud", "level": 3, "skill": "protect", "icon": "🚨", "title": "Scams and protecting your money", "slides": [
        "🚨 Scammers try to trick you into sending money or sharing private information.",
        "🎁 Red flags: 'you won a prize,' intense urgency, or a request for gift cards or codes.",
        "🔐 Never share passwords, one-time codes, or your full card number with someone who contacted YOU.",
        "🏦 A real bank won't ask for your password or PIN by text, call, or email.",
        "🧠 If it feels urgent or too good to be true, stop and check with someone you trust.",
    ]},
    {"id": "good-vs-bad-debt", "level": 3, "skill": "credit", "icon": "💸", "title": "Good debt vs bad debt", "slides": [
        "💸 Not all debt is the same. Some can build your future; some just drains it.",
        "🏠 'Good' debt usually buys something that grows in value or income — a home, or a degree that raises your pay.",
        "🛍️ 'Bad' debt is high-interest borrowing for things that lose value or you don't really need.",
        "📉 The higher the interest rate, the harder a debt works against you.",
        "🧠 Before borrowing, ask: will this money make or save me more than it costs?",
    ]},
    {"id": "renting-vs-buying", "level": 4, "skill": "credit", "icon": "🏠", "title": "Renting vs buying a home", "slides": [
        "🏠 Renting is flexible and lower-commitment. Buying builds EQUITY — ownership you keep.",
        "💰 Buying needs a down payment, plus closing costs and ongoing upkeep.",
        "🛡️ With a conventional loan, putting 20% down lets you avoid PMI (private mortgage insurance).",
        "📈 A home can rise in value — but prices can fall too. It isn't guaranteed.",
        "🧠 Rent vs. buy depends on how long you'll stay, your savings, and the local market.",
    ]},
    {"id": "how-a-mortgage-works", "level": 4, "skill": "credit", "icon": "🏦", "title": "How a mortgage works", "slides": [
        "🏦 A MORTGAGE is a long-term loan to buy a home, with the home itself as collateral.",
        "🧮 Each payment splits between INTEREST (the cost of borrowing) and PRINCIPAL (the balance owed).",
        "📉 Early on, most of the payment is interest; over time more goes to principal. That's AMORTIZATION.",
        "📅 Terms are often 15 or 30 years. A longer term means smaller payments but more total interest.",
        "🔒 A fixed rate stays the same for the whole loan; an adjustable rate (ARM) can change over time.",
    ]},
    {"id": "stocks-vs-bonds", "level": 4, "skill": "invest", "icon": "⚖️", "title": "Stocks vs bonds: risk and return", "slides": [
        "📈 A STOCK is a share of a company. A BOND is a loan you make to a company or government.",
        "💵 Bonds pay interest and return your money at the end; stocks can grow, but can also fall.",
        "⚖️ Stocks usually have higher expected returns but bigger swings. Bonds are steadier with lower returns.",
        "🧺 Many investors hold both, shifting toward bonds as they near the time they'll need the money.",
        "🧠 Higher potential reward almost always comes with higher risk.",
    ]},
    {"id": "diversification-and-steady-investing", "level": 4, "skill": "invest", "icon": "🧺", "title": "Diversifying and investing steadily", "slides": [
        "🧺 DIVERSIFY: don't put everything in one stock. Spread your money, often with an index fund.",
        "🌍 An index fund holds a whole market at once, so one company's failure barely dents you.",
        "📅 DOLLAR-COST AVERAGING means investing a set amount on a schedule, whatever the price.",
        "🚫 Trying to time the market — guessing the highs and lows — usually loses to steady investing.",
        "🧠 For most long-term investors, boring and consistent beats exciting and risky.",
    ]},
    {"id": "insurance-you-need", "level": 4, "skill": "protect", "icon": "🚑", "title": "Insurance you'll actually need", "slides": [
        "🚑 HEALTH insurance covers medical care. Without it, one illness or injury can cost a fortune.",
        "🚗 AUTO insurance is legally required to drive in most states.",
        "🏠 RENTERS or HOME insurance protects your belongings and your place.",
        "🧬 LIFE insurance supports people who depend on you. TERM life covers a set period and is usually cheaper than whole life.",
        "🦽 DISABILITY insurance replaces income if you can't work — your ability to earn is your biggest asset.",
    ]},
    {"id": "the-economy-and-cycles", "level": 4, "skill": "save", "icon": "🌐", "title": "The economy: supply, demand, and cycles", "slides": [
        "🌐 Prices come from SUPPLY and DEMAND: scarce and wanted pushes prices up; plentiful pushes them down.",
        "📈 The whole economy grows and shrinks in cycles, not a straight line.",
        "📉 A RECESSION is a stretch when the economy shrinks and jobs get harder to find.",
        "🏛️ Governments and central banks use spending, taxes, and interest rates to steady the cycle.",
        "🧠 Expect ups and downs. An emergency fund and steady habits carry you through the downs.",
    ]},

    # ── Advanced (college): scaling, capital, allocation, estate ──
    {"id": "reading-business-numbers", "level": 4, "skill": "business", "icon": "📘", "title": "Reading a business's numbers", "slides": [
        "📘 A business tracks its money with a few key statements.",
        "💵 The INCOME STATEMENT (P&L): revenue − expenses = profit (net income).",
        "🌊 CASH FLOW is different — it's money actually moving in and out. A profitable business can still run out of cash.",
        "⚖️ The BALANCE SHEET shows what the business owns (assets) and owes (liabilities) at a moment in time.",
        "🧠 Profit is the scoreboard; cash flow is the oxygen. A healthy business needs both.",
    ]},
    {"id": "negotiating-pay", "level": 4, "skill": "earn", "icon": "🤝", "title": "Negotiating pay and offers", "slides": [
        "🤝 Pay is often NEGOTIABLE — the first offer is rarely the best one.",
        "🔎 Research the typical pay range for the role before you talk numbers.",
        "💼 Look at TOTAL compensation: salary plus benefits, bonus, retirement match, and time off.",
        "🗣️ State a specific, researched number with confidence, then let silence do some of the work.",
        "🧠 A small raise early compounds across a whole career — well worth the brief discomfort.",
    ]},
    {"id": "scaling-a-company", "level": 5, "skill": "business", "icon": "🚀", "title": "Building and scaling a company", "slides": [
        "🚀 SCALING means growing output and customers faster than costs — without chaos.",
        "👥 You hire people and build a TEAM, trading some control for far more capacity.",
        "⚙️ SYSTEMS and processes let the business run without the owner doing everything.",
        "📦 Stages: the founder does all → first hires → managers lead teams → the company runs on its own.",
        "🧠 Scaling adds payroll, management, and risk — grow when demand and cash flow can support it.",
    ]},
    {"id": "raising-capital", "level": 5, "skill": "business", "icon": "💼", "title": "Raising capital: debt vs equity", "slides": [
        "💼 To grow faster, a business may raise CAPITAL — money from outside.",
        "🏦 DEBT financing is a loan: you repay it with interest but keep full ownership.",
        "🤝 EQUITY financing sells part of the company to investors — no repayment, but you give up a share.",
        "📉 Selling equity means DILUTION: your slice gets smaller, even if the whole pie grows bigger.",
        "🧠 Startups often raise equity from angels or venture capital; most small businesses use loans or their own cash.",
    ]},
    {"id": "asset-allocation", "level": 5, "skill": "invest", "icon": "📐", "title": "Asset allocation and risk", "slides": [
        "📐 ASSET ALLOCATION is how you split money across stocks, bonds, cash, and other assets.",
        "🎯 It drives most of your long-term risk and return — more than picking individual stocks.",
        "🕰️ A longer time horizon usually allows more stocks; nearing your goal, you shift toward safer assets.",
        "🔄 REBALANCING means periodically returning to your target mix after the markets drift it.",
        "🧠 Match your mix to your goals, your timeline, and how much risk you can truly handle.",
    ]},
    {"id": "real-estate-investing", "level": 5, "skill": "invest", "icon": "🏘️", "title": "Real estate as an investment", "slides": [
        "🏘️ Real estate can earn two ways: RENTAL income and a rise in property value.",
        "🏦 Investors often use LEVERAGE — a mortgage — to control a large asset with less cash down.",
        "💵 CASH FLOW is the rent left after mortgage, taxes, insurance, and repairs are paid.",
        "⚠️ Risks: empty units, big repairs, falling prices, and it's slow to sell (illiquid).",
        "🧠 Leverage magnifies gains AND losses — the same force that helps you can hurt you.",
    ]},
    {"id": "taxes-for-owners", "level": 5, "skill": "protect", "icon": "📑", "title": "Taxes for business owners", "slides": [
        "📑 Business owners are taxed on PROFIT, not on every dollar that comes in.",
        "🧾 Ordinary, necessary business expenses can be DEDUCTED, lowering taxable profit.",
        "🔄 Most small businesses are 'pass-through': profit is taxed on the owner's personal return.",
        "📅 Owners usually pay ESTIMATED taxes four times a year instead of having tax withheld from a paycheck.",
        "🧠 Tax rules are complex and change often — a good CPA frequently saves more than they cost.",
    ]},
    {"id": "estate-basics", "level": 5, "skill": "protect", "icon": "📜", "title": "Protecting your wealth: wills and trusts", "slides": [
        "📜 Your ESTATE is everything you own. Planning decides who gets it and who decides for you.",
        "✍️ A WILL states your wishes; without one, your state's default rules decide instead.",
        "🏛️ A TRUST can pass assets more privately and smoothly, often avoiding probate court.",
        "📋 BENEFICIARY forms on accounts and insurance often override a will — keep them updated.",
        "🧠 It's not only for the wealthy — anyone with people or assets to protect benefits.",
    ]},
    {"id": "behavioral-finance", "level": 5, "skill": "invest", "icon": "🧠", "title": "Your brain and money", "slides": [
        "🧠 Your own mind can sabotage good money decisions, even when you know better.",
        "😱 LOSS AVERSION: losing $100 hurts more than gaining $100 feels good — so fear drives bad timing.",
        "📣 HERD behavior and FOMO push people to buy high in the hype and sell low in the panic.",
        "🪞 Overconfidence makes us believe we can beat the market or spot the next big thing.",
        "🧠 The fix: a plan made in calm times, automatic investing, and tuning out the noise.",
    ]},

    # ── Early-elementary foundations (grades 3-5) ──
    {"id": "saving-and-spending", "level": 1, "skill": "save", "icon": "🐷", "title": "Saving and spending", "slides": [
        "🐷 When you get money, you can SPEND it now or SAVE it for later.",
        "🍭 A WANT is something fun you'd like. A NEED is something you must have.",
        "💡 Smart savers pay for needs first, then pick wants carefully.",
        "🎯 Saving a little each time adds up to something big later.",
        "🧠 Try to save some of every dollar you get.",
    ]},
    {"id": "your-first-business", "level": 1, "skill": "business", "icon": "🍋", "title": "Your first little business", "slides": [
        "🍋 Say you sell lemonade. The cups and lemons COST you money.",
        "💵 The money people pay you for drinks is your sales.",
        "🧮 PROFIT is what's left over: your sales minus your costs.",
        "📈 Sell more, or spend less on supplies, to grow your profit.",
        "🧠 Every business, big or small, tries to earn a profit.",
    ]},
    {"id": "make-a-money-plan", "level": 1, "skill": "save", "icon": "🗒️", "title": "Make a money plan", "slides": [
        "🗒️ A money plan helps you decide where your money goes.",
        "🟢 Some to SPEND on things you need and want.",
        "🔵 Some to SAVE for bigger goals later.",
        "💜 Some to SHARE or give to help others.",
        "🧠 A plan gives every dollar a job, so it doesn't just disappear.",
    ]},

    # ── Business basics & ways to make money ──
    {"id": "buying-and-selling", "level": 0, "skill": "business", "icon": "🛒", "title": "How buying and selling works", "slides": [
        "🛒 A store sells things people want: toys, food, and more.",
        "💵 You give the store money. The store gives you the toy. That's a SALE!",
        "🔁 The store uses your money to buy more toys to sell.",
        "🧺 It also pays its workers. They spend that money at other stores.",
        "💡 Buying and selling means trading money for things you want.",
    ]},
    {"id": "ways-to-make-money", "level": 1, "skill": "earn", "icon": "💰", "title": "Ways to make money", "slides": [
        "💰 There's more than one way to make money. Here are three big ones.",
        "🧑‍🔧 1) Get a JOB: you do work, and someone pays you for your time.",
        "🏪 2) Own a BUSINESS: you sell something and keep the profit.",
        "🌱 3) INVEST: you put money to work so it can grow over time.",
        "🧠 Many grown-ups use more than one. You can too, someday!",
    ]},
    {"id": "solo-to-big-company", "level": 2, "skill": "business", "icon": "🏢", "title": "From one person to a big company", "slides": [
        "🧑‍🍳 A business can be just ONE person — you make it, you sell it, you keep the profit.",
        "👥 As it grows, you can HIRE people to help do more than you could alone.",
        "🏢 Big companies can have thousands — even millions — of workers around the world.",
        "💵 The OWNER earns profit (what's left after costs). WORKERS earn pay for their time.",
        "🧠 More workers can mean more sales, but also more costs and more to manage.",
    ]},
    {"id": "active-passive-income", "level": 3, "skill": "earn", "icon": "⏳", "title": "Active and passive income", "slides": [
        "⏰ ACTIVE income is money you earn by working — a paycheck for your time.",
        "😴 PASSIVE income keeps coming with little ongoing work: rent, dividends, a business that runs without you.",
        "🧑‍💼 A job is active. If you stop working, the paycheck stops.",
        "🌱 Investments and a business you own can earn even while you sleep.",
        "🧠 It usually takes money or effort up front, but passive income means not trading ALL your time for money.",
    ]},

    # ── Capstone: comparing forms of money ──
    {"id": "money-compared", "level": 4, "skill": "save", "icon": "🧭", "title": "Fiat, gold, and crypto compared", "slides": [
        "💵 FIAT money (dollars) is made by governments. Easy to use and accepted everywhere.",
        "🖨️ But central banks can make more. The dollar has lost over 90% of its buying power since 1913.",
        "💥 Taken to the extreme, fiat can collapse — Germany, Zimbabwe, and Venezuela all saw it happen.",
        "🪙 GOLD is scarce and has held value for thousands of years, but it's heavy and hard to spend.",
        "⛓️ CRYPTO like Bitcoin is scarce by code and borderless, but new and very volatile.",
        "🧭 No money is perfect. Each trades off safety, scarcity, and ease of use — learn the trade-offs, don't follow hype or fear.",
    ]},

    # ── Paths, options, and the risk in each ──
    {"id": "every-choice-has-risk", "level": 2, "skill": "save", "icon": "⚠️", "title": "Every choice has a risk", "slides": [
        "⚠️ Every way to make or grow money has some RISK — a chance it doesn't go as planned.",
        "🧑‍🔧 A job can end if a business closes or times get hard.",
        "🏪 A new business can lose money, especially at the start.",
        "📈 Investments can fall in value, sometimes a lot.",
        "🧠 Smart people don't avoid all risk — they understand it and never bet more than they can lose.",
    ]},
    {"id": "employee-owner-investor", "level": 4, "skill": "earn", "icon": "🔀", "title": "Employee, owner, or investor", "slides": [
        "🧑‍💼 EMPLOYEE: you trade time for a paycheck. Steady, but income stops if you stop.",
        "🏪 OWNER (self-employed): you run a business. More control and upside, more risk and work.",
        "🏢 BUSINESS BUILDER: you build a company that runs with a team, so it can grow beyond your own hours.",
        "📈 INVESTOR: your money works for you through stocks, real estate, or other assets.",
        "🧠 Most people start as employees. Many wealthy people combine all four — and almost all invest.",
    ]},

    # ── Business entities ──
    {"id": "ways-to-set-up-a-business", "level": 3, "skill": "business", "icon": "🏗️", "title": "Ways to set up a business", "slides": [
        "🧍 SOLE PROPRIETOR: just you. Easy to start, but you and the business are legally the same.",
        "🤝 PARTNERSHIP: two or more owners share the work, the profit, and the risk.",
        "🛡️ LLC: a legal company that separates your personal money from the business (limited liability).",
        "📜 Each has different rules for taxes, paperwork, and legal protection.",
        "🧠 Many people start as a sole proprietor, then form an LLC as they grow.",
    ]},
    {"id": "llc-scorp-ccorp", "level": 5, "skill": "business", "icon": "🏛️", "title": "LLC, S-corp, and C-corp", "slides": [
        "🛡️ An LLC gives liability protection and is simple. By default, its profit is taxed on your personal return.",
        "🧾 An S-CORP is a tax choice: take a reasonable salary, then distributions that can avoid some self-employment tax.",
        "🏢 A C-CORP is a separate taxpayer. It can sell stock to many investors, but its profits can be taxed twice.",
        "🚀 Startups raising venture capital are usually C-corps; most small businesses are LLCs.",
        "🧠 The right choice depends on profit, goals, and growth — ask a CPA or attorney.",
    ]},

    # ── Financial freedom & net worth ──
    {"id": "assets-liabilities-net-worth", "level": 3, "skill": "save", "icon": "🧱", "title": "Assets, liabilities, and net worth", "slides": [
        "🏠 An ASSET is something you own that has value: cash, a car, stocks, a business.",
        "💳 A LIABILITY is something you owe: a loan, a credit card balance, a mortgage.",
        "🧮 Your NET WORTH = everything you own − everything you owe.",
        "📈 Growing net worth means buying assets and paying down what you owe over time.",
        "🧠 Wealth isn't how much you earn — it's how much you keep and grow.",
    ]},
    {"id": "financial-freedom", "level": 3, "skill": "save", "icon": "🕊️", "title": "What is financial freedom?", "slides": [
        "🕊️ FINANCIAL FREEDOM means having enough income or savings to cover your needs.",
        "⚖️ It starts with one rule: spend less than you earn, and save the difference.",
        "🌱 Put savings into ASSETS that earn money, so your money starts working for you.",
        "🏖️ When your assets cover your bills, working becomes a choice, not a must.",
        "🧠 It's a long game — small, steady steps over years, not luck.",
    ]},

    # ── Retirement ──
    {"id": "saving-for-retirement", "level": 3, "skill": "invest", "icon": "👵", "title": "Saving for retirement", "slides": [
        "👵 RETIREMENT is when you stop working for pay — but you'll still need money to live.",
        "⏳ The earlier you save, the more COMPOUND growth does the heavy lifting.",
        "🏢 A 401(k) is a retirement account many employers offer, sometimes with a MATCH.",
        "🏦 An IRA is a retirement account you open yourself.",
        "🧠 Starting at 20 instead of 35 can mean far more money by retirement.",
    ]},
    {"id": "retirement-accounts", "level": 4, "skill": "invest", "icon": "🧓", "title": "Retirement accounts explained", "slides": [
        "🏢 401(k): offered by employers. Many MATCH part of what you contribute — that's free money.",
        "🏦 IRA: you open it yourself. A ROTH grows tax-free; a TRADITIONAL one is taxed when you withdraw.",
        "🩺 An HSA (with a high-deductible health plan) can be a powerful long-term, tax-advantaged account too.",
        "🔒 These accounts have tax benefits, but usually a penalty for taking money out early.",
        "🧠 A common order: get the full employer match, then fund a Roth, then invest more.",
    ]},

    # ── Comprehensive risk map ──
    {"id": "risk-in-every-path", "level": 5, "skill": "protect", "icon": "📉", "title": "The risk in every path", "slides": [
        "📉 Every financial path carries risk. Understanding it is how you manage it.",
        "🧑‍💼 A JOB: one income source — a layoff can cut it off. Savings and skills help.",
        "🏪 A BUSINESS: most new ones struggle; you can lose money, and loans may be personally guaranteed.",
        "📈 STOCKS: can fall sharply; stay diversified and invest for the long run.",
        "₿ CRYPTO: extreme swings and scams — risk only what you can lose. And debt multiplies every risk.",
    ]},

    # ── Teen essentials (high school) ──
    {"id": "paying-for-college", "level": 3, "skill": "protect", "icon": "🎓", "title": "Paying for college", "slides": [
        "🎓 College can be paid for with savings, grants, scholarships, work, and loans.",
        "🎁 GRANTS and SCHOLARSHIPS are often free money you don't repay — apply for as many as you can.",
        "📝 The FAFSA (Free Application for Federal Student Aid) unlocks federal grants, work-study, and loans.",
        "💳 Student LOANS must be repaid with interest. Borrow as little as you can, and know what you'll owe.",
        "🧠 Compare the total cost to the income the degree is likely to bring.",
    ]},
    {"id": "building-your-credit", "level": 3, "skill": "credit", "icon": "📈", "title": "Building your credit", "slides": [
        "📈 A CREDIT SCORE is a number that tells lenders how reliably you repay.",
        "🚪 It affects more than loans — apartments, phone plans, insurance, even some jobs can check it.",
        "💳 Build it by using a little credit and paying ON TIME, every single time.",
        "🧮 Keep your balance low compared to your limit, and don't open many accounts at once.",
        "🧠 Start early and be patient — a strong score is built over years, not days.",
    ]},
    {"id": "making-a-budget", "level": 3, "skill": "save", "icon": "📝", "title": "Making a budget", "slides": [
        "📝 A BUDGET is a plan for your money: what comes in, and where it goes.",
        "➕ Start with your income, then list fixed costs (rent, bills) and flexible ones (food, fun).",
        "🎯 A common guide is 50/30/20: needs / wants / saving and paying off debt.",
        "📉 If spending tops income, trim wants or raise income — before debt piles up.",
        "🧠 Review it often. A budget you ignore isn't a plan, just a wish.",
    ]},
    {"id": "banking-basics", "level": 3, "skill": "save", "icon": "🏧", "title": "Checking, savings, and debit", "slides": [
        "🏧 A CHECKING account is for everyday spending; a SAVINGS account is for money you set aside.",
        "💳 A DEBIT card spends your own money; a CREDIT card borrows money that must be repaid.",
        "⚠️ OVERDRAFT is spending more than you have — it can trigger steep fees.",
        "📱 Online banking lets you track every dollar and set up automatic saving.",
        "🧠 Keep a little buffer in checking, and move the rest where it can grow.",
    ]},
    {"id": "how-tax-brackets-work", "level": 4, "skill": "protect", "icon": "🪜", "title": "How tax brackets work", "slides": [
        "🪜 Income tax is TIERED: higher income reaches higher brackets, like steps on a ladder.",
        "🔑 Only the income INSIDE each bracket is taxed at that bracket's rate — not all of your income.",
        "📊 Your MARGINAL rate is the top bracket you reach; your EFFECTIVE rate is the average across it all.",
        "➖ A STANDARD DEDUCTION shields part of your income from tax before the brackets even apply.",
        "🧠 A raise never lowers your take-home pay — only the dollars in the new bracket are taxed more.",
    ]},
]
LESSONS.sort(key=lambda l: l["level"])
