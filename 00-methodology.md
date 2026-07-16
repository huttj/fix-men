# Methodology & Epistemic Hygiene

The goal is not just to collect claims but to know *how we know them*. Every fact in this workspace should carry enough lineage that a skeptic could audit it.

## Source-trust rubric

Graded roughly by how much machinery stands between reality and the claim, and whose incentives shape that machinery. Higher tier ≠ always right; it means *fewer unaudited assumptions*.

| Tier | Type | Examples | Typical failure modes |
|------|------|----------|----------------------|
| T1 | Official statistics / registries | BLS, NCES, CDC WONDER, Census, OECD, WHO | Definition changes over time; undercounting marginal populations; category design (what gets measured at all) |
| T2 | Peer-reviewed meta-analyses & systematic reviews | Cochrane, Psych Bulletin meta-analyses | Garbage-in; publication bias; heterogeneity papered over |
| T3 | Single peer-reviewed studies | Journal articles | Replication crisis (esp. social psych); small N; WEIRD samples; researcher degrees of freedom |
| T4 | High-quality survey research | Pew, GSS, Gallup, Add Health, Understanding America Study | Self-report; social desirability; declining response rates (now often <10%); mode effects |
| T5 | Think tanks & issue institutes | Brookings, AIBM, Equimundo, IFS | Mission-shaped emphasis; advocacy gravity (they exist to make you care about their issue) |
| T6 | Quality journalism | NYT, Atlantic, FT, Economist | Narrative pressure; anecdote-led; "trend piece" inflation from thin data |
| T7 | Books (trade nonfiction) | Reeves, hooks, Bly | Author thesis-drive; cherry-picking; no peer review; but often synthesize T1–T3 usefully |
| T8 | Clinical/experiential testimony | Therapists' accounts, program founders, memoir | N=1 to N=hundreds, unblinded, selection effects (who shows up to therapy/groups); rich in mechanism-hypotheses, weak for prevalence |
| T9 | Commentary / social media / manosphere content | Podcasts, X threads | Treated as *primary data about beliefs and demand*, never as evidence about the world it describes |

## Standing biases to reason about

- **Advocacy gravity**: Nearly everyone publishing on "men in crisis" has a stake — men's orgs need the crisis to be real; some feminist framings need it to be overstated or self-inflicted; manosphere media monetizes grievance. Correct by triangulating across camps and going to T1 data.
- **Self-report on inner life**: Male emotional experience measured by asking men — but a core hypothesis (normative alexithymia, socialized disclosure suppression) predicts men *under-report distress*. This is a measurement problem entangled with the phenomenon itself. Flag wherever it matters.
- **Suicide/overdose coding**: Cause-of-death data depends on coroner practices, which vary by state/era; some "accidents" are misclassified suicides. Trends more trustworthy than levels.
- **Cohort vs. period vs. age effects**: "Men today are lonelier" could be aging populations, a generational shift, or an era effect. Note which whenever possible.
- **Composition effects**: "Male median wage stagnated" can hide changes in who is working. Watch denominators.
- **Replication status**: Social-psych findings from 1990–2015 get an automatic haircut unless replicated or meta-analyzed.
- **WEIRD sampling**: Most psych research is Western, educated samples. Cross-national T1 data is the antidote where it exists.
- **Trend-piece laundering**: A T6 article citing a T5 report citing a T4 survey often loses the caveats at each hop. Cite the deepest layer reachable.

## Claim hygiene

- Load-bearing claims (ones a conclusion rests on) get **two independent sources** or an explicit `[UNVERIFIED]` flag.
- Distinguish **levels** (X% of men...) from **trends** (rising/falling) from **gaps** (vs. women) — they have different evidentiary bases and different rhetorical uses.
- Causal language ("drives", "because") only in `relationships/` and `systems/`, and always with a confidence tag: `[speculative]`, `[plausible]`, `[well-supported]`.
- Dates matter: note the data year, not just the publication year.

## Linking standard

Every factual claim carries an inline markdown link to its source page, placed immediately next to the claim — not just a Sources section at the bottom. Where the supporting passage exists verbatim on a fetchable page, use a **text-fragment deep link** so the browser scrolls to and highlights it:

```
[CDC WONDER](https://example.com/page#:~:text=exact%20phrase%20from%20the%20page)
```

Rules:
- The fragment text must be copied *exactly* from the live page (URL-encoded; commas as `%2C`, dashes often need care). Keep fragments short (4-10 words) and unique on the page.
- Text fragments render in Chrome/Edge/Safari 16.1+; they degrade gracefully (the link still opens the page) elsewhere.
- Never fabricate a URL. If the source can't be fetched to confirm, link the best landing page and tag `[LINK UNCONFIRMED]`.
- PDFs can't take text fragments; link the PDF and give a page number in the citation.
- A link that doesn't actually support the adjacent claim is worse than no link — checking this is part of adding it.

## Division of labor

Research is farmed out to subagents (Sonnet for research/synthesis, Haiku for extraction) with instructions to cite and note lineage. Their outputs land as files here; the main thread verifies load-bearing claims in later passes, since subagent citations can themselves be wrong (models confabulate URLs and numbers — treat unchecked agent output as T6-at-best until verified).
