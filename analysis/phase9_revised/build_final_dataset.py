import pandas as pd

raw = pd.read_csv("data/raw/NFHS/India.csv", low_memory=False)
raw.columns = [c.strip() for c in raw.columns]
raw['State'] = raw['State'].str.strip()

main = pd.read_csv("data/processed/analysis_ready_dataset.csv")

# Pull baseline (NFHS-4, pre-period) covariates: not affected by PM-JAY, capture
# underlying development level that could drive differential trends.
covariate_indicators = {
    "Female population age 6 years and above who ever attended school (%)": "literacy_baseline",
    "Population living in households with electricity (%)": "electricity_baseline",
    "Population below age 15 years (%)": "young_pop_baseline",
}

# Merge on State + DISTRICT (the internal Census-code-embedded identifier), not the
# display District name -- the display name has a known duplicate-labeling bug
# (see Phase 2 notes: Sahibganj/Saraikela-Kharsawan) that DISTRICT does not have.
cov_frames = []
for indicator, newname in covariate_indicators.items():
    sub = raw[raw['Indicator'] == indicator][['State','DISTRICT','NFHS 4']].rename(
        columns={'NFHS 4': newname}
    )
    sub = sub.drop_duplicates(subset=['State','DISTRICT'])
    cov_frames.append(sub.set_index(['State','DISTRICT']))

covariates = pd.concat(cov_frames, axis=1).reset_index()
merged = main.merge(covariates, on=['State','DISTRICT'], how='left')

missing = merged[['literacy_baseline','electricity_baseline','young_pop_baseline']].isna().sum()
print("Missing covariate values:\n", missing)

merged.to_csv("analysis/phase9_revised/final_dataset_with_covariates.csv", index=False)
print("\nSaved. Shape:", merged.shape)
print(merged[['State','Group','literacy_baseline','electricity_baseline','young_pop_baseline']].groupby('Group').mean(numeric_only=True))
