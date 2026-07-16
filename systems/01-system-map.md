# The System: Loops, Stocks, and Leverage

*Written 2026-07-15 ~04:30 by the main thread, building on `../relationships/02-adjudication.md`. This is the most inferential layer of the project — systems claims can't be verified the way facts can. Each loop is tagged with the models it formalizes and a confidence rating on whether the loop, as a loop, is actually operating (evidence for each individual link lives in the adjudication and facts files).*

## The stocks that matter

Systems run on stocks (accumulations), not events. The five that organize this system:

1. **S1: Formed men** — men with stable competence, relational capacity, and prosocial identity; the population that supplies fathers, mentors, teachers, and models. Slow-moving, generational.
2. **S2: Formation capacity** — institutional throughput that converts boys into formed men (families, schools-that-fit, apprenticeships, mentoring, formation-shaped groups). Largely dismantled 1950-2000 (facts/formation-institutions-history.md, pending).
3. **S3: Male repair capacity** — channels through which damaged men actually heal (therapy-that-fits, disclosure alternatives, friendships, communities). Small and, per verification, systematically under-built (V6; facts/repair-channels.md, pending).
4. **S4: Script legitimacy** — the cultural stock of confident, prosocial answers to "what is a good man for?" Depleted by (justified) demolition of the old script without replacement (M5).
5. **S5: Grievance capital** — accumulated felt blame + real unaddressed facts, harvestable by attention merchants. Growing (facts/attitudes-politics.md).

The core systemic insight from the evidence: **S1 depletion is self-reinforcing across generations** — every stock above except S5 is replenished BY formed men, and S5 grows in their absence.

## The loops

```mermaid
flowchart TD
    subgraph R1 ["R1: Left-tail ratchet (generational)"]
        A[Family instability<br/>& father absence] -->|boys hit harder M7| B[Boys' left-tail collapse:<br/>school failure, NEET]
        B --> C[Unmarriageable,<br/>unemployed men]
        C -->|fewer stable fathers| A
    end

    subgraph R2 ["R2: Grievance loop (fast, cultural)"]
        D[Felt blame among<br/>young men] --> E[Manosphere consumption]
        E -->|radicalized minority<br/>visible misogyny| F[Institutional wariness;<br/>deficit-framed responses]
        F -->|no affirmative script,<br/>more critique| D
    end

    subgraph R3 ["R3: Substitution ratchet (individual)"]
        G[Real-world practice deficit:<br/>social, romantic, vocational] --> H[Real world grows<br/>more aversive]
        H --> I[Retreat to superstimuli:<br/>games, porn, betting, feeds]
        I --> G
    end

    subgraph R4 ["R4: Sealed-wound compounding (individual, slow)"]
        J[Male distress] -->|self-reliance norms,<br/>illegible symptoms| K[No disclosure,<br/>no help sought]
        K --> L[Damage compounds:<br/>substances, rage, withdrawal]
        L -->|identity hardens<br/>around self-reliance| J
    end

    C -.->|visible male failure<br/>lowers boys' aspiration| B
    B -.->|feeds| D
    L -.->|behavioral distress feeds<br/>cultural contempt| F
    I -.->|monetized attention funds<br/>grievance media| E
```

*(Mermaid renders in Obsidian. Dotted lines are cross-loop couplings.)*

### R1 — The left-tail ratchet `[well-supported links, plausible as loop]`
Formalizes M1×M7. Family instability damages boys more than girls (Autor, V18); damaged boys become men who are less marriageable and less employable (facts/work-economics.md, facts/family-fatherhood-dating.md); those men father the next generation's instability — or don't father at all, which drains S1 either way. **Period: ~25 years/cycle; it has run ~2.5 cycles since 1960.** Class-concentrated: this is the bottom-tercile catastrophe. The Chetty neighborhood finding (father presence in the *neighborhood* matters) suggests the loop runs on S1 as a commons, not just on individual households — which is why individual-household policy keeps underperforming against it.

