# Provenance

Source: NORC at the University of Chicago, General Social Survey 1972-2024 cumulative data file, Release 3a, downloaded 2026-12-12 as `GSS_stata.zip` from https://gss.norc.org/content/dam/gss/get-the-data/documents/stata/GSS_stata.zip (no key or login; 47,562,980 bytes, SHA-256 in `sources.json`; HTTP Last-Modified 14 July 2026). The zip holds `gss7224_r3a.dta` (75,699 respondents, 6,943 variables), the codebook and release notes.

The microdata are not stored in this repository (600 MB, and NORC distributes them itself). `scripts/extract.py` (Python, pyreadstat 1.2.7, `encoding="latin1"` because some value labels are not UTF-8) reads `year`, `wtssps` and the 22 question variables and writes a small CSV extract; `scripts/build.py` turns the extract into the three tables:

```sh
python3 scripts/extract.py gss7224_r3a.dta gss-subset.csv labels.json
python3 scripts/build.py gss-subset.csv labels.json
```

Method: for each question and year, the weighted share of each answer among respondents who gave one of the question's substantive answers. Stata extended missing codes (don't know, iap/not asked, no answer, refused, skipped on web, not available) are left out of the denominator. Weight `WTSSPS`: the GSS 2024 codebook says "WTSSPS is the recommended weight for analysis conducted from 1972-2024 and is now the default weight for the GSS Data Explorer" (NORC recommends `WTSSNRPS` where available, 2004-2024; `WTSSPS` is used here throughout so every year is weighted the same way). The TRUST, FAIR, HELPFUL and GRASS series are cut at 2018: from 2021 the original variables hold only in-person and phone answers, web answers being in experimental -V/-NV versions that NORC says the standard weights do not fit. Checks in the build: the answers to each question in each year add to 100% within rounding; keys are unique; 1972 and 2024 are present.

Only checksums and URLs are kept here, not copies of NORC's web pages or documentation (NORC's website content is under its copyright). The NORC statement on the 2021-2024 methodology is in "GSS 2024 What's New, Release 3a" (https://gss.norc.org/content/dam/gss/get-documentation/pdf/other/GSS%202024%20-%20Whats%20New%20R3a.pdf); the guidance on the experimental web versions of TRUST, FAIR, HELPFUL and GRASS, which is why those series stop in 2018, is in the codebook section "Volunteered Responses" (printed page 29). Terms: https://gss.norc.org/us/en/gss/terms-and-conditions.html (checked 2026-12-12).
