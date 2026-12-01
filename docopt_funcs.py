"""مولّد تلقائياً — مكتبة docopt لـ APL.

واجهات سطر الأوامر.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية docopt، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

DOCOPT_FUNCS = {
    "دوك_اوبت_أي_خيارات": "docopt.AnyOptions",
    "دوك_اوبت_ارجومينت": "docopt.Argument",
    "دوك_اوبت_ارجومينت_بارس": "docopt.Argument.parse",
    "دوك_اوبت_ارجومينت_سينجل_طابق": "docopt.Argument.single_match",
    "دوك_اوبت_باتيرن": "docopt.Pattern",
    "دوك_اوبت_باتيرن_فيكس": "docopt.Pattern.fix",
    "دوك_اوبت_باتيرن_فيكس_ريبيتينج_ارجومينتس": "docopt.Pattern.fix_repeating_arguments",
    "دوك_اوبت_باتيرن_فيكس_يدينتيتيس": "docopt.Pattern.fix_identities",
    "دوك_اوبت_بارس_اتوم": "docopt.parse_atom",
    "دوك_اوبت_بارس_ارجف": "docopt.parse_argv",
    "دوك_اوبت_بارس_باتيرن": "docopt.parse_pattern",
    "دوك_اوبت_بارس_تسلسل": "docopt.parse_seq",
    "دوك_اوبت_بارس_ديفاولتس": "docopt.parse_defaults",
    "دوك_اوبت_بارس_شورتس": "docopt.parse_shorts",
    "دوك_اوبت_بارس_لونج": "docopt.parse_long",
    "دوك_اوبت_بارس_يكسبر": "docopt.parse_expr",
    "دوك_اوبت_بارينت_باتيرن": "docopt.ParentPattern",
    "دوك_اوبت_بارينت_باتيرن_فلات": "docopt.ParentPattern.flat",
    "دوك_اوبت_برينتابل_وساج": "docopt.printable_usage",
    "دوك_اوبت_تشيلد_باتيرن": "docopt.ChildPattern",
    "دوك_اوبت_تشيلد_باتيرن_طابق": "docopt.ChildPattern.match",
    "دوك_اوبت_تشيلد_باتيرن_فلات": "docopt.ChildPattern.flat",
    "دوك_اوبت_توكين_تدفق": "docopt.TokenStream",
    "دوك_اوبت_توكين_تدفق_كورينت": "docopt.TokenStream.current",
    "دوك_اوبت_توكين_تدفق_موف": "docopt.TokenStream.move",
    "دوك_اوبت_خيار": "docopt.Option",
    "دوك_اوبت_خيار_بارس": "docopt.Option.parse",
    "دوك_اوبت_خيار_سينجل_طابق": "docopt.Option.single_match",
    "دوك_اوبت_دوكوبت": "docopt.docopt",
    "دوك_اوبت_دوكوبت_لانجواج_خطأ": "docopt.DocoptLanguageError",
    "دوك_اوبت_دوكوبت_يكسيت": "docopt.DocoptExit",
    "دوك_اوبت_ريكويريد": "docopt.Required",
    "دوك_اوبت_ريكويريد_طابق": "docopt.Required.match",
    "دوك_اوبت_فورمال_وساج": "docopt.formal_usage",
    "دوك_اوبت_قاموس": "docopt.Dict",
    "دوك_اوبت_كوماند": "docopt.Command",
    "دوك_اوبت_كوماند_سينجل_طابق": "docopt.Command.single_match",
    "دوك_اوبت_واحد_ور_مور": "docopt.OneOrMore",
    "دوك_اوبت_واحد_ور_مور_طابق": "docopt.OneOrMore.match",
    "دوك_اوبت_وبتيونال": "docopt.Optional",
    "دوك_اوبت_وبتيونال_طابق": "docopt.Optional.match",
    "دوك_اوبت_يثير": "docopt.Either",
    "دوك_اوبت_يثير_طابق": "docopt.Either.match",
    "دوك_اوبت_يكستراس": "docopt.extras",
}

DOCOPT_CONSTS = {
}

IMPORT_MODULES = ['docopt']
IMPORT_CHECK = r"(?<![\w.])(?:docopt)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

DOCOPT_HELP = [
    "# docopt - واجهات سطر الأوامر",
]

_DOCOPT_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _docopt_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in DOCOPT_CONSTS:
        return DOCOPT_CONSTS[word]
    if word in DOCOPT_FUNCS:
        return DOCOPT_FUNCS[word] + (open_paren or "")
    return match.group(0)


def DOCOPT_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _DOCOPT_TOKEN.sub(_docopt_replace, text)
