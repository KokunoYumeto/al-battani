"""onerun.py : an Arabic passage with something inside it (a full stop, a word of Latin or English, the mark of a note or of a page) is one run from right to left.
Set as two runs, its halves would stand in the order of an English line. In a few places the transcription of Nallino's Latin gives the pieces as they stand in the printed
line, from left to right; in a paragraph that is set anew they stand in the order in which they are read.   Claude Opus 5.6 at effort max, 27 Dec 2026"""
import re
def group(t, i):
    """t[i] is an opening brace: the index after its closing brace"""
    d = 0
    while True:
        if t[i - 1] != "\\": d += {"{": 1, "}": -1}.get(t[i], 0)
        i += 1
        if d == 0: return i
def join(t, key, n):
    """the n runs that begin with the one that starts with key become one; the texts of the notes between them follow after it"""
    k = r"\AR{" + key; assert t.count(k) == 1, (key, t.count(k)); i = t.index(k); e = group(t, i + 3); run = t[i + 4:e - 1]; after = ""; n -= 1
    while n:
        gap = ""
        while not t.startswith(r"\AR{", e):
            m = re.compile(r"\\(PrNote|PrText|Ln|Nal)(?=\{)").match(t, e)
            if not m: gap += t[e]; e += 1; assert len(gap) < 60, (key, gap); continue
            if gap.strip(): run += r" \InL{%s} " % gap.strip()
            gap = ""; j = m.end(); a = []
            for _ in range(3 if m[1][:2] == "Pr" else 1): z = group(t, j); a.append(t[j + 1:z - 1]); j = z
            run += r"\LR{\PrMark{%s}}" % a[0] if m[1] == "PrNote" else "" if m[1] == "PrText" else r" \LR{\%s{%s}}" % (m[1], a[0]); after += r"\PrText{%s}{%s}{%s}" % tuple(a) if m[1][:2] == "Pr" else ""; e = j
        g = gap.strip(); run += r" \InL{%s} " % g if g else ("" if run.endswith(" ") else " "); z = group(t, e + 3); run += t[e + 4:z - 1]; e = z; n -= 1
    return t[:i] + r"\AR{" + run + "}" + after + t[e:]
JOIN = {"pre-la": [("محمد بن جابر البتاني >", 4), ("تم كتاب الاربعا", 2), ("وانما ثبتُّ", 2), ("ذكرها ابو محمد", 2)], "glo-la": [("تاريخ رومى", 2)],
        "int-en": [("المقالة الثالثة في جمل", 4), ("هذا كتاب هرمس", 4), ("وقد اسمت لكم كلامي", 2)], "int-la": [("هذا كتاب هرمس", 2)], "glo-en": [("شمس وقمررا", 2)]}
A = lambda x: r"\AR{%s}" % x
TURN = {
 "pre-la": [(A("خـذ المرآة واختبِرْ نجوماً") + " " + A("تُمِرُّ بمَطْعَم الأَرْي المَشُورِ تَدُلّ على الحِمام بلا ارتيابٍ") + " " + A("ولكـن لا تدُلّ على النُّشُورِ"),
             "\n\n" + r"\LVerse{%s}{%s}" % (A("خـذ المرآة واختبِرْ نجوماً"), A("تُمِرُّ بمَطْعَم الأَرْي المَشُورِ")) + "\n" + r"\LVerse{%s}{%s}" % (A("تَدُلّ على الحِمام بلا ارتيابٍ"), A("ولكـن لا تدُلّ على النُّشُورِ")))],
 "com-la": [(r"\LDisp{}{%s %s}" % (A("كهلال الشكّ لولا انه"), A("أنّ عيني عينَهُ لم تتأيّ")), r"\LVerse{%s}{%s}" % (A("كهلال الشكّ لولا انه"), A("أنّ عيني عينَهُ لم تتأيّ")))],
 "glo-la": [("(seu %s) %s" % (A("الحقيقيّ"), A("البعد الابعد الحقّيّ")), A(r"البعد الابعد الحقّيّ \InL{(seu \AR{الحقيقيّ})}")),
            ("%s %s (vel %s) %s" % (A("الإِقْلِيم"), A("في"), A("مطالع البروج"), A("المطالع")), A(r"المطالع \InL{(vel \AR{مطالع البروج})} في الإِقْلِيم")),
            ("%s (i. e. %s) %s %s %s %s" % (A("ويسمَّى استخراج مواضع للكواكب تعديلًا"), A("علم الازياج"), A("الصناعة"), A("لهذه"), A("المفروض"), A("للوقت وتقويمًا")),
             A(r"ويسمَّى استخراج مواضع للكواكب للوقت المفروض لهذه الصناعة \InL{(i. e. \AR{علم الازياج})} تعديلًا وتقويمًا")),
            ("%s %s %s (sic) %s %s %s %s" % tuple(A(x) for x in "الجدول راس على موقع نجده ما حسب".split()), A(r"حسب ما نجده موقع \InL{(sic)} على راس الجدول"))],
 "not-la": [(r"(cod. \AR{انطرنس}) \AR{الوسط منها الذي يضرب الى الخوصى وهو قلب العقرب ويقال له انطريس} ", ""), (r"} \AR{وفي نسخة خِلْقَة المرّيخ}", None),
            ("%s (cod. %s) %s" % (A("واما الثلثة الاوسط منها نير ولونه مائل الى الحمرة الناصعة ويقال له قاب العقرب"), A("التي"), A("التي في فمها الذي")),
             A(r"واما الثلثة التي في فمها الذي \InL{(cod. \AR{التي})} الاوسط منها نير ولونه مائل الى الحمرة الناصعة ويقال له قاب العقرب")),
            ("%s (cod. %s) %s" % (A("الرامح"), A("الشمال"), A("واما الكوكب النير الذي يميل لونه الى الحمرة ويسمى السماك")),
             A(r"واما الكوكب النير الذي يميل لونه الى الحمرة ويسمى السماك \InL{(cod. \AR{الشمال})} الرامح")),
            (r"افالن واما} (leg. \AR{ايرقلاوس}) \AR{الكوكب المتاخر منهما فمزاجه شبيه بمزاج المريخ ويقال لهذا الكوكب تلاوس}", r"افالن واما الكوكب المتاخر منهما فمزاجه شبيه بمزاج المريخ ويقال لهذا الكوكب تلاوس} (leg. \AR{ايرقلاوس})")]}
