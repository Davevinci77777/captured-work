#!/usr/bin/env python3
"""First statistical pass on RF1a-n.txt (Voynich EVA transliteration).
Statistics only; no decipherment claims.
Parsing per task spec:
- Text lines: start with "<f" and contain ">" with a locus number (e.g. <f1r.1,@P0>).
- Page-header lines (<f1r> <! $Q=A ... $L=A ...>) are not text; they set Currier language.
- Strip in-line comments in {} and <@H=n> hand markers; "<->" treated as a word break.
- Word breaks: ".", ",", "-" at line end.
- "?" counted but excluded from the character inventory.
"""
import re, math, json
from collections import Counter

PATH = "/home/hatch/workspace/voynich/RF1a-n.txt"

loc_re = re.compile(r"^<f(\d+[rv]\d*)(\.\d+)?,?[^>]*>\s*(.*)$")
header_re = re.compile(r"^<f(\d+[rv]\d*)>\s*<!([^>]*)>")
lang_re = re.compile(r"\$L=([A-Za-z])")
comment_re = re.compile(r"\{[^}]*\}")
hand_re = re.compile(r"<@H=\d+>")
inline_markup_re = re.compile(r"<[^>]*>")

tokens_all = []
tokens_by_lang = {}
cur_lang = "unspecified"
q_count = 0
n_text_lines = 0
n_headers = 0

with open(PATH, encoding="utf-8", errors="replace") as f:
    for raw in f:
        line = raw.rstrip("\n")
        hm = header_re.match(line)
        if hm:
            n_headers += 1
            lm = lang_re.search(hm.group(2))
            cur_lang = lm.group(1) if lm else "unspecified"
            continue
        m = loc_re.match(line)
        if not m or m.group(2) is None:
            continue
        text = m.group(3)
        text = comment_re.sub("", text)
        text = hand_re.sub("", text)
        text = text.replace("<->", ".")
        text = inline_markup_re.sub("", text)
        q_count += text.count("?")
        # "-" at line end is a word break
        if text.rstrip().endswith("-"):
            text = text.rstrip()[:-1] + "."
        words = [w for w in re.split(r"[.,\s]+", text) if w]
        if words:
            n_text_lines += 1
        tokens_all.extend(words)
        tokens_by_lang.setdefault(cur_lang, []).extend(words)

N = len(tokens_all)
types = Counter(tokens_all)
V = len(types)
ttr = V / N if N else 0.0

lengths = [len(w) for w in tokens_all]
mean_len = sum(lengths) / N
max_len = max(lengths)
len_hist = Counter(lengths)

chars = Counter()
for w in tokens_all:
    for ch in w:
        if ch != "?":
            chars[ch] += 1
total_chars = sum(chars.values())

def entropy(counter, total):
    return -sum((c / total) * math.log2(c / total) for c in counter.values() if c > 0)

h1 = entropy(chars, total_chars)

# Within-word character bigrams: joint and conditional entropy
bigrams = Counter()
first_chars = Counter()
for w in tokens_all:
    wq = w.replace("?", "")
    for i in range(len(wq) - 1):
        bigrams[(wq[i], wq[i + 1])] += 1
        first_chars[wq[i]] += 1
total_bi = sum(bigrams.values())
h_bi_joint = entropy(bigrams, total_bi)
h_bi_cond = 0.0
for (a, b), c in bigrams.items():
    p_ab = c / total_bi
    p_b_given_a = c / first_chars[a]
    h_bi_cond -= p_ab * math.log2(p_b_given_a)

top20 = types.most_common(20)

# Zipf: least-squares slope of log10(freq) vs log10(rank), ranks 1..500
freqs_sorted = sorted(types.values(), reverse=True)
K = min(500, len(freqs_sorted))
xs = [math.log10(r) for r in range(1, K + 1)]
ys = [math.log10(freqs_sorted[r - 1]) for r in range(1, K + 1)]
mx = sum(xs) / K
my = sum(ys) / K
sxy = sum((x - mx) * (y - my) for x, y in zip(xs, ys))
sxx = sum((x - mx) ** 2 for x in xs)
zipf_slope = sxy / sxx
zipf_intercept = my - zipf_slope * mx

lang_stats = {}
for lang, toks in sorted(tokens_by_lang.items()):
    lang_stats[lang] = {
        "tokens": len(toks),
        "types": len(set(toks)),
        "top10": Counter(toks).most_common(10),
    }

out = {
    "text_lines": n_text_lines,
    "page_headers": n_headers,
    "question_marks": q_count,
    "tokens": N,
    "types": V,
    "ttr": ttr,
    "mean_word_length": mean_len,
    "max_word_length": max_len,
    "length_histogram": dict(sorted(len_hist.items())),
    "total_characters_excl_q": total_chars,
    "character_inventory": dict(chars.most_common()),
    "unigram_entropy_bits_per_char": h1,
    "bigram_joint_entropy_bits": h_bi_joint,
    "bigram_conditional_entropy_bits_per_char": h_bi_cond,
    "top20_words": top20,
    "zipf_slope_ranks_1_500": zipf_slope,
    "zipf_intercept": zipf_intercept,
    "by_currier_language": lang_stats,
}
print(json.dumps(out, indent=2))
