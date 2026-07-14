# Causal Impact Engine 🏥
### Did Ayushman Bharat (PM-JAY) Actually Work? A Causal Inference Case Study

Most data projects find correlations. This one is built to answer a harder
question: **did a real government policy cause a measurable effect, or would
the same outcome have happened anyway?**

Using a district-level Difference-in-Differences design on India's National
Family Health Survey data, this project evaluates the causal impact of
Ayushman Bharat (PM-JAY) — India's flagship health insurance scheme — on
maternal healthcare access, insurance coverage, and out-of-pocket medical costs.

**[Live dashboard →](#running-the-dashboard)** | **[Policy brief →](policy_brief.md)** | **[Final analysis (read this first) →](analysis/phase9_revised/FINAL_ANALYSIS.md)**

> ⚠️ **Note on project history:** this project went through an external
> methodology review after the initial version (Phases 0-8). That review found
> real design flaws — most importantly, that Delhi should never have been used
> as a comparison state. [`analysis/phase9_revised/FINAL_ANALYSIS.md`](analysis/phase9_revised/FINAL_ANALYSIS.md)
> is the corrected, authoritative version. The earlier phase folders are kept
> for transparency, not because they're wrong to look at, but because showing
> the correction process is itself part of the point of this project.

---

## The Headline Finding

> Using a district-level Difference-in-Differences design — corrected to
> exclude Delhi as an invalid comparison state, and with baseline covariates
> added — this analysis still finds **no outcome that is robustly, reliably
> distinguishable from chance.** Institutional births and out-of-pocket
> expenditure are non-significant under every specification tested. Health
> insurance coverage shows a large, consistent point estimate (+15 to +18
> points) — but it fails a permutation test even after the correction. The
> real constraint isn't methodology, it's data: **with only 2-3 valid control
> states available, no specification can produce a statistically reliable
> causal estimate.** A synthetic control approach or individual-level
> microdata would be needed to do better.

This is deliberately not a "the policy worked!" project. It's a project about
**testing whether a promising-looking result actually holds up** — and reporting
honestly when it doesn't. That process (find a result → try to break it →
report what survives) is the core of real applied causal inference work.

## Why This Project Exists
Most fresher/entry-level portfolios show predictive models (classification,
regression, clustering). Few show **causal inference** — the skillset that
separates "can build a model" from "can be trusted to inform a real decision."
This project was built specifically to demonstrate that gap being closed.

## Methodology at a Glance

| Step | What Happened |
|---|---|
| **Design** | Difference-in-Differences, exploiting India's staggered PM-JAY rollout (2018 launch vs. Odisha/Delhi/West Bengal joining 2025-2026) |
| **Data** | NFHS-4 (2015-16) & NFHS-5 (2019-21), 642 districts, 3 outcome variables |
| **Naive check** | Ran the "obvious" before/after comparison first — showed contradictory, misleading results |
| **Causal estimate** | OLS regression with interaction term, standard errors clustered by state |
| **Robustness** | Placebo outcome test, leave-one-control-state-out, 1000-iteration permutation test |
| **Result** | One promising finding did not survive stress-testing — reported honestly rather than hidden |

## Project Structure
```
causal-impact-engine/
├── research/           Phase 0 — rollout timeline & research design
├── data/                Phase 1-2 — data acquisition, cleaning, lookup tables
├── analysis/
│   ├── phase3/          Naive (misleading) analysis
│   ├── phase4/          Difference-in-Differences regression
│   └── phase5/          Robustness checks (the key phase — read this one)
├── dashboard/           Phase 6 — interactive Streamlit app
├── policy_brief.md      Phase 7 — one-page decision-maker summary
└── README.md            You are here
```

Each phase folder has its own summary `.md` file walking through what was done
and why — written to be read in order, like a lab notebook.

## Running the Dashboard
```bash
cd dashboard
pip install -r requirements.txt
streamlit run app.py
```
Pick any of the 3 outcomes and the dashboard live-computes the naive estimate,
the DiD estimate, and both robustness checks for that outcome — not just the
one manually checked in the written report.

## Tech Stack
Python · pandas · statsmodels (clustered-SE OLS) · Streamlit · Plotly · matplotlib

## Key Data Caveat (stated upfront, not buried)
The control states (Odisha, West Bengal) ran their own state health insurance
schemes throughout the comparison period. This analysis measures PM-JAY's
effect **relative to those alternatives**, not relative to having no coverage
at all. This is discussed fully in [`research/phase0_research_notes.md`](research/phase0_research_notes.md).

## Author
Jhalak — BCA graduate (Data Analytics & AI/ML), The NorthCap University.
[LinkedIn] · [GitHub]

---
*This is a self-directed learning project using public data. It is not an
official government evaluation of Ayushman Bharat.*
