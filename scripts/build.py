"""Build the GSS trend tables from an extract of the GSS 1972-2024 cumulative file.

Usage: python3 scripts/build.py <gss-subset.csv> <labels.json>

The extract holds year, wtssps and the questions below for every respondent
(made with pyreadstat from gss7224_r3a.dta; see archive/PROVENANCE.md). The
microdata are not stored in this repository.

For each question and year: the weighted percentage giving each answer, among
respondents who gave one of the listed answers (don't know, no answer, refused,
skipped and not asked are left out), with the GSS post-stratification weight
WTSSPS, and the unweighted number of respondents.
"""
import csv
import json
import sys
from collections import defaultdict

# question code -> (topic, short label, wording from the GSS 2024 codebook, lightly abridged)
QUESTIONS = {
    "happy": ("wellbeing", "General happiness", "Taken all together, how would you say things are these days--would you say that you are very happy, pretty happy, or not too happy?"),
    "trust": ("trust", "Can people be trusted", "Generally speaking, would you say that most people can be trusted or that you can't be too careful in dealing with people?"),
    "fair": ("trust", "People fair or take advantage", "Do you think most people would try to take advantage of you if they got a chance, or would they try to be fair?"),
    "helpful": ("trust", "People helpful or looking out for themselves", "Would you say that most of the time people try to be helpful, or that they are mostly just looking out for themselves?"),
    "conpress": ("confidence", "Confidence in the press", "I am going to name some institutions in this country. As far as the people running these institutions are concerned, would you say you have a great deal of confidence, only some confidence, or hardly any confidence at all in them? Press"),
    "consci": ("confidence", "Confidence in the scientific community", "I am going to name some institutions in this country. As far as the people running these institutions are concerned, would you say you have a great deal of confidence, only some confidence, or hardly any confidence at all in them? Scientific community"),
    "conmedic": ("confidence", "Confidence in medicine", "I am going to name some institutions in this country. As far as the people running these institutions are concerned, would you say you have a great deal of confidence, only some confidence, or hardly any confidence at all in them? Medicine"),
    "conjudge": ("confidence", "Confidence in the Supreme Court", "I am going to name some institutions in this country. As far as the people running these institutions are concerned, would you say you have a great deal of confidence, only some confidence, or hardly any confidence at all in them? U.S. Supreme Court"),
    "conlegis": ("confidence", "Confidence in Congress", "I am going to name some institutions in this country. As far as the people running these institutions are concerned, would you say you have a great deal of confidence, only some confidence, or hardly any confidence at all in them? Congress"),
    "conbus": ("confidence", "Confidence in major companies", "I am going to name some institutions in this country. As far as the people running these institutions are concerned, would you say you have a great deal of confidence, only some confidence, or hardly any confidence at all in them? Major companies"),
    "confed": ("confidence", "Confidence in the federal executive", "I am going to name some institutions in this country. As far as the people running these institutions are concerned, would you say you have a great deal of confidence, only some confidence, or hardly any confidence at all in them? Executive branch of the federal government"),
    "relig": ("religion", "Religious preference", "What is your religious preference? Is it Protestant, Catholic, Jewish, some other religion, or no religion?"),
    "grass": ("social attitudes", "Legalise marijuana", "Do you think the use of marijuana should be made legal or not?"),
    "homosex": ("social attitudes", "Same-sex relations", "What about sexual relations between two adults of the same sex--do you think it is always wrong, almost always wrong, wrong only sometimes, or not wrong at all?"),
    "premarsx": ("social attitudes", "Sex before marriage", "If a man and a woman have sexual relations before marriage, do you think it is always wrong, almost always wrong, wrong only sometimes, or not wrong at all?"),
    "fefam": ("social attitudes", "Man works, woman tends the home", "Please indicate whether you strongly agree, agree, disagree, or strongly disagree: It is much better for everyone involved if the man is the achiever outside the home and the woman takes care of the home and family."),
    "spkath": ("social attitudes", "Free speech for an anti-religionist", "Somebody who is against all churches and religion: if such a person wanted to make a speech in your (city/town/community) against churches and religion, should he be allowed to speak, or not?"),
    "cappun": ("policy", "Death penalty for murder", "Do you favor or oppose the death penalty for persons convicted of murder?"),
    "gunlaw": ("policy", "Police permit to buy a gun", "Would you favor or oppose a law which would require a person to obtain a police permit before he or she could buy a gun?"),
    "natenvir": ("policy", "Spending on the environment", "We are faced with many problems in this country, none of which can be solved easily or inexpensively. Are we spending too much, too little, or about the right amount on improving and protecting the environment?"),
    "polviews": ("politics", "Liberal or conservative", "I'm going to show you a seven-point scale on which the political views that people might hold are arranged from extremely liberal--point 1--to extremely conservative--point 7. Where would you place yourself?"),
    "finrela": ("wellbeing", "Family income compared with others", "Compared with American families in general, would you say your family income is far below average, below average, average, above average, or far above average?"),
}