INSIDE = {"not-la": [("الوسط منها الذي", 3)], "not-en": [("الوسط منها الذي", 3)], "int-en": [("وقد اسمت لكم كلامي", 4)]}
def inside(t, key, k):
    """the mark of note k, which follows the passage that begins with key, goes into the passage: there it stands at the left, where the Arabic ends, as in the print"""
    b = r"\AR{" + key; assert t.count(b) == 1, (key, t.count(b)); e = q = group(t, t.index(b) + 3); m = r"\PrNote{%s}" % k
    while t.startswith(r"\PrText{", q):
        q += len(r"\PrText")
        for _ in range(3): q = group(t, q)
    assert t.startswith(m, q), (key, t[q:q + 40]); return t[:e - 1] + r"\LR{\PrMark{%s}}}" % k + t[e:q] + r"\PrText{%s}" % k + t[q + len(m):]
def run(name, t):
    if name == "not-la":        # p. 285: the sentence, the variant inside it, then the mark of note 3
        a, b = TURN[name][0][0], r" \AR{وفي نسخة خِلْقَة المرّيخ}"; assert t.count(a) == 1 == t.count(b); i = t.index(a); k = i + len(a); assert t.startswith(r"\PrNote{3}{285}{", k); j = k + len(r"\PrNote")
        for _ in range(3): j = group(t, j)
        assert t.startswith(b, j); t = t[:i] + A(r"الوسط منها الذي يضرب الى الخوصى وهو قلب العقرب ويقال له انطريس \InL{(cod. \AR{انطرنس})} وفي نسخة خِلْقَة المرّيخ") + t[k:j] + t[j + len(b):]
    for a, b in TURN.get(name, [])[2 if name == "not-la" else 0:]: assert t.count(a) == 1, (name, t.count(a), a); t = t.replace(a, b)
    for k, n in JOIN.get(name, []): t = join(t, k, n)
    for k, n in INSIDE.get(name, []): t = inside(t, k, n)
    if name == "pre-la":        # p. XI: a printed line that is Arabic from end to end does not close the paragraph; the texts of the three notes follow after the passage
        k = "\n\n" + r"\AR{والمرأَة"; k = k if t.count(k) == 1 else "\n\n" + r"\AR{" + "".join(re.findall(r"\n\n\\AR\{(والمرأ\S*)", t)[:1]); assert t.count(k) == 1, k; i = t.index(k); q = t.rindex(r"\PrText{3}{XI}{", 0, i); assert t[q - 1] == "}"
        e = group(t, i + 5); t = t[:q - 1] + " " + t[i + 6:e] + t[q:i] + t[e:]
    return t
ONE = r"\\AR\{((?:[^{}]|\\InL\{[^{}]*\})*)\}"
def notes(s):
    """in one of Nallino's notes under the Arabic: two long pieces with a full stop between them, or two pieces with (sic) between them"""
    i = 0
    while (m := re.compile(ONE + r"( \(sic\) |\. )(?=" + ONE + ")").search(s, i)):
        a, g, b = m[1], m[2], m[3]
        if g == ". " and min(len(a.split()), len(b.split())) < 3: i = m.end(); continue
        e = group(s, m.end() + 3); s = s[:m.start()] + A(a + (". " if g == ". " else r" \InL{(sic)} ") + b) + s[e:]; i = m.start()
    return s
