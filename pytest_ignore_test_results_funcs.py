"""مولّد تلقائياً — مكتبة pytest_ignore_test_results لـ APL.

مكتبة pytest_ignore_test_results للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية pytest_ignore_test_results، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PYTEST_IGNORE_TEST_RESULTS_FUNCS = {
    "بيتيست_يجنور_تيست_ريسولتس_بلوجين_بيتيست_ادهوكس": "pytest_ignore_test_results.plugin.pytest_addhooks",
    "بيتيست_يجنور_تيست_ريسولتس_بلوجين_بيتيست_ادوبتيون": "pytest_ignore_test_results.plugin.pytest_addoption",
    "بيتيست_يجنور_تيست_ريسولتس_بلوجين_بيتيست_كونفيجور": "pytest_ignore_test_results.plugin.pytest_configure",
    "بيتيست_يجنور_تيست_ريسولتس_بلوجين_بيتيست_ونكونفيجور": "pytest_ignore_test_results.plugin.pytest_unconfigure",
    "بيتيست_يجنور_تيست_ريسولتس_هوكس_بيتيست_كوستوم_تيست_كاس_اسم": "pytest_ignore_test_results.hooks.pytest_custom_test_case_name",
    "بيتيست_يجنور_تيست_ريسولتس_وتيلس_بارس_يجنور_ريسولتس_فيليس": "pytest_ignore_test_results.utils.parse_ignore_results_files",
    "بيتيست_يجنور_تيست_ريسولتس_وتيلس_بارس_يجنور_ريسولتس_ملف": "pytest_ignore_test_results.utils.parse_ignore_results_file",
    "بيتيست_يجنور_تيست_ريسولتس_وتيلس_يكسيت_كود": "pytest_ignore_test_results.utils.ExitCode",
    "بيتيست_يجنور_تيست_ريسولتس_يجنور_ريسولتس_تشيلد_كاس": "pytest_ignore_test_results.ignore_results.ChildCase",
    "بيتيست_يجنور_تيست_ريسولتس_يجنور_ريسولتس_يجنور_تيست_ريسولتس_بلوجين": "pytest_ignore_test_results.ignore_results.IgnoreTestResultsPlugin",
    "بيتيست_يجنور_تيست_ريسولتس_يجنور_ريسولتس_يجنور_تيست_ريسولتس_بلوجين_بيتيست_تيرمينال_سوماري": "pytest_ignore_test_results.ignore_results.IgnoreTestResultsPlugin.pytest_terminal_summary",
    "بيتيست_يجنور_تيست_ريسولتس_يجنور_ريسولتس_يجنور_تيست_ريسولتس_بلوجين_بيتيست_رونتيست_ماكيريبورت": "pytest_ignore_test_results.ignore_results.IgnoreTestResultsPlugin.pytest_runtest_makereport",
    "بيتيست_يجنور_تيست_ريسولتس_يجنور_ريسولتس_يجنور_تيست_ريسولتس_بلوجين_بيتيست_ريبورت_تيستستاتوس": "pytest_ignore_test_results.ignore_results.IgnoreTestResultsPlugin.pytest_report_teststatus",
    "بيتيست_يجنور_تيست_ريسولتس_يجنور_ريسولتس_يجنور_تيست_ريسولتس_بلوجين_بيتيست_سيسيونفينيش": "pytest_ignore_test_results.ignore_results.IgnoreTestResultsPlugin.pytest_sessionfinish",
    "بيتيست_يجنور_تيست_ريسولتس_يجنور_ريسولتس_يجنور_تيست_ريسولتس_بلوجين_مارك_يجنوريد_ريسولتس_ين_جونيت": "pytest_ignore_test_results.ignore_results.IgnoreTestResultsPlugin.mark_ignored_results_in_junit",
    "بيتيست_يجنور_تيست_ريسولتس_يجنور_ريسولتس_يجنور_تيست_ريسولتس_بلوجين_هل_يجنوريد_نتيجة_كاس": "pytest_ignore_test_results.ignore_results.IgnoreTestResultsPlugin.is_ignored_result_case",
}

PYTEST_IGNORE_TEST_RESULTS_CONSTS = {
    "بيتيست_يجنور_تيست_ريسولتس_وتيلس_يكسيت_كود_NO_TESTS_كوليكتيد": "pytest_ignore_test_results.utils.ExitCode.NO_TESTS_COLLECTED",
    "بيتيست_يجنور_تيست_ريسولتس_وتيلس_يكسيت_كود_OK": "pytest_ignore_test_results.utils.ExitCode.OK",
    "بيتيست_يجنور_تيست_ريسولتس_وتيلس_يكسيت_كود_ONLY_يجنور_نتيجة_CASES_فيليد": "pytest_ignore_test_results.utils.ExitCode.ONLY_IGNORE_RESULT_CASES_FAILED",
    "بيتيست_يجنور_تيست_ريسولتس_وتيلس_يكسيت_كود_TESTS_فيليد": "pytest_ignore_test_results.utils.ExitCode.TESTS_FAILED",
    "بيتيست_يجنور_تيست_ريسولتس_وتيلس_يكسيت_كود_USAGE_ERROR": "pytest_ignore_test_results.utils.ExitCode.USAGE_ERROR",
    "بيتيست_يجنور_تيست_ريسولتس_وتيلس_يكسيت_كود_ينتيرنال_ERROR": "pytest_ignore_test_results.utils.ExitCode.INTERNAL_ERROR",
    "بيتيست_يجنور_تيست_ريسولتس_وتيلس_يكسيت_كود_ينتيروبتيد": "pytest_ignore_test_results.utils.ExitCode.INTERRUPTED",
}

IMPORT_MODULES = ['pytest_ignore_test_results', 'pytest_ignore_test_results.hooks', 'pytest_ignore_test_results.ignore_results', 'pytest_ignore_test_results.plugin', 'pytest_ignore_test_results.utils']
IMPORT_CHECK = r"(?<![\w.])(?:pytest_ignore_test_results)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PYTEST_IGNORE_TEST_RESULTS_HELP = [
    "# pytest_ignore_test_results - مكتبة pytest_ignore_test_results للغة APL",
]

_PYTEST_IGNORE_TEST_RESULTS_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pytest_ignore_test_results_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PYTEST_IGNORE_TEST_RESULTS_CONSTS:
        return PYTEST_IGNORE_TEST_RESULTS_CONSTS[word]
    if word in PYTEST_IGNORE_TEST_RESULTS_FUNCS:
        return PYTEST_IGNORE_TEST_RESULTS_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PYTEST_IGNORE_TEST_RESULTS_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PYTEST_IGNORE_TEST_RESULTS_TOKEN.sub(_pytest_ignore_test_results_replace, text)
