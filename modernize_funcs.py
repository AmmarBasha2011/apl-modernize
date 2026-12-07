"""مولّد تلقائياً — مكتبة modernize لـ APL.

مكتبة libmodernize للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية libmodernize، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

MODERNIZE_FUNCS = {
    "ليبموديرنيز_أضف_فوتور": "libmodernize.add_future",
    "ليبموديرنيز_تاوتش_يمبورت": "libmodernize.touch_import",
    "ليبموديرنيز_تشيك_فوتور_يمبورت": "libmodernize.check_future_import",
    "ليبموديرنيز_فيكسيس_فيكس_اضمم_فيكس_اضمم": "libmodernize.fixes.fix_zip.FixZip",
    "ليبموديرنيز_فيكسيس_فيكس_اضمم_فيكس_اضمم_ترانسفورم": "libmodernize.fixes.fix_zip.FixZip.transform",
    "ليبموديرنيز_فيكسيس_فيكس_افتح_فيكس_افتح": "libmodernize.fixes.fix_open.FixOpen",
    "ليبموديرنيز_فيكسيس_فيكس_افتح_فيكس_افتح_ترانسفورم": "libmodernize.fixes.fix_open.FixOpen.transform",
    "ليبموديرنيز_فيكسيس_فيكس_التالي_فيكس_التالي": "libmodernize.fixes.fix_next.FixNext",
    "ليبموديرنيز_فيكسيس_فيكس_التالي_فيكس_التالي_ترانسفورم": "libmodernize.fixes.fix_next.FixNext.transform",
    "ليبموديرنيز_فيكسيس_فيكس_باسيسترينج_فيكس_باسيسترينج": "libmodernize.fixes.fix_basestring.FixBasestring",
    "ليبموديرنيز_فيكسيس_فيكس_باسيسترينج_فيكس_باسيسترينج_ترانسفورم": "libmodernize.fixes.fix_basestring.FixBasestring.transform",
    "ليبموديرنيز_فيكسيس_فيكس_برينت_فيكس_برينت": "libmodernize.fixes.fix_print.FixPrint",
    "ليبموديرنيز_فيكسيس_فيكس_برينت_فيكس_برينت_ترانسفورم": "libmodernize.fixes.fix_print.FixPrint.transform",
    "ليبموديرنيز_فيكسيس_فيكس_ريس_سيكس_فيكس_ريس_سيكس": "libmodernize.fixes.fix_raise_six.FixRaiseSix",
    "ليبموديرنيز_فيكسيس_فيكس_ريس_سيكس_فيكس_ريس_سيكس_ترانسفورم": "libmodernize.fixes.fix_raise_six.FixRaiseSix.transform",
    "ليبموديرنيز_فيكسيس_فيكس_ريس_فيكس_ريس": "libmodernize.fixes.fix_raise.FixRaise",
    "ليبموديرنيز_فيكسيس_فيكس_صحيح_لونج_صف_فيكس_صحيح_لونج_صف": "libmodernize.fixes.fix_int_long_tuple.FixIntLongTuple",
    "ليبموديرنيز_فيكسيس_فيكس_صحيح_لونج_صف_فيكس_صحيح_لونج_صف_ترانسفورم": "libmodernize.fixes.fix_int_long_tuple.FixIntLongTuple.transform",
    "ليبموديرنيز_فيكسيس_فيكس_صفّي_فيكس_صفّي": "libmodernize.fixes.fix_filter.FixFilter",
    "ليبموديرنيز_فيكسيس_فيكس_صفّي_فيكس_صفّي_ترانسفورم": "libmodernize.fixes.fix_filter.FixFilter.transform",
    "ليبموديرنيز_فيكسيس_فيكس_طبّق_فيكس_طبّق": "libmodernize.fixes.fix_map.FixMap",
    "ليبموديرنيز_فيكسيس_فيكس_طبّق_فيكس_طبّق_ترانسفورم": "libmodernize.fixes.fix_map.FixMap.transform",
    "ليبموديرنيز_فيكسيس_فيكس_قاموس_سيكس_فيكس_قاموس_سيكس": "libmodernize.fixes.fix_dict_six.FixDictSix",
    "ليبموديرنيز_فيكسيس_فيكس_قاموس_سيكس_فيكس_قاموس_سيكس_ترانسفورم": "libmodernize.fixes.fix_dict_six.FixDictSix.transform",
    "ليبموديرنيز_فيكسيس_فيكس_قاموس_سيكس_فيكس_قاموس_سيكس_ترانسفورم_تكرار": "libmodernize.fixes.fix_dict_six.FixDictSix.transform_iter",
    "ليبموديرنيز_فيكسيس_فيكس_قاموس_سيكس_فيكس_قاموس_سيكس_ين_سبيسيال_كونتيكست": "libmodernize.fixes.fix_dict_six.FixDictSix.in_special_context",
    "ليبموديرنيز_فيكسيس_فيكس_كسرانج_سيكس_فيكس_كسرانج_سيكس": "libmodernize.fixes.fix_xrange_six.FixXrangeSix",
    "ليبموديرنيز_فيكسيس_فيكس_كسرانج_سيكس_فيكس_كسرانج_سيكس_ترانسفورم": "libmodernize.fixes.fix_xrange_six.FixXrangeSix.transform",
    "ليبموديرنيز_فيكسيس_فيكس_كلاسيك_ديفيسيون_فيكس_كلاسيك_ديفيسيون": "libmodernize.fixes.fix_classic_division.FixClassicDivision",
    "ليبموديرنيز_فيكسيس_فيكس_كلاسيك_ديفيسيون_فيكس_كلاسيك_ديفيسيون_بدء_تري": "libmodernize.fixes.fix_classic_division.FixClassicDivision.start_tree",
    "ليبموديرنيز_فيكسيس_فيكس_كلاسيك_ديفيسيون_فيكس_كلاسيك_ديفيسيون_ترانسفورم": "libmodernize.fixes.fix_classic_division.FixClassicDivision.transform",
    "ليبموديرنيز_فيكسيس_فيكس_كلاسيك_ديفيسيون_فيكس_كلاسيك_ديفيسيون_طابق": "libmodernize.fixes.fix_classic_division.FixClassicDivision.match",
    "ليبموديرنيز_فيكسيس_فيكس_ملف_فيكس_ملف": "libmodernize.fixes.fix_file.FixFile",
    "ليبموديرنيز_فيكسيس_فيكس_ملف_فيكس_ملف_ترانسفورم": "libmodernize.fixes.fix_file.FixFile.transform",
    "ليبموديرنيز_فيكسيس_فيكس_ميتاكلاس_احذف_تريلينج_نيولين": "libmodernize.fixes.fix_metaclass.remove_trailing_newline",
    "ليبموديرنيز_فيكسيس_فيكس_ميتاكلاس_جد_ميتاس": "libmodernize.fixes.fix_metaclass.find_metas",
    "ليبموديرنيز_فيكسيس_فيكس_ميتاكلاس_فيكس_ميتاكلاس": "libmodernize.fixes.fix_metaclass.FixMetaclass",
    "ليبموديرنيز_فيكسيس_فيكس_ميتاكلاس_فيكس_ميتاكلاس_ترانسفورم": "libmodernize.fixes.fix_metaclass.FixMetaclass.transform",
    "ليبموديرنيز_فيكسيس_فيكس_ميتاكلاس_فيكسوب_بارس_تري": "libmodernize.fixes.fix_metaclass.fixup_parse_tree",
    "ليبموديرنيز_فيكسيس_فيكس_ميتاكلاس_فيكسوب_سيمبل_ستمت": "libmodernize.fixes.fix_metaclass.fixup_simple_stmt",
    "ليبموديرنيز_فيكسيس_فيكس_ميتاكلاس_فيكسوب_يندينت": "libmodernize.fixes.fix_metaclass.fixup_indent",
    "ليبموديرنيز_فيكسيس_فيكس_ميتاكلاس_يملك_ميتاكلاس": "libmodernize.fixes.fix_metaclass.has_metaclass",
    "ليبموديرنيز_فيكسيس_فيكس_ورليب_سيكس_بويلد_باتيرن": "libmodernize.fixes.fix_urllib_six.build_pattern",
    "ليبموديرنيز_فيكسيس_فيكس_ورليب_سيكس_فيكس_ورليب_سيكس": "libmodernize.fixes.fix_urllib_six.FixUrllibSix",
    "ليبموديرنيز_فيكسيس_فيكس_ورليب_سيكس_فيكس_ورليب_سيكس_بويلد_باتيرن": "libmodernize.fixes.fix_urllib_six.FixUrllibSix.build_pattern",
    "ليبموديرنيز_فيكسيس_فيكس_ورليب_سيكس_فيكس_ورليب_سيكس_ترانسفورم": "libmodernize.fixes.fix_urllib_six.FixUrllibSix.transform",
    "ليبموديرنيز_فيكسيس_فيكس_ورليب_سيكس_فيكس_ورليب_سيكس_ترانسفورم_دوت": "libmodernize.fixes.fix_urllib_six.FixUrllibSix.transform_dot",
    "ليبموديرنيز_فيكسيس_فيكس_ورليب_سيكس_فيكس_ورليب_سيكس_ترانسفورم_ميمبير": "libmodernize.fixes.fix_urllib_six.FixUrllibSix.transform_member",
    "ليبموديرنيز_فيكسيس_فيكس_ورليب_سيكس_فيكس_ورليب_سيكس_ترانسفورم_يمبورت": "libmodernize.fixes.fix_urllib_six.FixUrllibSix.transform_import",
    "ليبموديرنيز_فيكسيس_فيكس_ونيتشر_فيكس_ونيتشر": "libmodernize.fixes.fix_unichr.FixUnichr",
    "ليبموديرنيز_فيكسيس_فيكس_ونيتشر_فيكس_ونيتشر_ترانسفورم": "libmodernize.fixes.fix_unichr.FixUnichr.transform",
    "ليبموديرنيز_فيكسيس_فيكس_ونيكود_فوتور_فيكس_ونيكود_فوتور": "libmodernize.fixes.fix_unicode_future.FixUnicodeFuture",
    "ليبموديرنيز_فيكسيس_فيكس_ونيكود_فوتور_فيكس_ونيكود_فوتور_ترانسفورم": "libmodernize.fixes.fix_unicode_future.FixUnicodeFuture.transform",
    "ليبموديرنيز_فيكسيس_فيكس_ونيكود_فيكس_ونيكود": "libmodernize.fixes.fix_unicode.FixUnicode",
    "ليبموديرنيز_فيكسيس_فيكس_ونيكود_فيكس_ونيكود_ترانسفورم": "libmodernize.fixes.fix_unicode.FixUnicode.transform",
    "ليبموديرنيز_فيكسيس_فيكس_ونيكود_نوع_فيكس_ونيكود_نوع": "libmodernize.fixes.fix_unicode_type.FixUnicodeType",
    "ليبموديرنيز_فيكسيس_فيكس_ونيكود_نوع_فيكس_ونيكود_نوع_ترانسفورم": "libmodernize.fixes.fix_unicode_type.FixUnicodeType.transform",
    "ليبموديرنيز_فيكسيس_فيكس_يتيرتولس_سيكس_فيكس_يتيرتولس_سيكس": "libmodernize.fixes.fix_itertools_six.FixItertoolsSix",
    "ليبموديرنيز_فيكسيس_فيكس_يتيرتولس_سيكس_فيكس_يتيرتولس_سيكس_ترانسفورم": "libmodernize.fixes.fix_itertools_six.FixItertoolsSix.transform",
    "ليبموديرنيز_فيكسيس_فيكس_يتيرتولس_يمبورتس_سيكس_فيكس_يتيرتولس_يمبورتس_سيكس": "libmodernize.fixes.fix_itertools_imports_six.FixItertoolsImportsSix",
    "ليبموديرنيز_فيكسيس_فيكس_يتيرتولس_يمبورتس_سيكس_فيكس_يتيرتولس_يمبورتس_سيكس_ترانسفورم": "libmodernize.fixes.fix_itertools_imports_six.FixItertoolsImportsSix.transform",
    "ليبموديرنيز_فيكسيس_فيكس_يمبورت_فيكس_يمبورت": "libmodernize.fixes.fix_import.FixImport",
    "ليبموديرنيز_فيكسيس_فيكس_يمبورت_فيكس_يمبورت_ترانسفورم": "libmodernize.fixes.fix_import.FixImport.transform",
    "ليبموديرنيز_فيكسيس_فيكس_يمبورتس_سيكس_فيكس_يمبورتس_سيكس": "libmodernize.fixes.fix_imports_six.FixImportsSix",
    "ليبموديرنيز_فيكسيس_فيكس_ينبوت_سيكس_فيكس_ينبوت_سيكس": "libmodernize.fixes.fix_input_six.FixInputSix",
    "ليبموديرنيز_فيكسيس_فيكس_ينبوت_سيكس_فيكس_ينبوت_سيكس_ترانسفورم": "libmodernize.fixes.fix_input_six.FixInputSix.transform",
    "ليبموديرنيز_مين_فورمات_وساج": "libmodernize.main.format_usage",
    "ليبموديرنيز_مين_مين": "libmodernize.main.main",
    "ليبموديرنيز_هل_ليستكومب": "libmodernize.is_listcomp",
}

MODERNIZE_CONSTS = {
    "ليبموديرنيز_فيكسيس_فيكس_افتح_فيكس_افتح_باتيرن": "libmodernize.fixes.fix_open.FixOpen.PATTERN",
    "ليبموديرنيز_فيكسيس_فيكس_التالي_فيكس_التالي_باتيرن": "libmodernize.fixes.fix_next.FixNext.PATTERN",
    "ليبموديرنيز_فيكسيس_فيكس_باسيسترينج_فيكس_باسيسترينج_باتيرن": "libmodernize.fixes.fix_basestring.FixBasestring.PATTERN",
    "ليبموديرنيز_فيكسيس_فيكس_ريس_سيكس_فيكس_ريس_سيكس_باتيرن": "libmodernize.fixes.fix_raise_six.FixRaiseSix.PATTERN",
    "ليبموديرنيز_فيكسيس_فيكس_ريس_فيكس_ريس_باتيرن": "libmodernize.fixes.fix_raise.FixRaise.PATTERN",
    "ليبموديرنيز_فيكسيس_فيكس_صحيح_لونج_صف_فيكس_صحيح_لونج_صف_باتيرن": "libmodernize.fixes.fix_int_long_tuple.FixIntLongTuple.PATTERN",
    "ليبموديرنيز_فيكسيس_فيكس_كلاسيك_ديفيسيون_فيكس_كلاسيك_ديفيسيون_باتيرن": "libmodernize.fixes.fix_classic_division.FixClassicDivision.PATTERN",
    "ليبموديرنيز_فيكسيس_فيكس_ملف_فيكس_ملف_باتيرن": "libmodernize.fixes.fix_file.FixFile.PATTERN",
    "ليبموديرنيز_فيكسيس_فيكس_ميتاكلاس_فيكس_ميتاكلاس_باتيرن": "libmodernize.fixes.fix_metaclass.FixMetaclass.PATTERN",
    "ليبموديرنيز_فيكسيس_فيكس_ونيتشر_فيكس_ونيتشر_باتيرن": "libmodernize.fixes.fix_unichr.FixUnichr.PATTERN",
    "ليبموديرنيز_فيكسيس_فيكس_ونيكود_فيكس_ونيكود_باتيرن": "libmodernize.fixes.fix_unicode.FixUnicode.PATTERN",
    "ليبموديرنيز_فيكسيس_فيكس_ونيكود_نوع_فيكس_ونيكود_نوع_باتيرن": "libmodernize.fixes.fix_unicode_type.FixUnicodeType.PATTERN",
    "ليبموديرنيز_فيكسيس_فيكس_يتيرتولس_سيكس_فيكس_يتيرتولس_سيكس_باتيرن": "libmodernize.fixes.fix_itertools_six.FixItertoolsSix.PATTERN",
    "ليبموديرنيز_فيكسيس_فيكس_يتيرتولس_يمبورتس_سيكس_فيكس_يتيرتولس_يمبورتس_سيكس_باتيرن": "libmodernize.fixes.fix_itertools_imports_six.FixItertoolsImportsSix.PATTERN",
    "ليبموديرنيز_فيكسيس_فيكس_ينبوت_سيكس_فيكس_ينبوت_سيكس_باتيرن": "libmodernize.fixes.fix_input_six.FixInputSix.PATTERN",
}

IMPORT_MODULES = ['libmodernize', 'libmodernize.fixes.fix_basestring', 'libmodernize.fixes.fix_classic_division', 'libmodernize.fixes.fix_dict_six', 'libmodernize.fixes.fix_file', 'libmodernize.fixes.fix_filter', 'libmodernize.fixes.fix_import', 'libmodernize.fixes.fix_imports_six', 'libmodernize.fixes.fix_input_six', 'libmodernize.fixes.fix_int_long_tuple', 'libmodernize.fixes.fix_itertools_imports_six', 'libmodernize.fixes.fix_itertools_six', 'libmodernize.fixes.fix_map', 'libmodernize.fixes.fix_metaclass', 'libmodernize.fixes.fix_next', 'libmodernize.fixes.fix_open', 'libmodernize.fixes.fix_print', 'libmodernize.fixes.fix_raise', 'libmodernize.fixes.fix_raise_six', 'libmodernize.fixes.fix_unichr', 'libmodernize.fixes.fix_unicode', 'libmodernize.fixes.fix_unicode_future', 'libmodernize.fixes.fix_unicode_type', 'libmodernize.fixes.fix_urllib_six', 'libmodernize.fixes.fix_xrange_six', 'libmodernize.fixes.fix_zip', 'libmodernize.main']
IMPORT_CHECK = r"(?<![\w.])(?:libmodernize)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

MODERNIZE_HELP = [
    "# modernize - مكتبة libmodernize للغة APL",
]

_MODERNIZE_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _modernize_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in MODERNIZE_CONSTS:
        return MODERNIZE_CONSTS[word]
    if word in MODERNIZE_FUNCS:
        return MODERNIZE_FUNCS[word] + (open_paren or "")
    return match.group(0)


def MODERNIZE_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _MODERNIZE_TOKEN.sub(_modernize_replace, text)