# The answer each question's headline share counts (used in the summary table).
HEADLINE = {
    "happy": ["1"], "trust": ["1"], "fair": ["2"], "helpful": ["1"],
    "conpress": ["1"], "consci": ["1"], "conmedic": ["1"], "conjudge": ["1"],
    "conlegis": ["1"], "conbus": ["1"], "confed": ["1"], "relig": ["4"],
    "grass": ["1"], "homosex": ["4"], "premarsx": ["4"], "fefam": ["1", "2"],
    "spkath": ["1"], "cappun": ["1"], "gunlaw": ["1"], "natenvir": ["1"],
    "polviews": ["5", "6", "7"], "finrela": ["4", "5"],
}
HEADLINE_LABEL = {
    "happy": "very happy", "trust": "most people can be trusted", "fair": "people would try to be fair",
    "helpful": "people try to be helpful", "relig": "no religion", "grass": "should be legal",
    "homosex": "not wrong at all", "premarsx": "not wrong at all", "fefam": "agree or strongly agree",
    "spkath": "should be allowed to speak", "cappun": "favor", "gunlaw": "favor", "natenvir": "too little",
    "polviews": "conservative (slightly, conservative or extremely)", "finrela": "above or far above average",
}
# From 2021 the GSS asked these four on the web only in experimental versions (TRUSTV/TRUSTNV and so on)
# and kept the original variable for in-person and phone answers alone. NORC says the standard weights
# do not fit those mode-specific subsets and warns against merging the versions (GSS 2024 Codebook R3a,
# "Volunteered Responses"), so the series stop in 2018.
LAST_YEAR = {"trust": 2018, "fair": 2018, "helpful": 2018, "grass": 2018}
MIN_N = 200  # years with fewer respondents to a question are dropped (none in practice; guards against split ballots)


def main(subset, labels_path):
    labels = json.load(open(labels_path))["labels"]
    tot = defaultdict(float)
    cnt = defaultdict(int)
    wsum = defaultdict(float)
    nsum = defaultdict(int)
    with open(subset, newline="") as f:
        for r in csv.DictReader(f):
            y, w = int(r["year"]), float(r["wtssps"])
            for q in QUESTIONS:
                v = r[q]
                if v == "" or y > LAST_YEAR.get(q, 9999):
                    continue
                a = str(int(float(v)))
                if a not in labels[q]:
                    continue
                tot[(q, y, a)] += w
                cnt[(q, y, a)] += 1
                wsum[(q, y)] += w
                nsum[(q, y)] += 1

    answers = []
    for (q, y), n in sorted(nsum.items()):
        if n < MIN_N:
            continue
        for a, label in sorted(labels[q].items(), key=lambda kv: int(kv[0])):
            share = 100 * tot[(q, y, a)] / wsum[(q, y)]
            answers.append({"question": q, "year": y, "answer_code": int(a), "answer": label,
                            "percent": f"{share:.1f}", "respondents_answer": cnt[(q, y, a)], "respondents_question": n})
    summary = []
    for (q, y), n in sorted(nsum.items(), key=lambda kv: (list(QUESTIONS).index(kv[0][0]), kv[0][1])):
        if n < MIN_N:
            continue
        share = 100 * sum(tot[(q, y, a)] for a in HEADLINE[q]) / wsum[(q, y)]
        summary.append({"question": q, "label": QUESTIONS[q][1], "answer": HEADLINE_LABEL.get(q, "a great deal"),
                        "year": y, "percent": f"{share:.1f}", "respondents": n})
    questions = [{"question": q, "topic": t, "label": lab, "wording": wd,
                  "answers": "; ".join(f"{k} = {v}" for k, v in sorted(labels[q].items(), key=lambda kv: int(kv[0]))),
                  "headline_answer": HEADLINE_LABEL.get(q, "a great deal"),
                  "first_year": min(y for (qq, y) in nsum if qq == q), "last_year": max(y for (qq, y) in nsum if qq == q),
                  "years_asked": sum(1 for (qq, y) in nsum if qq == q and nsum[(qq, y)] >= MIN_N)}
                 for q, (t, lab, wd) in QUESTIONS.items()]

    # Checks: the build stops if any fails.
    for (q, y), n in nsum.items():
        s = sum(float(a["percent"]) for a in answers if a["question"] == q and a["year"] == y)
        assert n < MIN_N or abs(s - 100) < 0.6, (q, y, s)
    assert {a["year"] for a in answers} >= {1972, 2024}
    keys = [(a["question"], a["year"], a["answer_code"]) for a in answers]
    assert len(keys) == len(set(keys))

    for name, rows in (("answers", answers), ("headline", summary), ("questions", questions)):
        with open(f"data/{name}.csv", "w", newline="") as f:
            w = csv.DictWriter(f, fieldnames=list(rows[0]), lineterminator="\n")
            w.writeheader()
            w.writerows(rows)
        print(name, len(rows))


if __name__ == "__main__":
    main(*sys.argv[1:3])
