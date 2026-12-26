"""مولّد تلقائياً — مكتبة sqlfluff_templater_dbt لـ APL.

مكتبة sqlfluff_templater_dbt للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية sqlfluff_templater_dbt، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

SQLFLUFF_TEMPLATER_DBT_FUNCS = {
    "مكتبة_تيمبلاتير_دبت_إعداد_ارجس": "sqlfluff_templater_dbt.templater.DbtConfigArgs",
    "مكتبة_تيمبلاتير_دبت_تيمبلاتير": "sqlfluff_templater_dbt.templater.DbtTemplater",
    "مكتبة_تيمبلاتير_دبت_تيمبلاتير_إعداد_أزواج": "sqlfluff_templater_dbt.templater.DbtTemplater.config_pairs",
    "مكتبة_تيمبلاتير_دبت_تيمبلاتير_بروسيس": "sqlfluff_templater_dbt.templater.DbtTemplater.process",
    "مكتبة_تيمبلاتير_دبت_تيمبلاتير_تري_سيلينك_دبت_لوجس": "sqlfluff_templater_dbt.templater.DbtTemplater.try_silence_dbt_logs",
    "مكتبة_تيمبلاتير_دبت_تيمبلاتير_تسلسل_فيليس": "sqlfluff_templater_dbt.templater.DbtTemplater.sequence_files",
    "مكتبة_تيمبلاتير_دبت_تيمبلاتير_دبت_إعداد": "sqlfluff_templater_dbt.templater.DbtTemplater.dbt_config",
    "مكتبة_تيمبلاتير_دبت_تيمبلاتير_دبت_سيليكتور_ميثود": "sqlfluff_templater_dbt.templater.DbtTemplater.dbt_selector_method",
    "مكتبة_تيمبلاتير_دبت_تيمبلاتير_دبت_فيرسيون": "sqlfluff_templater_dbt.templater.DbtTemplater.dbt_version",
    "مكتبة_تيمبلاتير_دبت_تيمبلاتير_دبت_فيرسيون_صف": "sqlfluff_templater_dbt.templater.DbtTemplater.dbt_version_tuple",
    "مكتبة_تيمبلاتير_دبت_تيمبلاتير_دبت_كومبيلير": "sqlfluff_templater_dbt.templater.DbtTemplater.dbt_compiler",
    "مكتبة_تيمبلاتير_دبت_تيمبلاتير_دبت_مانيفيست": "sqlfluff_templater_dbt.templater.DbtTemplater.dbt_manifest",
    "مكتبة_تيمبلاتير_دبت_تيمبلاتير_كونيكتيون": "sqlfluff_templater_dbt.templater.DbtTemplater.connection",
    "مكتبة_تيمبلاتير_سنابشوت_يكستينسيون": "sqlfluff_templater_dbt.templater.SnapshotExtension",
    "مكتبة_تيمبلاتير_سنابشوت_يكستينسيون_ريندير": "sqlfluff_templater_dbt.templater.SnapshotExtension.render",
    "مكتبة_تيمبلاتير_هاندل_دبت_يرورس": "sqlfluff_templater_dbt.templater.handle_dbt_errors",
    "مكتبة_تيمبلاتير_هل_دبت_استثناء": "sqlfluff_templater_dbt.templater.is_dbt_exception",
    "مكتبة_جلب_تيمبلاتيرس": "sqlfluff_templater_dbt.get_templaters",
}

SQLFLUFF_TEMPLATER_DBT_CONSTS = {
    "مكتبة_تيمبلاتير_TYPE_تشيكينج": "sqlfluff_templater_dbt.templater.TYPE_CHECKING",
}

IMPORT_MODULES = ['sqlfluff_templater_dbt', 'sqlfluff_templater_dbt.templater']
IMPORT_CHECK = r"(?<![\w.])(?:sqlfluff_templater_dbt)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

SQLFLUFF_TEMPLATER_DBT_HELP = [
    "# sqlfluff_templater_dbt - مكتبة sqlfluff_templater_dbt للغة APL",
]

_SQLFLUFF_TEMPLATER_DBT_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _sqlfluff_templater_dbt_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in SQLFLUFF_TEMPLATER_DBT_CONSTS:
        return SQLFLUFF_TEMPLATER_DBT_CONSTS[word]
    if word in SQLFLUFF_TEMPLATER_DBT_FUNCS:
        return SQLFLUFF_TEMPLATER_DBT_FUNCS[word] + (open_paren or "")
    return match.group(0)


def SQLFLUFF_TEMPLATER_DBT_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _SQLFLUFF_TEMPLATER_DBT_TOKEN.sub(_sqlfluff_templater_dbt_replace, text)
