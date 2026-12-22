#!/usr/bin/env python3
"""Generate REVIEW.md: a sheet a finance/CPA reviewer can check item by item.

Run:  python3 review_sheet.py > REVIEW.md

Every challenge and lesson is listed with its correct answer and explanation.
Items whose correctness depends on a law, rate, or limit are flagged, because
those are the ones that must be checked by a professional and re-checked every
year. Pure-math items are marked as recomputed by the test suite.
"""
import content

# Items whose answer depends on a current law, rate, limit, or institution.
# A reviewer should confirm each, and they should be re-checked yearly.
RULE_BASED = {
    "mp1b": "sales tax varies by state",
    "me2b": "payroll deductions (income tax, Social Security, Medicare)",
    "ms2a": "3-6 months emergency fund is a common guideline",
    "ms2b": "50/30/20 is a guideline, not a law",
    "mc2b": "payment history is the top FICO factor",
    "me3a": "W-2 vs 1099 withholding rules",
    "me3b": "freelancers owe income + self-employment tax",
    "ms3a": "FDIC $250k per depositor, per bank, per ownership category; NCUA for credit unions",
    "mc3a": "FICO factor weights (~35/30/15/10/10)",
    "mc3b": "credit utilization guidance (<30%, <10% better)",
    "mc3c": "authorized user / secured card at 18",
    "mc3d": "CARD Act: under-21 needs income or cosigner",
    "mi3c": "custodial Roth IRA needs earned income; annual limit changes",
    "mb3a": "LLC formation order and the EIN-before-bank-account sequence",
    "mb3b": "LLC limited liability",
    "mb3c": "EIN definition",
    "mp3a": "EIN is free at IRS.gov",
    "mp3c": "credit freeze is free by federal law (since 2018), all three bureaus",
    "me4a": "self-employment tax 15.3% (12.4% SS to wage cap + 2.9% Medicare), half deductible",
    "me4b": "quarterly estimated tax if you expect to owe $1,000+; Form 1040-ES",
    "mi4b": "401(k) employer match",
    "mb4a": "single-member LLC taxed as disregarded entity (Schedule C) by default",
    "mb4b": "building business credit; free D-U-N-S number",
    "mb4c": "personal guarantee",
    "mb4d": "PAYDEX score (1-100)",
    "mp4a": "piercing the corporate veil",
    "mp4b": "general liability insurance scope",
    "mp4c": "BOI/FinCEN example: U.S. companies exempt (Aug 2026 final rule). RE-CHECK YEARLY.",
    "me5a": "S-corp election (Form 2553), reasonable salary, distributions",
    "me5b": "when an S-corp election does not make sense",
    "mc5a": "DSCR lenders want ~1.2-1.25",
    "mc5w": "Chapter 7 vs 13; items on credit report up to 10 years",
    "mc4x": "federal student loans rarely dischargeable (undue hardship)",
    "mc2y": "late payments/collections stay ~7 years",
    "mc2x": "credit card grace period (pay in full = $0 interest)",
    "mc3x": "payday loan APR math (~390%)",
    "mc3y": "mortgage amortization",
    "mc3z": "debt-to-income; mortgage lenders often want <36-43%",
    "ms3w": "Fed raises rates to cool inflation",
    "ms4w": "banks create deposits when they lend",
    "mc4w": "avalanche vs snowball",
    "ms5w": "federal government borrows via Treasury securities",
    "ms5x": "bond prices fall when rates rise",
    "mc5x": "inflation erodes fixed-rate debt",
    "ms1w": "fiat money / government backing",
    "ms2w": "bank spread",
    "mfiat2a": "fiat money definition (backed by government/trust, not gold)",
    "mfiat3a": "USD not gold-backed since 1971; 'fiat' meaning",
    "midef3a": "inflationary asset definition (supply can grow)",
    "midef3b": "inflationary vs deflationary classification (fiat vs capped coin)",
    "mbc3a": "blockchain = shared, tamper-resistant distributed ledger",
    "mbc3b": "decentralized = no single controller",
    "mbtc4a": "Bitcoin supply capped near 21 million by code",
    "mbtc4b": "crypto is volatile and not FDIC-insured (risk framing)",
    "mswift4a": "SWIFT = messaging network, 11,000+ banks, 200+ countries; not funds",
    "mswift4b": "cross-border transfers can be slow/costly",
    "mdefl5a": "fixed-supply asset vs inflation (no price guarantee)",
    "mfiatrisk4": "dollar lost >90% purchasing power since 1913; hyperinflation examples",
    "mbtcben4": "Bitcoin fixed-supply benefit (can't be inflated away)",
    "mbcben3": "blockchain benefits (no middleman, tamper-resistant)",
    "mpass3": "active vs passive income definition",
    "mentity3": "sole proprietor vs LLC (legal separation / limited liability)",
    "mroth4": "Roth (taxed now, tax-free later) vs traditional IRA (taxed on withdrawal)",
    "mccorp5": "C-corp can issue stock to many investors; profits can be taxed twice",
    "mjobrisk5": "single-income-source risk (conceptual)",
    "mrisk2": "every path carries risk (conceptual)",
    "mhome4": "PMI on conventional loans with <20% down; cancels around 22% equity (CFPB)",
    "mlife4": "term vs whole life insurance (term usually cheaper)",
    "mbonds4": "stocks vs bonds risk/return relationship",
    "mdebt3": "good vs bad debt is a guideline framing, not a law",
    "mins3": "how insurance pools risk (premium, deductible, claim)",
    "mwill5": "intestacy rules vary by state; will vs trust (legal)",
    "mcapital5": "debt vs equity financing and dilution (conceptual)",
    "mlever5": "leverage magnifies gains and losses (conceptual)",
    "malloc5": "asset allocation drives long-term risk/return (conceptual)",
    "mloss5": "loss aversion / behavioral finance (conceptual)",
    "mcashflow4": "profit vs cash flow (conceptual)",
    "mcollege3": "FAFSA/federal aid; grants & scholarships don't repay (confirm program names)",
    "mbracket4": "marginal vs effective tax; tiered brackets; standard deduction (tax law)",
    "mbuild3": "credit-building: on-time payments, low utilization (guideline)",
}
LESSON_NOTES = {
    "how-banks-work": "FDIC $250k per depositor/bank/ownership category",
    "credit-system": "bureaus, FICO 300-850, AnnualCreditReport.com (free weekly)",
    "the-fed": "Federal Reserve sets short-term rates",
    "when-debt-goes-wrong": "Chapter 7 vs 13; 2008 leverage",
    "getting-out-of-debt": "avalanche/snowball; student loans in bankruptcy",
    "start-an-llc": "LLC steps; EIN free at IRS.gov",
    "where-money-comes-from": "bank lending creates money",
    "fiat-money": "fiat = government/trust-backed, not gold",
    "inflationary-deflationary": "supply growth vs fixed/shrinking supply",
    "blockchain": "distributed, tamper-resistant ledger; decentralized",
    "bitcoin": "capped ~21M; volatile; not insured; risk-forward",
    "sending-money-worldwide": "SWIFT messaging; newer rails faster/cheaper",
    "money-compared": "fiat vs gold vs crypto trade-offs; dollar lost >90% since 1913",
    "ways-to-set-up-a-business": "sole prop / partnership / LLC; confirm liability framing",
    "llc-scorp-ccorp": "LLC default, S-corp election, C-corp double taxation and VC — confirm",
    "saving-for-retirement": "401(k)/IRA basics; employer match; start-early compounding",
    "retirement-accounts": "401(k) match, Roth vs traditional, HSA, early-withdrawal penalty — confirm",
    "risk-in-every-path": "risk of job/business/stocks/crypto; debt multiplies risk",
    "employee-owner-investor": "four earning paths (conceptual)",
    "every-choice-has-risk": "all paths carry risk (conceptual)",
    "assets-liabilities-net-worth": "net worth = assets - liabilities (conceptual)",
    "financial-freedom": "spend less than you earn; assets cover expenses (conceptual)",
    "insurance-basics": "premium/deductible/claim; pooling risk (conceptual)",
    "scams-and-fraud": "common fraud red flags; never share codes/passwords",
    "good-vs-bad-debt": "productive vs consumptive debt framing (guideline)",
    "renting-vs-buying": "equity, down payment, PMI at 20% — confirm (CFPB)",
    "how-a-mortgage-works": "interest/principal, amortization, 15/30yr, fixed vs ARM",
    "stocks-vs-bonds": "risk/return of stocks vs bonds (conceptual)",
    "diversification-and-steady-investing": "index funds, dollar-cost averaging (conceptual)",
    "insurance-you-need": "health/auto/renters/life/disability; term vs whole — confirm",
    "the-economy-and-cycles": "supply/demand, cycles, recession (conceptual)",
    "reading-business-numbers": "income statement, cash flow, balance sheet (conceptual)",
    "negotiating-pay": "salary negotiation, total compensation (conceptual)",
    "scaling-a-company": "hiring, systems, growth stages (conceptual)",
    "raising-capital": "debt vs equity, dilution, angels/VC (conceptual)",
    "asset-allocation": "allocation, time horizon, rebalancing (conceptual)",
    "real-estate-investing": "rental income, leverage, cash flow, illiquidity risk",
    "taxes-for-owners": "deductions, pass-through, estimated taxes — tax law, RE-CHECK",
    "estate-basics": "wills, trusts, probate, beneficiaries — state law varies, confirm",
    "behavioral-finance": "loss aversion, herd/FOMO, overconfidence (conceptual)",
    "paying-for-college": "grants/scholarships vs loans, FAFSA — confirm program names",
    "building-your-credit": "score factors, on-time payment, utilization (guideline)",
    "making-a-budget": "50/30/20 budgeting (guideline, conceptual)",
    "banking-basics": "checking/savings, debit vs credit, overdraft (conceptual)",
    "how-tax-brackets-work": "marginal vs effective, standard deduction — tax law, confirm",
}

