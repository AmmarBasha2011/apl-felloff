"""مولّد تلقائياً — مكتبة felloff لـ APL.

مكتبة felloff للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية felloff، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

FELLOFF_FUNCS = {
    "فيلوف_ريدير_إلى_قاموس": "felloff.reader.to_dict",
    "فيلوف_ريدير_اقرأ_تدفق": "felloff.reader.read_stream",
    "فيلوف_ريدير_اقرأ_ملف": "felloff.reader.read_file",
    "فيلوف_ريدير_برينت_فيلتيريد": "felloff.reader.print_filtered",
    "فيلوف_ريدير_سطر_سيكتيون": "felloff.reader.LineSection",
    "فيلوف_ريدير_صفّي_سيكتيونس": "felloff.reader.filter_sections",
    "فيلوف_ريدير_فم_اند_مين": "felloff.reader.fm_and_main",
    "فيلوف_ريدير_لوديد_فرونت_ماتير": "felloff.reader.LoadedFrontMatter",
    "فيلوف_ريدير_ينبوت_سطر": "felloff.reader.InputLine",
    "فيلوف_فرونتماتير_YAML": "felloff.frontmatter.YAML",
    "فيلوف_فرونتماتير_YAML_حمّل": "felloff.frontmatter.YAML.load",
    "فيلوف_فرونتماتير_YAML_فرّغ": "felloff.frontmatter.YAML.dump",
    "فيلوف_فرونتماتير_فورمات": "felloff.frontmatter.Format",
    "فيلوف_فرونتماتير_فورمات_اكتب_فم": "felloff.frontmatter.Format.write_fm",
    "فيلوف_فرونتماتير_فورمات_حسب_افتح_ديليم": "felloff.frontmatter.Format.by_open_delim",
    "فيلوف_فرونتماتير_فورمات_حمّل": "felloff.frontmatter.Format.load",
    "فيلوف_فرونتماتير_فورمات_فرّغ": "felloff.frontmatter.Format.dump",
    "فيلوف_كلي_JSON_ينكودير": "felloff.cli.JSONEncoder",
    "فيلوف_كلي_JSON_ينكودير_افتراضي": "felloff.cli.JSONEncoder.default",
    "فيلوف_كلي_أضف_ينبوت_ملف_ارج": "felloff.cli.add_input_file_arg",
    "فيلوف_كلي_بريبار": "felloff.cli.prepare",
    "فيلوف_كلي_شغّل": "felloff.cli.run",
    "فيلوف_كلي_ضبط_اكتيون": "felloff.cli.set_action",
    "فيلوف_كلي_ضبط_بويلد_تشانجيليست": "felloff.cli.set_build_changelist",
    "فيلوف_كلي_فرونت_اكتيون": "felloff.cli.front_action",
    "فيلوف_كلي_مين_اكتيون": "felloff.cli.main_action",
    "فيلوف_كلي_وراب": "felloff.cli.wrap",
    "فيلوف_وريتير_ابلي_تشانجيس": "felloff.writer.apply_changes",
    "فيلوف_وريتير_اكتب_تدفق": "felloff.writer.write_stream",
    "فيلوف_وريتير_بارس_وقت": "felloff.writer.parse_time",
    "فيلوف_وريتير_تشانج": "felloff.writer.Change",
    "فيلوف_وريتير_تشانج_نوع": "felloff.writer.ChangeType",
    "فيلوف_وريتير_قائمة_نمط": "felloff.writer.ListMode",
}

FELLOFF_CONSTS = {
    "فيلوف_HUMAN_NAME": "felloff.HUMAN_NAME",
    "فيلوف_NAME": "felloff.NAME",
}

IMPORT_MODULES = ['felloff', 'felloff.cli', 'felloff.frontmatter', 'felloff.reader', 'felloff.writer']
IMPORT_CHECK = r"(?<![\w.])(?:felloff)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

FELLOFF_HELP = [
    "# felloff - مكتبة felloff للغة APL",
]

_FELLOFF_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _felloff_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in FELLOFF_CONSTS:
        return FELLOFF_CONSTS[word]
    if word in FELLOFF_FUNCS:
        return FELLOFF_FUNCS[word] + (open_paren or "")
    return match.group(0)


def FELLOFF_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _FELLOFF_TOKEN.sub(_felloff_replace, text)
