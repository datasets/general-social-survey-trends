# Fact check: general-social-survey-trends

Claims to check: the README lede, "What stands out" and caveats, the `description` and the two `views` against `data/*.csv`.

Recompute from the source: download GSS_stata.zip (URL and SHA-256 in `archive/sources.json`), unzip `gss7224_r3a.dta`, then `python3 scripts/extract.py gss7224_r3a.dta gss-subset.csv labels.json && python3 scripts/build.py gss-subset.csv labels.json` (needs `pip install pyreadstat==1.2.7`); `git diff --stat data/` should be empty.

Independent cross-check: the GSS Data Explorer (https://gssdataexplorer.norc.org/, default weight WTSSPS) trend for TRUST, HAPPY, GRASS, CONPRESS should give the same shares to rounding.

Claims not in the data: the NORC methodology statement (GSS 2024 What's New R3a), the weight recommendation (GSS 2024 Codebook R3a, weights appendix), the guidance on experimental web versions (codebook, Volunteered Responses), the terms page (URLs in `archive/sources.json`).
