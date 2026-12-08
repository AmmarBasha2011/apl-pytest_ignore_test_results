# مكتبة pytest_ignore_test_results للغة APL

مكتبة pytest_ignore_test_results للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `pytest_ignore_test_results`.

## التثبيت

```
عمار مكتبة تحميل pytest_ignore_test_results
```

أو من داخل مشروعك:

```apl
استورد pytest_ignore_test_results
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `pytest_ignore_test_results`، فلازم تكون متسطبة:

```
pip install pytest-ignore-test-results
```

## الكلمات اللي بتضيفها

**23 عنصراً عربياً** (الدوال: 16، الثوابت: 7).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `بيتيست_يجنور_تيست_ريسولتس_بلوجين_بيتيست_ادهوكس` | `pytest_ignore_test_results.plugin.pytest_addhooks` | دالة |
| `بيتيست_يجنور_تيست_ريسولتس_بلوجين_بيتيست_ادوبتيون` | `pytest_ignore_test_results.plugin.pytest_addoption` | دالة |
| `بيتيست_يجنور_تيست_ريسولتس_بلوجين_بيتيست_كونفيجور` | `pytest_ignore_test_results.plugin.pytest_configure` | دالة |
| `بيتيست_يجنور_تيست_ريسولتس_بلوجين_بيتيست_ونكونفيجور` | `pytest_ignore_test_results.plugin.pytest_unconfigure` | دالة |
| `بيتيست_يجنور_تيست_ريسولتس_هوكس_بيتيست_كوستوم_تيست_كاس_اسم` | `pytest_ignore_test_results.hooks.pytest_custom_test_case_name` | دالة |
| `بيتيست_يجنور_تيست_ريسولتس_وتيلس_بارس_يجنور_ريسولتس_فيليس` | `pytest_ignore_test_results.utils.parse_ignore_results_files` | دالة |
| `بيتيست_يجنور_تيست_ريسولتس_وتيلس_بارس_يجنور_ريسولتس_ملف` | `pytest_ignore_test_results.utils.parse_ignore_results_file` | دالة |
| `بيتيست_يجنور_تيست_ريسولتس_وتيلس_يكسيت_كود` | `pytest_ignore_test_results.utils.ExitCode` | دالة |
| `بيتيست_يجنور_تيست_ريسولتس_يجنور_ريسولتس_تشيلد_كاس` | `pytest_ignore_test_results.ignore_results.ChildCase` | دالة |
| `بيتيست_يجنور_تيست_ريسولتس_يجنور_ريسولتس_يجنور_تيست_ريسولتس_بلوجين` | `pytest_ignore_test_results.ignore_results.IgnoreTestResultsPlugin` | دالة |
| `بيتيست_يجنور_تيست_ريسولتس_يجنور_ريسولتس_يجنور_تيست_ريسولتس_بلوجين_بيتيست_تيرمينال_سوماري` | `pytest_ignore_test_results.ignore_results.IgnoreTestResultsPlugin.pytest_terminal_summary` | دالة |
| `بيتيست_يجنور_تيست_ريسولتس_يجنور_ريسولتس_يجنور_تيست_ريسولتس_بلوجين_بيتيست_رونتيست_ماكيريبورت` | `pytest_ignore_test_results.ignore_results.IgnoreTestResultsPlugin.pytest_runtest_makereport` | دالة |
| `بيتيست_يجنور_تيست_ريسولتس_يجنور_ريسولتس_يجنور_تيست_ريسولتس_بلوجين_بيتيست_ريبورت_تيستستاتوس` | `pytest_ignore_test_results.ignore_results.IgnoreTestResultsPlugin.pytest_report_teststatus` | دالة |
| `بيتيست_يجنور_تيست_ريسولتس_يجنور_ريسولتس_يجنور_تيست_ريسولتس_بلوجين_بيتيست_سيسيونفينيش` | `pytest_ignore_test_results.ignore_results.IgnoreTestResultsPlugin.pytest_sessionfinish` | دالة |
| `بيتيست_يجنور_تيست_ريسولتس_يجنور_ريسولتس_يجنور_تيست_ريسولتس_بلوجين_مارك_يجنوريد_ريسولتس_ين_جونيت` | `pytest_ignore_test_results.ignore_results.IgnoreTestResultsPlugin.mark_ignored_results_in_junit` | دالة |
| `بيتيست_يجنور_تيست_ريسولتس_يجنور_ريسولتس_يجنور_تيست_ريسولتس_بلوجين_هل_يجنوريد_نتيجة_كاس` | `pytest_ignore_test_results.ignore_results.IgnoreTestResultsPlugin.is_ignored_result_case` | دالة |
| `بيتيست_يجنور_تيست_ريسولتس_وتيلس_يكسيت_كود_NO_TESTS_كوليكتيد` | `pytest_ignore_test_results.utils.ExitCode.NO_TESTS_COLLECTED` | ثابت |
| `بيتيست_يجنور_تيست_ريسولتس_وتيلس_يكسيت_كود_OK` | `pytest_ignore_test_results.utils.ExitCode.OK` | ثابت |
| `بيتيست_يجنور_تيست_ريسولتس_وتيلس_يكسيت_كود_ONLY_يجنور_نتيجة_CASES_فيليد` | `pytest_ignore_test_results.utils.ExitCode.ONLY_IGNORE_RESULT_CASES_FAILED` | ثابت |
| `بيتيست_يجنور_تيست_ريسولتس_وتيلس_يكسيت_كود_TESTS_فيليد` | `pytest_ignore_test_results.utils.ExitCode.TESTS_FAILED` | ثابت |
| `بيتيست_يجنور_تيست_ريسولتس_وتيلس_يكسيت_كود_USAGE_ERROR` | `pytest_ignore_test_results.utils.ExitCode.USAGE_ERROR` | ثابت |
| `بيتيست_يجنور_تيست_ريسولتس_وتيلس_يكسيت_كود_ينتيرنال_ERROR` | `pytest_ignore_test_results.utils.ExitCode.INTERNAL_ERROR` | ثابت |
| `بيتيست_يجنور_تيست_ريسولتس_وتيلس_يكسيت_كود_ينتيروبتيد` | `pytest_ignore_test_results.utils.ExitCode.INTERRUPTED` | ثابت |
