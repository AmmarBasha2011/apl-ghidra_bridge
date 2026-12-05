"""مولّد تلقائياً — مكتبة ghidra_bridge لـ APL.

مكتبة ghidra_bridge للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية ghidra_bridge، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

GHIDRA_BRIDGE_FUNCS = {
    "غيدرا_بريدج_تيست_غيدرا_بريدج_تيست_غيدرا_بريدج": "ghidra_bridge.test_ghidra_bridge.TestGhidraBridge",
    "غيدرا_بريدج_تيست_غيدرا_بريدج_تيست_غيدرا_بريدج_تيست_ادريس_كومباريسون": "ghidra_bridge.test_ghidra_bridge.TestGhidraBridge.test_address_comparison",
    "غيدرا_بريدج_تيست_غيدرا_بريدج_تيست_غيدرا_بريدج_تيست_اري_كريتيون_ويثاوت_فورسيد_ونيكود": "ghidra_bridge.test_ghidra_bridge.TestGhidraBridge.test_array_creation_without_forced_unicode",
    "غيدرا_بريدج_تيست_غيدرا_بريدج_تيست_غيدرا_بريدج_تيست_جاري": "ghidra_bridge.test_ghidra_bridge.TestGhidraBridge.test_jarray",
    "غيدرا_بريدج_تيست_غيدرا_بريدج_تيست_غيدرا_بريدج_تيست_جافا_يكسيبتيونس_استدعاء": "ghidra_bridge.test_ghidra_bridge.TestGhidraBridge.test_java_exceptions_call",
    "غيدرا_بريدج_تيست_غيدرا_بريدج_تيست_غيدرا_بريدج_تيست_جافا_يكسيبتيونس_يكسيك": "ghidra_bridge.test_ghidra_bridge.TestGhidraBridge.test_java_exceptions_exec",
    "غيدرا_بريدج_تيست_غيدرا_بريدج_تيست_غيدرا_بريدج_تيست_ريدم_ريموت_يفال_يكسامبل": "ghidra_bridge.test_ghidra_bridge.TestGhidraBridge.test_readme_remote_eval_example",
    "غيدرا_بريدج_تيست_غيدرا_بريدج_تيست_غيدرا_بريدج_تيست_ريدم_ريموت_يفال_يكسامبل_باكومبات": "ghidra_bridge.test_ghidra_bridge.TestGhidraBridge.test_readme_remote_eval_example_backcompat",
    "غيدرا_بريدج_تيست_غيدرا_بريدج_تيست_غيدرا_بريدج_تيست_ميموري_كالابل_يتيرابل": "ghidra_bridge.test_ghidra_bridge.TestGhidraBridge.test_memory_callable_iterable",
    "غيدرا_بريدج_تيست_غيدرا_بريدج_تيست_غيدرا_بريدج_تيست_ناميسباك_كلينوب": "ghidra_bridge.test_ghidra_bridge.TestGhidraBridge.test_namespace_cleanup",
    "غيدرا_بريدج_تيست_غيدرا_بريدج_تيست_غيدرا_بريدج_تيست_ناميسباك_كلينوب_ويث_ينتيراكتيف": "ghidra_bridge.test_ghidra_bridge.TestGhidraBridge.test_namespace_cleanup_with_interactive",
    "غيدرا_بريدج_تيست_غيدرا_بريدج_تيست_غيدرا_بريدج_تيست_نص_جافاباكاج": "ghidra_bridge.test_ghidra_bridge.TestGhidraBridge.test_str_javapackage",
    "غيدرا_بريدج_تيست_غيدرا_بريدج_تيست_غيدرا_بريدج_تيست_نون_ينتيراكتيف_كورينت_ادريس": "ghidra_bridge.test_ghidra_bridge.TestGhidraBridge.test_non_interactive_currentAddress",
    "غيدرا_بريدج_تيست_غيدرا_بريدج_تيست_غيدرا_بريدج_تيست_هوك_يمبورت": "ghidra_bridge.test_ghidra_bridge.TestGhidraBridge.test_hook_import",
    "غيدرا_بريدج_تيست_غيدرا_بريدج_تيست_غيدرا_بريدج_تيست_يسينستانك_فيكس": "ghidra_bridge.test_ghidra_bridge.TestGhidraBridge.test_isinstance_fix",
    "غيدرا_بريدج_تيست_غيدرا_بريدج_تيست_غيدرا_بريدج_تيست_ينتيراكتيف_جلب_حالة_فيكس": "ghidra_bridge.test_ghidra_bridge.TestGhidraBridge.test_interactive_getState_fix",
    "غيدرا_بريدج_تيست_غيدرا_بريدج_تيست_غيدرا_بريدج_تيست_ينتيراكتيف_كورينت_ادريس": "ghidra_bridge.test_ghidra_bridge.TestGhidraBridge.test_interactive_currentAddress",
    "غيدرا_بريدج_سيرفير_يكسامبل_بي_3_فروم_غيدرا_بريدج_شغّل_سكريبت": "ghidra_bridge.server.example_py3_from_ghidra_bridge.run_script",
    "غيدرا_بريدج_غيدرا_بريدج_جلب_ليستينج_بانيل": "ghidra_bridge.ghidra_bridge.get_listing_panel",
    "غيدرا_بريدج_غيدرا_بريدج_غيدرا_بريدج": "ghidra_bridge.ghidra_bridge.GhidraBridge",
    "غيدرا_بريدج_غيدرا_بريدج_غيدرا_بريدج_جلب_جافا_ابي": "ghidra_bridge.ghidra_bridge.GhidraBridge.get_java_api",
    "غيدرا_بريدج_غيدرا_بريدج_غيدرا_بريدج_جلب_غيدرا_ابي": "ghidra_bridge.ghidra_bridge.GhidraBridge.get_ghidra_api",
    "غيدرا_بريدج_غيدرا_بريدج_غيدرا_بريدج_جلب_فلات_ابي": "ghidra_bridge.ghidra_bridge.GhidraBridge.get_flat_api",
    "غيدرا_بريدج_غيدرا_بريدج_غيدرا_بريدج_ونلود_فلات_ابي": "ghidra_bridge.ghidra_bridge.GhidraBridge.unload_flat_api",
}

GHIDRA_BRIDGE_CONSTS = {
    "غيدرا_بريدج_سيرفير_غيدرا_بريدج_بورت_افتراضي_سيرفير_PORT": "ghidra_bridge.server.ghidra_bridge_port.DEFAULT_SERVER_PORT",
    "غيدرا_بريدج_غيدرا_بريدج_افتراضي_سيرفير_PORT": "ghidra_bridge.ghidra_bridge.DEFAULT_SERVER_PORT",
    "غيدرا_بريدج_غيدرا_بريدج_غيدرا_بريدج_ناميسباك_TRACK": "ghidra_bridge.ghidra_bridge.GHIDRA_BRIDGE_NAMESPACE_TRACK",
}

IMPORT_MODULES = ['ghidra_bridge', 'ghidra_bridge.ghidra_bridge', 'ghidra_bridge.server.example_py3_from_ghidra_bridge', 'ghidra_bridge.server.ghidra_bridge_port', 'ghidra_bridge.test_ghidra_bridge']
IMPORT_CHECK = r"(?<![\w.])(?:ghidra_bridge)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

GHIDRA_BRIDGE_HELP = [
    "# ghidra_bridge - مكتبة ghidra_bridge للغة APL",
]

_GHIDRA_BRIDGE_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _ghidra_bridge_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in GHIDRA_BRIDGE_CONSTS:
        return GHIDRA_BRIDGE_CONSTS[word]
    if word in GHIDRA_BRIDGE_FUNCS:
        return GHIDRA_BRIDGE_FUNCS[word] + (open_paren or "")
    return match.group(0)


def GHIDRA_BRIDGE_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _GHIDRA_BRIDGE_TOKEN.sub(_ghidra_bridge_replace, text)
