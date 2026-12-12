"""Extract the needed columns from the GSS cumulative Stata file to a small CSV (one-off, local)."""
import sys, pyreadstat, json
Q = ["happy","trust","fair","helpful","relig","grass","homosex","premarsx","cappun","gunlaw","fefam","polviews","spkath","conpress","consci","conmedic","conjudge","conlegis","conbus","confed","natenvir","finrela"]
df, meta = pyreadstat.read_dta(sys.argv[1], usecols=["year","wtssps"]+Q, encoding="latin1")
df.to_csv(sys.argv[2], index=False)
labels = {q: {str(int(k)): v for k, v in meta.value_labels[meta.variable_to_label[q]].items() if not isinstance(k, str)} for q in Q}
texts = {q: meta.column_names_to_labels[q] for q in Q}
json.dump({"labels": labels, "texts": texts, "rows": meta.number_rows}, open(sys.argv[3], "w"), indent=1)
print(df.shape)