VERIFIED = {  # confirmed against a current primary/official source in Dec 2026
    "mp4c": "FinCEN final rule, effective Aug 14 2026 (Federal Register 2026-16576; fincen.gov/boi).",
    "mp3a": "IRS: applying for an EIN online is free (irs.gov).",
    "mp3c": "FTC: free credit freezes nationwide since Sept 21 2018 (consumer.ftc.gov).",
    "ms3a": "FDIC: $250k per depositor, per insured bank, per ownership category (fdic.gov).",
    "me4a": "IRS: SE tax 15.3% = 12.4% SS (to wage base) + 2.9% Medicare; half deductible (irs.gov).",
    "credit-system": "FTC: free weekly reports at AnnualCreditReport.com (consumer.ftc.gov).",
    "how-banks-work": "FDIC coverage wording corrected to 'ownership category'.",
    "mbtc4a": "Bitcoin supply capped ~21M by code (Blockstream, Kraken, Dec 2026).",
    "mswift4a": "SWIFT: 11,000+ institutions, 200+ countries, carries messages not funds (swift.com).",
    "mfiat3a": "USD gold convertibility ended 1971 (Nixon shock).",
    "bitcoin": "Bitcoin ~21M cap, decentralized, volatile, uninsured (Blockstream/Kraken).",
    "sending-money-worldwide": "SWIFT scale and messaging role confirmed (swift.com).",
    "mfiatrisk4": "USD lost ~96-97% purchasing power since 1913 (CPI); Weimar/Zimbabwe/Venezuela hyperinflation (historical).",
    "money-compared": "Dollar purchasing-power loss and hyperinflation examples confirmed (CPI; historical record).",
    "mentity3": "Sole-prop vs LLC limited-liability distinction is standard; no dollar figures stated.",
    "mroth4": "Roth vs traditional IRA tax-timing is standard IRS treatment; no rates or limits stated.",
    "mccorp5": "C-corp stock issuance and double taxation are standard; LLC default pass-through.",
    "mhome4": "PMI required on conventional loans under 20% down, cancels ~22% equity — confirmed (CFPB).",
    "mbracket4": "Marginal-bracket mechanics are standard; a raise never lowers take-home pay. No current-year rates stated.",
    "mcollege3": "FAFSA unlocks federal aid; grants/scholarships are not repaid — standard program framing.",
}


