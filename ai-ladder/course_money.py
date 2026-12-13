"""Course: Money & Business — real financial literacy, kindergarten to business owner.

Most states now require a high-school personal-finance class, but those cover
budgets and credit cards. This course goes further, into what people usually
learn the hard way: how credit and leverage really work, how to form an LLC,
get an EIN, separate business money, build business credit, and stay legal.

Education, not legal, tax, or financial advice. Laws and limits change and
vary by state; challenges that depend on current rules say so and point to the
official source.
"""
from challenges import begin, mc, number, order, prompt_builder, sort

ID = "money"
NAME = "Money & Business"
ICON = "💰"
BLURB = "Earning, saving, credit, investing, and starting a real business — the money skills school skips."
LEVEL_NAMES = ["Saver", "Earner", "Planner", "Builder", "Founder", "Owner"]

SKILLS = [
    {"id": "earn", "name": "Earning & Income", "icon": "💵",
     "blurb": "Jobs, pay, side hustles, and what actually lands in your pocket."},
    {"id": "save", "name": "Saving & Budgeting", "icon": "🏦",
     "blurb": "Budgets, banks, emergency funds, and managing cash."},
    {"id": "credit", "name": "Credit & Leverage", "icon": "💳",
     "blurb": "Credit scores, interest, borrowing wisely, and using leverage without getting crushed."},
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
   "A bank pays you a little extra money for keeping your money there 🏦. What is that extra money called?",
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
mc("me1b", 1, "earn", 1, "Why do doctors usually earn more money than babysitters?",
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
prompt_builder("mb5b", 5, "business", 3,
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
