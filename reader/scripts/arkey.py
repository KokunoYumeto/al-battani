"""arkey.py : the first page of the Arabic part: the title page of Nallino's print, and a key in Arabic to the words of his Latin notes (ours) -> upload/key-ar.tex
Claude Opus 5.6 at effort max, 27 Dec 2026"""
import common as c
TITLE = ["نُقِلَ عن النسخة المحفوظة بمكتبة بلدة الإِسْكوريال من بلاد الاندلس.", "اعتنى بطبعه وتصحيحه وترجمه الى اللغة اللاتينيّة وعلّق حواشيه الدكتور كَرْلو نالّينو، مدرّس بمدرسة اللغات الشرقيّة في نابولي. طُبع بمدينة رومية العظمى سنة ١٨٩٩ المسيحيّة."]
HEAD = "مفتاح لحواشي نالّينو اللاتينيّة"
SAY = "كتب نالّينو حواشيه على النصّ باللاتينيّة، وأكثرها يذكر قراءة المخطوط حيث غيّرها. وهذه معاني ما يتكرّر فيها من كلمات واختصارات. والمفتاح من عمل هذه الطبعة، لا من عمل نالّينو. والأرقام في الهامش الأيمن صفحات طبعته، وفي الهامش الأيسر أسطرها."
KEY = [("cod., codex", "المخطوط (مكتبة الإسكوريال، رقم ٩٠٨)، وما بعدها قراءته"), ("deest, desunt in cod.", "ساقط من المخطوط"), ("cod. addit; cod. omittit", "زاد المخطوط؛ أسقط المخطوط"),
       ("sine articulo; sine punctis, s. p.", "بغير أداة التعريف؛ بغير نقط"), ("semper, ubique; hic et infra; postea", "دائمًا، في كلّ موضع؛ هنا وفيما يلي؛ بعد ذلك"), ("excidisse videtur", "يبدو أنّه سقط"),
       ("addendum; legendum", "ينبغي أن يُزاد؛ ينبغي أن يُقرأ"), ("addidi, supplevi; correxi; recepi", "زدتُه، أكملتُه؛ صحّحتُه؛ أثبتُّه (والمتكلّم نالّينو)"), ("ex coniectura", "بالتخمين"), ("pro; error pro", "بدلًا من؛ خطأ، والصواب"),
       ("forte, fortasse; videtur", "ربّما؛ يبدو"), ("vel, aut; sed, at", "أو؛ لكن"), ("sic, ita", "كذا، هكذا"), ("Plato", "أفلاطون التيفوليّ، نقل الكتاب إلى اللاتينيّة في القرن الثاني عشر للميلاد"),
       ("Platonem sequens, Platone duce", "متابعةً لترجمة أفلاطون التيفوليّ"), ("cf., cfr.; ut", "قارن؛ كما"), ("p., pag.; l.; cap.; adn.", "صفحة؛ سطر؛ باب؛ حاشية"),
       ("Qor.", "القرآن الكريم، ثمّ رقم السورة ورقم الآية، وقد يختلف رقم الآية عن الترقيم المتداول اليوم"), ("f., fol.; r.; v.", "ورقة المخطوط؛ وجهها؛ ظهرها. والنجمة (*) في النصّ أوّل الورقة المذكورة في الهامش"), ("inc., incipit f.", "تبدأ الورقة"),
       ("apud Maghrebinos; apud Orientales", "عند المغاربة؛ عند المشارقة (في قيم حروف الجُمَّل)"), ("amanuensis; archetypus", "الناسخ؛ النسخة الأمّ"), ("versio; adnotationes ad versionem", "ترجمة نالّينو اللاتينيّة؛ حواشيه عليها"),
       ("uncis inclusa; tineis erosus", "ما بين القوسين؛ أكلته الأَرَضَة")]
END = "وحروف الجُمَّل في الجداول على حساب المغاربة: ص ٦٠، ض ٩٠، س ٣٠٠، ظ ٨٠٠، غ ٩٠٠، ش ١٠٠٠."
def build():
    m = lambda s: s.translate(c.SWAP)
    o = [r"\begingroup\fontsize{11.5}{16.6}\selectfont\parskip=0pt"] + [r"\noindent %s\par" % m(x) for x in TITLE] + [r"\endgroup\vspace{4.5mm}\AtKey{ar-key}\begingroup\color{Ink}\noindent{\fontsize{15}{22}\selectfont\bfseries %s}\par\endgroup\vskip 1pt" % HEAD,
         r"\begingroup\fontsize{11.5}{16.6}\selectfont\parskip=0pt\noindent %s\par\vskip 3pt\Rule\vskip 1pt" % m(SAY)] + [r"\ArKeyRow{%s}{%s}" % (a, m(b)) for a, b in KEY] + [r"\vskip 4pt\noindent %s\marks\ArMarks{1}\par\endgroup" % m(END), r"\clearpage"]
    (c.UP / "key-ar.tex").write_bytes(("\n".join(o) + "\n").encode()); return len(KEY)
if __name__ == "__main__": print(build())
