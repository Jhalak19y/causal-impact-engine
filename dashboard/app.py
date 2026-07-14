"""
Causal Impact Engine — Ayushman Bharat (PM-JAY) Dashboard
Plain-language version: tells the story first, hides the statistics behind
an optional "for the technical reader" section.
Run with: streamlit run app.py
"""
import streamlit as st
import pandas as pd
import numpy as np
import plotly.graph_objects as go
from did_utils import OUTCOMES, load_data, run_did, naive_effect, leave_one_out, permutation_test

st.set_page_config(page_title="Did Ayushman Bharat Work?", layout="wide")

data = load_data()

# ---------------- Header ----------------
st.title("🏥 Did India's Free Health Insurance Scheme Actually Work?")
st.markdown(
    "Ayushman Bharat gives free hospital coverage to poor families. Some states got it in "
    "2018. A few states didn't join until 2025-26. That gap lets us check: **did the states "
    "that joined early actually end up better off — or would they have improved anyway?**"
)
with st.expander("📌 A correction worth knowing about (click to read)"):
    st.markdown(
        "An earlier version of this analysis included **Delhi** as one of the 'late joiner' "
        "comparison states. On review, that was a mistake — Delhi is a small, fully urban "
        "city, while every state with the scheme is large, mostly rural, and much poorer. "
        "Comparing them isn't a fair test. **This version removes Delhi and compares only "
        "against Odisha and West Bengal**, which are actually similar in kind to the states "
        "that got the scheme. Catching and fixing this kind of comparison error is exactly "
        "the sort of thing worth checking for in any real analysis."
    )
st.markdown("---")

# ---------------- Sidebar (simplified) ----------------
st.sidebar.header("What do you want to check?")
outcome_label = st.sidebar.selectbox(
    "Pick a health measure:",
    list(OUTCOMES.keys()),
    help="Choose which outcome to explore below."
)
col_pre, col_post, unit = OUTCOMES[outcome_label]

st.sidebar.markdown("---")
st.sidebar.markdown(
    "**In plain terms:**\n\n"
    "- 🟦 **States that joined in 2018** = 572 districts, ~33 states\n"
    "- ⬜ **States that joined very late (2025-26)** = 50 districts, in Odisha & West Bengal only\n\n"
    "We use the late-joiners as a stand-in for *'what would have happened without the scheme.'* "
    "(Delhi was excluded — see the note above the charts.)"
)
st.sidebar.markdown(
    "⚠️ **Important:** with only 2 comparison states, even a well-designed check like this "
    "one can't reach a fully confident answer. That limitation is explained in Step 3 below."
)

# ---------------- Step 1: The simple look ----------------
st.header("Step 1: The Simple Comparison")
st.write(
    "Here's the obvious thing to check first — did the numbers go up more in states "
    "that had the scheme, compared to states that didn't?"
)

summary = data.groupby("Group")[[col_pre, col_post]].mean()
naive_est, _ = naive_effect(data, col_pre, col_post)

c1, c2 = st.columns([1.3, 1])
with c1:
    fig = go.Figure()
    fig.add_trace(go.Bar(name="Before (2015-16)", x=summary.index, y=summary[col_pre], marker_color="#cbd5e1"))
    fig.add_trace(go.Bar(name="After (2019-21)", x=summary.index, y=summary[col_post], marker_color="#2563eb"))
    fig.update_layout(barmode="group", title=f"{outcome_label}", height=380,
                       legend=dict(orientation="h", yanchor="bottom", y=1.02))
    st.plotly_chart(fig, use_container_width=True)

with c2:
    st.markdown("#### The quick takeaway")
    direction = "went up more" if naive_est > 0 else "went up less (or dropped more)"
    st.markdown(
        f"In states **with** the scheme, this measure **{direction}** compared to states "
        f"**without** it, by about **{abs(naive_est):.1f} {unit}**."
    )
    st.warning(
        "⚠️ **But this simple comparison can be misleading.** These two groups of states "
        "weren't identical to begin with — some already had their own health programs, "
        "different starting conditions, etc. So this number alone doesn't prove the scheme "
        "caused anything. Keep reading."
    )

st.markdown("---")

# ---------------- Step 2: The fair comparison ----------------
st.header("Step 2: A Fairer Comparison")
st.write(
    "This time, we account for the fact that the two groups of states didn't start out equal. "
    "Instead of just looking at the raw numbers, we ask: **'beyond what was already different "
    "between these states, how much extra change can we actually pin on the scheme?'**"
)

did_result = run_did(data, col_pre, col_post)
sig = did_result["pval"] < 0.05

c1, c2 = st.columns([1, 1.3])
with c1:
    st.markdown("#### Our best estimate")
    st.markdown(
        f"<h1 style='color:#2563eb;'>{did_result['coef']:+.1f} {unit}</h1>",
        unsafe_allow_html=True
    )
    if sig:
        st.markdown("✅ **This looks like a real effect** — not just random noise.")
    else:
        st.markdown(
            "🤷 **We can't confidently say this is a real effect.** It's small enough "
            "that it could easily just be random variation between states, not something "
            "the scheme actually caused."
        )

