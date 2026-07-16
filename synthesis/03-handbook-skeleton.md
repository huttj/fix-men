# The Handbook: Skeleton & Contribution Architecture (v0)

*2026-07-16, main thread, responding to Joshua's reframe: not a framework — a **handbook**. "The care and feeding of the human male," with anatomy-textbook ambitions: name every part, say what it needs, catalog what works, and make the whole thing forkable. Plus his platform question: how do you get the world to contribute? Draft for poking.*

---

## 1. The reframe, taken seriously

An anatomy textbook has three properties worth stealing exactly:

1. **It's organized by system, not by symptom or ideology.** Nobody fights about whether the lymphatic system is "woke." The handbook should describe male psychosocial systems the way Gray's describes tissue — what it is, what it needs, how it fails, how it heals.
2. **It's authored by accretion under a shared standard.** Gray's Anatomy is on its 42nd edition because thousands of contributors worked under one evidentiary convention. The convention IS the product; the content is downstream.
3. **It admits ignorance formally.** Real textbooks say "the function of this structure is not well understood." The handbook's confidence labels aren't a bolt-on — they're the anatomy-textbook move.

This resolves the "framework #101" problem: the field has 100 competing *opinions about men*; it has zero *reference works with an evidentiary standard*. The gap isn't content, it's genre.

## 2. Proposed skeleton

