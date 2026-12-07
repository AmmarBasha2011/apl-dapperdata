"""مولّد تلقائياً — مكتبة dapperdata لـ APL.

مكتبة dapperdata للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية dapperdata، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

DAPPERDATA_FUNCS = {
    "دابيرداتا_فورماتيرس_جسون_جسون_فورماتير": "dapperdata.formatters.json.json_formatter",
    "دابيرداتا_فورماتيرس_يامل_YAML_ويث_سترينجس": "dapperdata.formatters.yaml.YAMLWithStrings",
    "دابيرداتا_فورماتيرس_يامل_YAML_ويث_سترينجس_فرّغ": "dapperdata.formatters.yaml.YAMLWithStrings.dump",
    "دابيرداتا_فورماتيرس_يامل_ستريب_يمبتي_أسطر_اكتب_كومينت": "dapperdata.formatters.yaml.strip_empty_lines_write_comment",
    "دابيرداتا_فورماتيرس_يامل_يامل_فورماتير": "dapperdata.formatters.yaml.yaml_formatter",
    "دابيرداتا_كلي_بريتي": "dapperdata.cli.pretty",
    "دابيرداتا_كلي_جلب_فورماتير": "dapperdata.cli.get_formatter",
    "دابيرداتا_كلي_فورمات": "dapperdata.cli.format",
    "دابيرداتا_كلي_فورمات_ديريكتوري": "dapperdata.cli.format_directory",
    "دابيرداتا_كلي_فورمات_ملف": "dapperdata.cli.format_file",
    "دابيرداتا_كونف_سيتينجس_سيتينجس": "dapperdata.conf.settings.Settings",
}

DAPPERDATA_CONSTS = {
    "دابيرداتا_كلي_TYPER_سوكسيس": "dapperdata.cli.TYPER_SUCCESS",
    "دابيرداتا_كلي_TYPER_فيلور": "dapperdata.cli.TYPER_FAILURE",
    "دابيرداتا_كلي_TYPER_موديفيد": "dapperdata.cli.TYPER_MODIFIED",
}

IMPORT_MODULES = ['dapperdata', 'dapperdata.cli', 'dapperdata.conf.settings', 'dapperdata.formatters.json', 'dapperdata.formatters.yaml']
IMPORT_CHECK = r"(?<![\w.])(?:dapperdata)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

DAPPERDATA_HELP = [
    "# dapperdata - مكتبة dapperdata للغة APL",
]

_DAPPERDATA_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _dapperdata_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in DAPPERDATA_CONSTS:
        return DAPPERDATA_CONSTS[word]
    if word in DAPPERDATA_FUNCS:
        return DAPPERDATA_FUNCS[word] + (open_paren or "")
    return match.group(0)


def DAPPERDATA_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _DAPPERDATA_TOKEN.sub(_dapperdata_replace, text)