with c2:
    st.markdown("#### Why we can't always be sure")
    st.markdown(
        f"Our estimate could realistically be anywhere from **{did_result['ci_low']:.1f}** "
        f"to **{did_result['ci_high']:.1f} {unit}**. That's a wide range — which happens "
        "because we only have 2 states to compare against. Think of it like trying to judge "
        "if a coin is unfair after flipping it only a few times — you need a decent number "
        "of flips (or in our case, states) before you can trust the pattern."
    )

st.markdown("---")

# ---------------- Step 3: Did it hold up? ----------------
st.header("Step 3: Does This Result Actually Hold Up?")
st.write(
    "Before trusting any result, it's worth trying to break it. If a finding disappears the "
    "moment you tweak the comparison slightly, it probably wasn't real to begin with. "
    "Here's what happened when we tested this one."
)

check1, check2 = st.columns(2)

with check1:
    st.markdown("#### Test A: What if we only had one comparison state?")
    st.write(
        "We only have 2 'no scheme' states to compare against (Odisha and West Bengal). "
        "This checks what happens to the result if we relied on just one of them at a time — "
        "an extreme but informative test of how shaky the finding is."
    )
    loo_df = leave_one_out(data, col_pre, col_post)
    stays_significant = (loo_df["pval"] < 0.05).sum()
    total = len(loo_df)
    if stays_significant == total:
        st.markdown(f"✅ **The result holds up in all {total} versions we tried.**")
    else:
        st.markdown(
            f"⚠️ **The result only held up in {stays_significant} out of {total} versions.** "
            "With just 2 comparison states, this test is inherently fragile — losing even one "
            "of them removes half the comparison group."
        )
    with st.expander("See the numbers"):
        display_df = loo_df[["scenario", "coef", "pval"]].rename(
            columns={"scenario": "Version", "coef": "Estimate", "pval": "How likely by chance"}
        )
        st.dataframe(display_df.style.format({"Estimate": "{:.2f}", "How likely by chance": "{:.3f}"}),
                     use_container_width=True)

with check2:
    st.markdown("#### Test B: Could this be pure chance?")
    st.write("We randomly shuffled which states count as 'had the scheme' 300 times, and checked how often chance alone produces a result this big.")
    with st.spinner("Running the shuffle test..."):
        real, placebo_coefs, perm_pval = permutation_test(data, col_pre, col_post, n_permutations=300)
    pct = perm_pval * 100
    if perm_pval < 0.05:
        st.markdown(f"✅ **Only {pct:.0f}% of random shuffles produced a result this big — unlikely to be chance.**")
    else:
        st.markdown(
            f"⚠️ **{pct:.0f}% of random shuffles produced a result this big.** "
            "That's too common to be confident this is a real effect and not luck."
        )
    with st.expander("See the chart"):
        fig3 = go.Figure()
        fig3.add_trace(go.Histogram(x=placebo_coefs, nbinsx=30, marker_color="#cbd5e1", name="Random shuffles"))
        fig3.add_vline(x=real["coef"], line_color="#dc2626", line_width=3,
                       annotation_text="Our actual result")
        fig3.update_layout(height=320, xaxis_title=f"Result if states were randomly shuffled ({unit})",
                            yaxis_title="How often")
        st.plotly_chart(fig3, use_container_width=True)

st.markdown("---")

# ---------------- Bottom line ----------------
st.header("🎯 Bottom Line")
both_pass = (stays_significant == total) and (perm_pval < 0.05) and sig
if both_pass:
    st.success(
        f"For **{outcome_label}**, the evidence holds up well across every check. "
        "This is a genuinely solid, reliable finding."
    )
else:
    st.info(
        f"For **{outcome_label}**, we don't have strong, reliable evidence that the scheme "
        "caused a real change. This isn't the same as saying 'the scheme doesn't work' — it "
        "means **with the data available, we can't confidently tell either way.** That's a "
        "more honest answer than pretending we're sure."
    )

with st.expander("📊 For the technical reader: full statistical details"):
    st.markdown(f"""
    - **Method:** Difference-in-Differences regression, standard errors clustered by state
    - **DiD coefficient:** {did_result['coef']:.4f}
    - **Standard error:** {did_result['se']:.4f}
    - **95% Confidence Interval:** [{did_result['ci_low']:.4f}, {did_result['ci_high']:.4f}]
    - **p-value (clustered OLS):** {did_result['pval']:.4f}
    - **Permutation test p-value:** {perm_pval:.4f}
    - **Sample:** {data[data['Group']=='Treatment'].shape[0]} treatment districts, {data[data['Group']=='Control'].shape[0]} control districts
    - **Leave-one-out results:**
    """)
    st.dataframe(loo_df[["scenario", "coef", "se", "pval", "ci_low", "ci_high"]], use_container_width=True)

st.caption(
    "Data: National Family Health Survey rounds 4 (2015-16) & 5 (2019-21). "
    "Built as a portfolio project demonstrating causal inference methodology — not an "
    "official government evaluation."
)