**Part 0 — Epistemic Charter** *(Joshua's "separate project" is actually the kernel — see §4)*
How this handbook knows things. The claim object (statement + confidence + lineage + open challenges), the source-trust rubric (inherit [00-methodology.md](../00-methodology.md)), how to challenge a claim, how a claim's status changes. Written for civilians, not epistemologists.

**Part I — The Organism.** What the male human is, developmentally: the arc from birth through ~25+ with sensitive windows; the variance facts (fatter tails, greater environmental sensitivity — `[well-supported]`, [adjudication M7](../relationships/02-adjudication.md)); puberty/physiology stated honestly (what testosterone does and doesn't do); temperament distributions with overlap emphasized (most sex differences are small; the tails drive the phenomena).

**Part II — The Systems** *(the anatomy chapters — each: what it is, what it needs, normal development, what supplies it today, evidence status)*
1. **Secure base** (attachment; the caregiving environment)
2. **Competence & agency** (structure, progression, earned skill — the verified structure-over-advice asymmetry lives here)
3. **Brotherhood** (peer bonds; Way's descriptive findings; the adolescent erosion; adult maintenance)
4. **Standing** (status, respect, being needed; precarious-manhood dynamics handled honestly — it's replicated, it's potent, and it's dangerous to feed naively)
5. **Meaning & contribution** (purpose, service, the post-breadwinner question)
6. **Embodiment** (physicality, risk, aggression as capacity to be developed rather than suppressed or worshipped)
7. **Repair** (the front-door problem; disclosure-optional routes; means safety — the system with the largest gap between need and supply)

**Part III — Failure Modes** *(pathology chapters, mapped to the [system loops](../systems/01-system-map.md))*
Sealed-wound compounding; substitution ratchet; grievance capture; left-tail collapse; each with observable signs, typical onset windows, and what the evidence says about reversal.

**Part IV — The Tool Catalog** *(the swappable-parts layer)*
Every intervention as a standard card: what it is, theory of change, evidence grade, dosage/duration, failure modes, cost, who it's for, how to run it, how to measure it. Seeded from [what-works.md](../landscape/what-works.md) — BAM-style CBT groups, mentoring, vocational structure, sport-embedded formats, sheds, means safety, men's groups (graded honestly: `[testimony only]`).

**Part V — Implementations ("distros")**
Complete assemblies of tools for a context: a reference implementation (Joshua's eventual structure), then forks — rural, urban, faith-adjacent, secular, school-based, post-divorce, veteran. Forking is encouraged; what a fork must keep to call itself a fork of the handbook: the epistemic charter and the measurement layer (a *certification* model, like trademark-protected open source — anyone can copy the content, only compliant forks get the name).

**Part VI — The Measurement Layer**
Outcome definitions and free instruments (PHQ-9 + externalizing items per Martin et al.; UCLA-3; CMNI-30 subscales; help-seeking attitudes), a minimal pre/post protocol a volunteer can run, privacy rules, and the reporting pipeline. This is the part that makes every fork a data point instead of an opinion.

**Part VII — Contribution Guide** (see §3)

## 3. The contribution architecture (the actual hard problem)

Wikipedia's lesson isn't "openness works" — it's that **aggregation preceded contribution**. Early Wikipedia imported encyclopedias and got contributors by being already-useful. The handbook's cold-start plan should copy that:

**Phase 1 — Seed (already done, mostly).** This research corpus is the seed: hundreds of linked, confidence-tagged claims. Port them into claim objects and the handbook is born non-empty.

**Phase 2 — Harvest (Joshua's scraper-agent idea, with guardrails).** Yes: an agent that continuously finds what men are already reporting — r/malementalhealth, r/AskMenOver30, men's-group Substacks, podcast transcripts, published qualitative studies — and drafts structured extractions into the graph (claim, context, population, what-was-tried, outcome-as-reported, source link, confidence: `[testimony]`). Three guardrails that matter:
- **Provenance without exposure.** Much of this material is vulnerable disclosure. Link and paraphrase; never republish identifying text; treat suicidality content under stricter rules (aggregate only). The handbook's brand is epistemic *and* ethical care — one scraping scandal kills it.
- **Testimony is a tier, not a truth.** Harvested reports enter as T8/T9 objects that can *motivate* claims, never *settle* them. The UI should make the tier visceral.
- **Platform ToS and API realities** (Reddit's API pricing, X's lockdown) — plan on RSS/public-web + explicit partnerships, not gray-area scraping.

**Phase 3 — Outreach (semi-autonomous, human-fronted).** The "we integrated your thing, come look" move is the single best growth mechanic available — people show up for their own name. But make it literally true that "there's a real human here": agent drafts the note + the integration diff; Joshua reviews and sends; volume capped at what he can personally stand behind (5 genuine/day beats 500 botty/day, and the botty version poisons the epistemic-honesty brand permanently). Same mechanic works upward, not just sideways: "we integrated your study, Professor Way — did we characterize it fairly?" is peer review acquired for free, and researchers *answer that email*.

**Phase 4 — Contribution proper.** Two doors, matching two populations:
- **Engineers/researchers:** repo-first. Claims and tool-cards as markdown+YAML objects; PRs as the edit flow; CI that lint-checks the epistemic schema (no claim without lineage, no tool-card without evidence grade). Contribution friction is a feature here — it filters for care.
- **Everyone else:** a web form that files structured experience reports ("what I tried / what happened / how I know") which land as draft objects for review. The men posting in forums today are *already writing these* — the form just adds the schema.

**Governance sketch:** start BDFL (Joshua) + 2-3 named reviewers with declared priors (epistemic honesty applies to the editors too); graduate to a claims-committee model if it grows. License CC-BY-SA for content, open schema; the *name* is the certification lever.

## 4. The epistemology side-project is the kernel, not a sibling

Joshua's "how do you know what you know / communicate confidence and lineage as part of ordinary communication" project and the handbook aren't two projects. The claim-object spec — statement, confidence, lineage, challenges, status-change rules — **is** the epistemology project, instantiated. Build the spec once, in public, as its own small standard (a README, a JSON schema, ten worked examples); the handbook becomes its first large deployment; the measurement toolkit its second. If the spec is good, other domains steal it — which is exactly the "change how people argue" outcome he wants, delivered by artifact instead of exhortation.

## 5. What I'd poke at next (open design questions)

1. **The name.** "Handbook of male psychosocial development" is a genre claim; something plainer ("the care and feeding" register) travels farther without contempt or grandiosity.
2. **The contempt test as CI.** Can we make "addresses men without lecturing" a *reviewable standard* — a style rule with examples — rather than a vibe? If yes, it's enforceable at PR time like any lint.
3. **Anonymous credibility.** Men will contribute honestly only if pseudonymous; the schema needs reputation without identity (per-handle track records).
4. **The first distro.** The reference implementation should probably be the thing Joshua builds *after* the experiential tour — designed on the handbook's own principles, front door first.
5. **Liability line.** The repair chapter walks near clinical territory; the handbook needs a clear "this is not treatment" boundary and crisis-routing baked into every relevant page.