def answer_text(it):
    t = it["type"]
    if t == "mc":
        return it["choices"][it["answer"]]
    if t == "number":
        u = (" " + it["unit"]) if it.get("unit") else ""
        tol = f" (±{it['tolerance']})" if it.get("tolerance") else ""
        return f"{it.get('prefix','')}{it['answer']}{u}{tol}"
    if t == "order":
        return " → ".join(it["steps"])
    if t == "sort":
        return "; ".join(f"{c['text']} = {it['bins'][c['bin']]}" for c in it["cards"])
    if t == "plan":
        return "; ".join(f"{s['label']}: " + max(s["options"], key=lambda o: o["pts"])["text"]
                         for s in it["slots"])
    return "?"


def main():
    items = content.items("money")
    rule = [i for i in items if i["id"] in RULE_BASED]
    math = [i for i in items if i["type"] == "number"]
    out = []
    out.append("# Money Ladder — content review sheet\n")
    out.append("_Auto-generated by `review_sheet.py`. Regenerate after editing content._\n")
    out.append(f"\n**{len(items)} challenges · {len(content.COURSES['money']['lessons'])} lessons · "
               f"{len(rule)} rule/rate/law-dependent · {len(math)} math (recomputed by tests).**\n")
    out.append("\nHow to use this sheet:\n")
    out.append("- A **personal-finance teacher** checks every item for accuracy and grade fit.\n")
    out.append("- A **CPA or small-business attorney** checks the ⚖️ tax / legal / entity items.\n")
    out.append("- Items marked ✅ were confirmed against an official source in Dec 2026 "
               "(see the note); still have a professional re-confirm.\n")
    out.append("- 🔁 items depend on current rules and must be re-checked every year.\n")
    out.append("- Mark each row ☐ OK or ✎ needs change, and send changes back.\n")

    out.append("\n## 1. Rule / rate / law-dependent items (priority review)\n")
    out.append("\n| ✓ | ID | Lvl | Skill | Question | Correct answer | What it claims | Status |\n")
    out.append("|---|----|-----|-------|----------|----------------|----------------|--------|\n")
    for it in sorted(rule, key=lambda i: (i["level"], i["skill"])):
        yearly = "🔁 " if it["id"] in ("mp4c", "mi3c", "me4a") else ""
        verified = "✅ " + VERIFIED[it["id"]] if it["id"] in VERIFIED else ""
        q = it["prompt"].replace("\n", " ").replace("|", "\\|")
        a = answer_text(it).replace("|", "\\|")
        claim = RULE_BASED[it["id"]].replace("|", "\\|")
        out.append(f"| ☐ | `{it['id']}` | {it['level']} | {it['skill']} | {q} | {a} | "
                   f"{yearly}{claim} | {verified} |\n")

    out.append("\n## 2. Lessons (slides)\n")
    for l in content.COURSES["money"]["lessons"]:
        note = LESSON_NOTES.get(l["id"], "")
        v = "  — ✅ " + VERIFIED[l["id"]] if l["id"] in VERIFIED else ""
        out.append(f"\n**{l['icon']} {l['title']}** (level {l['level']}, {l['skill']})"
                   f"{' — ' + note if note else ''}{v}\n")
        for s in l["slides"]:
            out.append(f"- {s}\n")

    out.append("\n## 3. All challenges by level\n")
    for lv in content.LEVELS:
        band = content.COURSES["money"]["level_names"][lv["id"]]
        here = [i for i in items if i["level"] == lv["id"]]
        out.append(f"\n### Level {lv['id']} · {band} · {lv['grades']} ({len(here)} items)\n")
        out.append("\n| ✓ | ID | Skill | Type | Question | Correct answer | Why |\n")
        out.append("|---|----|-------|------|----------|----------------|-----|\n")
        for it in sorted(here, key=lambda i: i["skill"]):
            q = it["prompt"].replace("\n", " ").replace("|", "\\|")
            a = answer_text(it).replace("|", "\\|")
            why = it["why"].replace("\n", " ").replace("|", "\\|")
            flag = " ⚖️" if it["id"] in RULE_BASED else ""
            out.append(f"| ☐ | `{it['id']}`{flag} | {it['skill']} | {it['type']} | {q} | {a} | {why} |\n")

    print("".join(out))


if __name__ == "__main__":
    main()