### R2 — The grievance loop `[well-supported links, well-supported as loop]`
Formalizes M5. The best-evidenced *fast* loop: felt blame verified rising; funnel verified supply-pushed (DCU); radicalization verified minority-but-visible; institutional deficit-framing verified (org landscape: nearly all programming is "stop-bad-masculinity"-shaped, and even flagship funding arrives scoped under women's initiatives). Each pass tightens both ends: boys get better-produced grievance content; institutions get better reasons to distrust masculinity programming. **Period: months to years. Currently accelerating (Jan 2026 manosphere-Groyper consolidation).**

### R3 — The substitution ratchet `[plausible]`
Formalizes M6. The economic evidence (hours, betting harms) verifies the *inputs*; the ratchet dynamic itself — practice deficit → aversion → deeper retreat — is inferred from mechanism, not measured longitudinally (the tech file's flagged gap: no study links substitution directly to formation outcomes). Japan's decades-earlier withdrawal shows the ratchet can run on other fuels (labor-market hopelessness), with tech as accelerant rather than igniter.

### R4 — Sealed-wound compounding `[plausible; the links are individually verified]`
Formalizes M3-restated × M8. Treatment gap verified (V6); self-reliance norm damage verified (Wong); distress-illegibility plausible (masked-depression literature, pending in facts/repair-channels.md); the compounding dynamic inferred from divorce/suicide asymmetry and midlife male suicide peak. **This is the loop that operates across ALL classes** — it's why the malaise isn't only a left-tail story.

### R5 — The political meta-loop `[plausible, fast-moving]`
Not drawn above; wraps the whole map. Male drift right + female drift left (synchronized globally, facts/cross-national.md) → men's issues become right-coded → mainstream institutions avoid them (to stay uncontaminated) → the only suppliers of "men's issues" content are reactionaries → more drift. **This loop is why the system resists repair: it poisons the well for every legitimate entrant.** Norway's Mannsutvalget and Reeves/AIBM are attempts to break it by occupying the space from the center; the UK's rejection of a minister-for-men shows the loop's strength.

## Why the system is stable (and what would actually destabilize it)

The current state persists not because anyone wants it but because:
- **No constituency:** the left reads "men's programs" as reactionary; the right reads them as therapeutic-culture nonsense; men themselves are norm-blocked from asking (R4) — the demand is real but *politically unexpressed* except through R2, which discredits it.
- **Evidence vacuum:** the orgs that care don't measure (mythopoetic: zero evaluations in 40 years); the funders who measure don't care (men's programming is instrumentally framed). So the system can't learn.
- **Commons problem:** S1 (formed men) is a commons no one owns. Fathers, male teachers (% falling), mentors, coaches — every institution consumes formed-male attention; none is charged with producing it.

## Leverage points (Meadows-ordered, weakest to strongest)

**L12-L9, parameters/flows** `[actionable now, evidence-backed]`
- Fund the intervention types with verified male effects: vocational/structured pathways (Career Academies), high-dosage mentoring (BBBS/BAM with attenuation eyes-open), means restriction for suicide. Real but incremental.

**L8-L6, loop gains & information flows** `[the underpriced middle]`
- **Break R2's supply funnel:** the DCU finding makes platform recommendation design a named, measurable target — the loop's gain is partly a *parameter inside three companies' ranking systems*.
- **Make male distress legible (information flow):** male-phenotype depression screening (Martin et al.; Gotland precedent), sex-disaggregated reporting on help-seeking, measurement standards that stop laundering mode-confounded stats. Cheap, high leverage, nobody's job right now.
- **Instrument the field:** minimal evaluation standards attached to any men's-program funding. The field cannot learn without this.

**L5-L4, rules & self-organization** `[the design frontier]`
- **An intervention-design standard for men** (the verified asymmetry): structure over advice, earned progression, embodied/side-by-side formats, brotherhood units, adult-male attention dosage. Publishable as a design language that any org (school, church, gym, app) can implement — self-organization beats central programs for a commons problem.
- **Charge someone with producing S1:** an institutional owner for male formation (the way public health owns disease). Norway's commission is the first governmental prototype.

**L3-L1, goals & paradigms** `[slowest, largest]`
- **Replace the deficit goal with a development goal:** every mainstream actor currently aims at "less bad masculinity." The evidence (Wong: norms are separable; demand-side: boys want address-without-contempt) supports aiming at "more good men" — formation, not correction. This is Joshua's "humanist gap," and the org landscape confirms the slot is empty.
- **The script itself (paradigm):** a confident, prosocial, non-reactionary answer to "what are men for?" that doesn't require believing anything false. The system's deepest missing piece. No evidence base exists because no one has built one at scale — the manosphere's 79% reach is the size of the unserved market.

## Falsifiable predictions this map makes

1. Programs redesigned to the male-effective template (structure/vocation/embodiment) should show sex-interaction effects in RCTs within a decade — if they don't, the design-asymmetry finding was overfit (kills L5).
2. If platform recommendation changes measurably reduce manosphere funnel exposure and youth attitudes don't shift within ~3 years, R2's supply-push weight is overstated (demand-pull dominates).
3. If male-phenotype depression screening scales and the measured male depression gap doesn't close, the illegibility hypothesis (R4's information link) is wrong.
4. Norway: if a maximal-welfare state now *also* deploys formation-focused policy (post-Mannsutvalget) and the boy left-tail doesn't move in 10-15 years, M7's "scaffolding" framing needs revision toward harder biological constraint.
5. If S1 depletion is real, regions with denser formed-male presence (measurable: two-parent density, male teacher share, coach/mentor density) should show boy-outcome resilience to equal economic shocks. Chetty-style data can test this NOW — the cleanest near-term test in the whole project.
   **→ TESTED 2026-07-16, NOT CONFIRMED.** We ran it ([full analysis](density-test/ANALYSIS.md)): boy-girl gaps in income rank and incarceration × ADH China-shock exposure × 1990 two-parent share, 722 CZs. The buffering interaction is null in all four primary cells, and the only statistically real pattern (excluding the South) is *sign-flipped against* the hypothesis. Chetty's main effect replicates (pipeline sanity check passed). Scope limits: ecological, one shock type, two-parent share as the only density proxy (male teachers/coaches untested — no national data). The S1-commons framing keeps its other evidence (father-presence correlations), but its shock-buffering version moves from "prediction" to "tested and not confirmed" — and loops R1's mechanism should be read accordingly: the evidence supports *level* effects of family structure on boys, not *shock-interaction* effects.
