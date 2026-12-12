Confidence in the institutions that run America has collapsed: in 2024, 8% of Americans had a great deal of confidence in the press and 6% in Congress, against about a quarter in 1973. Trust in other people fell too, from 47% saying most people can be trusted in 1972 to 34% in 2018. Over the same years Americans became more liberal on personal life: the share calling same-sex relations "not wrong at all" rose from 12% to 56%, and the share with no religion from 5.5% to 26%. This dataset gives the yearly answers to 22 questions the General Social Survey (GSS) has asked since the 1970s, weighted to represent American adults, for every survey year from 1972 to 2024.

## What stands out

- **Confidence in institutions has fallen across the board.** The share with "a great deal" of confidence fell from 23% to 8% for the press, 24% to 6% for Congress, 55% to 26% for medicine, 32% to 19% for the Supreme Court and 31% to 15% for major companies (1973 to 2024). The scientific community held up best: 41% in 1973, 48% in 2018 and 36% in 2024.
- **Trust in other people has fallen by more than a quarter.** 47% said most people can be trusted in 1972 and 49% in 1984, against 34% in 2018. The share who think most people "would try to be fair" fell from 60% to 52%.
- **Personal life: a big shift.** 12% said sexual relations between two adults of the same sex were "not wrong at all" in 1973 and 13% in 1990; 56% said so in 2024. Support for legal marijuana went from 20% in 1973 and 18% in 1990 to 63% in 2018. In 1977, 65% agreed that it is better if the man works and the woman tends the home; in 2024, 32%.
- **The "nones" have risen nearly fivefold.** 5.5% had no religion in 1972 and 9% in 1990, 23% in 2018 and 26% in 2024. Protestants fell from 62% to 42%.
- **Fewer say they are very happy.** Before 2021, about 28% to 36% said they were "very happy" each year (30% in 1972, 31.5% in 2018). In 2021 it was 19% and in 2024 23%; part of that drop may come from the change in how the survey was done (see Caveats).
- **Support for the death penalty peaked in the 1990s.** 80% favoured it for murder in 1994, against 66% in 1974 and 62% in 2024.

## Data

- `data/headline.csv`: one row per question and year, with one headline share (for example the percent saying most people can be trusted, or with "a great deal" of confidence) and the number of respondents. 694 rows.
- `data/answers.csv`: the full distribution of answers per question and year: every answer's weighted percentage and its number of respondents. 2,655 rows.
- `data/questions.csv`: the 22 questions, with their wording from the GSS codebook, the answers, the headline answer and the years asked.

Questions: general happiness, family income compared with others; trust in people, whether people are fair, whether they are helpful; confidence in the press, the scientific community, medicine, the Supreme Court, Congress, major companies and the federal executive; religious preference; legal marijuana, same-sex relations, sex before marriage, "man works, woman tends the home", free speech for an anti-religionist; the death penalty, gun permits, spending on the environment; and political views from liberal to conservative.

Percentages are weighted with the GSS weight `WTSSPS`, which NORC recommends for analyses across 1972 to 2024, and count only respondents who gave one of the question's answers (don't know, no answer and refusals are left out). The GSS ran most years until 1994 and every other year since; there was no 2020 cross-section survey (2021 instead). Not every question was asked every year.

## Caveats

- **The survey changed how it was done in 2021.** The GSS was mainly an in-person interview until 2018; in 2021, during the pandemic, it was mostly online, and in 2022 and 2024 respondents could answer in person, online or by phone. NORC asks users to say: "Changes in opinions, attitudes, and behaviors observed in 2021, 2022, and 2024 relative to historical trends may be due to actual change in concept over time and/or may have resulted from methodological changes made to the survey methodology during the COVID-19 global pandemic." Treat the step changes after 2018 (in happiness above all) with care; the long trends before 2018 are not affected.
- **Four series stop in 2018.** From 2021 the trust, fairness, helpfulness and marijuana questions were asked online only in experimental versions, and the original question only in person or by phone. NORC says its standard weights do not fit these partial samples and warns against merging the versions, so the years after 2018 are left out for these four.
- **These are samples.** Between about 1,400 and 4,500 people took part each year, and some questions went to only part of the sample (as few as about 470 people for a question in one year). Uncertainty depends on the sample size and the survey design: compare trends, not one year with the next.

## Source and licence

NORC at the University of Chicago, [General Social Survey 1972-2024 cumulative data file](https://gss.norc.org/us/en/gss/get-the-data.html), Release 3a (`gss7224_r3a.dta`, from [GSS_stata.zip](https://gss.norc.org/content/dam/gss/get-the-data/documents/stata/GSS_stata.zip)), retrieved 12 December 2026. Question wording from the [GSS 2024 Codebook, Release 3a](https://gss.norc.org/content/dam/gss/get-documentation/pdf/codebook/GSS%202024%20Codebook%20R3a.pdf).

Citation, as NORC asks: The General Social Survey (GSS) is a project of the independent research organization NORC at the University of Chicago, with principal funding from the National Science Foundation. Davern, Michael; Bautista, Rene; Freese, Jeremy; Herd, Pamela; and Morgan, Stephen L. General Social Survey 1972-2024. [Machine-readable data file]. NORC ed. Chicago, 2026. 1 datafile and 1 codebook (2024 Release 3a).

The [GSS terms](https://gss.norc.org/us/en/gss/terms-and-conditions.html) ask users to cite the GSS and make responsible use of the data, and say NORC offers the data "as is" with no warranty. They give no licence for the data. The percentages here are computed from the GSS microdata (which are not redistributed) and are published under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) with the citation above. NORC has not reviewed or endorsed them.

The question wording in `data/questions.csv` comes from the GSS codebook and is not covered by CC BY 4.0. It is used under the codebook's notice:

> Copyright 2021-2026 NORC. Permission is hereby granted, free of charge, to any person obtaining a copy of this codebook, portions thereof, and the associated documentation (the "codebook"), to use the codebook, including, without limitation, the rights to use, copy, modify, merge, publish, and distribute copies of the codebook, and to permit persons to whom the codebook is furnished to do so, subject to the following conditions: The above copyright notice and this permission notice shall be included in all copies or portions of the codebook. Any distribution of the codebook must be free of charge to the recipient, except for charges to recover duplicating costs. The codebook is provided "as is," without warranty of any kind, express or implied, including but not limited to the warranties of merchantability, fitness for a particular purpose and noninfringement. In no event shall the authors or copyright holders be liable for any claim, damages or other liability, whether in an action of contract, tort or otherwise, arising from, out of, or in connection with the codebook or the use or other dealings in the codebook.

## Upkeep

Frozen snapshot of the GSS 2024 Release 3a, retrieved 12 December 2026. NORC adds a new survey every two years and sometimes revises past releases; this copy does not update. `scripts/build.py` rebuilds the tables from an extract of the cumulative file (see `archive/PROVENANCE.md`).
