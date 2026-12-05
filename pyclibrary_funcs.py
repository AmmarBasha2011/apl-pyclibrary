"""مولّد تلقائياً — مكتبة pyclibrary لـ APL.

مكتبة pyclibrary للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية pyclibrary، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PYCLIBRARY_FUNCS = {
    "بيكليبراري_باكيندس_جلب_ليبراري_مسار": "pyclibrary.backends.get_library_path",
    "بيكليبراري_باكيندس_كتيبيس_C_أنواع_C_ليبراري": "pyclibrary.backends.ctypes.CTypesCLibrary",
    "بيكليبراري_باكيندس_كتيبيس_جلب_ليبراري_مسار": "pyclibrary.backends.ctypes.get_library_path",
    "بيكليبراري_باكيندس_كتيبيس_ماك_ميس": "pyclibrary.backends.ctypes.make_mess",
    "بيكليبراري_باكيندس_كتيبيس_يدينتيفي_ليبراري": "pyclibrary.backends.ctypes.identify_library",
    "بيكليبراري_باكيندس_كتيبيس_ينيت_كليبراري": "pyclibrary.backends.ctypes.init_clibrary",
    "بيكليبراري_باكيندس_يدينتيفي_ليبراري": "pyclibrary.backends.identify_library",
    "بيكليبراري_باكيندس_ينيت_ليبراريس": "pyclibrary.backends.init_libraries",
    "بيكليبراري_ثيردبارتي_جد_ليبراري_ديفين_جد_ليباري": "pyclibrary.thirdparty.find_library.define_find_libary",
    "بيكليبراري_ك_بارسير_C_بارسير": "pyclibrary.c_parser.CParser",
    "بيكليبراري_ك_بارسير_C_بارسير_أضف_ديف": "pyclibrary.c_parser.CParser.add_def",
    "بيكليبراري_ك_بارسير_C_بارسير_احذف_كومينتس": "pyclibrary.c_parser.CParser.remove_comments",
    "بيكليبراري_ك_بارسير_C_بارسير_اكتب_ذاكرة_مؤقتة": "pyclibrary.c_parser.CParser.write_cache",
    "بيكليبراري_ك_بارسير_C_بارسير_بارس_ديفس": "pyclibrary.c_parser.CParser.parse_defs",
    "بيكليبراري_ك_بارسير_C_بارسير_باكينج_عند": "pyclibrary.c_parser.CParser.packing_at",
    "بيكليبراري_ك_بارسير_C_بارسير_بروسيس_تيبيديف": "pyclibrary.c_parser.CParser.process_typedef",
    "بيكليبراري_ك_بارسير_C_بارسير_بروسيس_ديكلاراتور": "pyclibrary.c_parser.CParser.process_declarator",
    "بيكليبراري_ك_بارسير_C_بارسير_بروسيس_ستروكت": "pyclibrary.c_parser.CParser.process_struct",
    "بيكليبراري_ك_بارسير_C_بارسير_بروسيس_فاريابل": "pyclibrary.c_parser.CParser.process_variable",
    "بيكليبراري_ك_بارسير_C_بارسير_بروسيس_فونكتيون": "pyclibrary.c_parser.CParser.process_function",
    "بيكليبراري_ك_بارسير_C_بارسير_بروسيس_كل": "pyclibrary.c_parser.CParser.process_all",
    "بيكليبراري_ك_بارسير_C_بارسير_بروسيس_ماكرو_ديفن": "pyclibrary.c_parser.CParser.process_macro_defn",
    "بيكليبراري_ك_بارسير_C_بارسير_بروسيس_نوع": "pyclibrary.c_parser.CParser.process_type",
    "بيكليبراري_ك_بارسير_C_بارسير_بروسيس_ينوم": "pyclibrary.c_parser.CParser.process_enum",
    "بيكليبراري_ك_بارسير_C_بارسير_بريبروسيس": "pyclibrary.c_parser.CParser.preprocess",
    "بيكليبراري_ك_بارسير_C_بارسير_برينت_كل": "pyclibrary.c_parser.CParser.print_all",
    "بيكليبراري_ك_بارسير_C_بارسير_بويلد_بارسير": "pyclibrary.c_parser.CParser.build_parser",
    "بيكليبراري_ك_بارسير_C_بارسير_جد": "pyclibrary.c_parser.CParser.find",
    "بيكليبراري_ك_بارسير_C_بارسير_جد_نص": "pyclibrary.c_parser.CParser.find_text",
    "بيكليبراري_ك_بارسير_C_بارسير_جد_هيديرس": "pyclibrary.c_parser.CParser.find_headers",
    "بيكليبراري_ك_بارسير_C_بارسير_حمّل_ذاكرة_مؤقتة": "pyclibrary.c_parser.CParser.load_cache",
    "بيكليبراري_ك_بارسير_C_بارسير_حمّل_ملف": "pyclibrary.c_parser.CParser.load_file",
    "بيكليبراري_ك_بارسير_C_بارسير_ريم_ديف": "pyclibrary.c_parser.CParser.rem_def",
    "بيكليبراري_ك_بارسير_C_بارسير_كومبيل_فن_ماكرو": "pyclibrary.c_parser.CParser.compile_fn_macro",
    "بيكليبراري_ك_بارسير_C_بارسير_هل_فوند_نوع": "pyclibrary.c_parser.CParser.is_fund_type",
    "بيكليبراري_ك_بارسير_C_بارسير_يفال": "pyclibrary.c_parser.CParser.eval",
    "بيكليبراري_ك_بارسير_C_بارسير_يفال_بريبروسيسور_يكسبر": "pyclibrary.c_parser.CParser.eval_preprocessor_expr",
    "بيكليبراري_ك_بارسير_C_بارسير_يفال_نوع": "pyclibrary.c_parser.CParser.eval_type",
    "بيكليبراري_ك_بارسير_C_بارسير_يفال_يكسبر": "pyclibrary.c_parser.CParser.eval_expr",
    "بيكليبراري_ك_بارسير_C_بارسير_يكسباند_فن_ماكرو": "pyclibrary.c_parser.CParser.expand_fn_macro",
    "بيكليبراري_ك_بارسير_C_بارسير_يكسباند_ماكروس": "pyclibrary.c_parser.CParser.expand_macros",
    "بيكليبراري_ك_بارسير_C_بارسير_يمبورت_قاموس": "pyclibrary.c_parser.CParser.import_dict",
    "بيكليبراري_ك_بارسير_اتحاد": "pyclibrary.c_parser.Union",
    "بيكليبراري_ك_بارسير_برينت_بارس_ريسولتس": "pyclibrary.c_parser.print_parse_results",
    "بيكليبراري_ك_بارسير_ريكومبين": "pyclibrary.c_parser.recombine",
    "بيكليبراري_ك_بارسير_ستروكت": "pyclibrary.c_parser.Struct",
    "بيكليبراري_ك_بارسير_سطّح": "pyclibrary.c_parser.flatten",
    "بيكليبراري_ك_بارسير_كول": "pyclibrary.c_parser.kwl",
    "بيكليبراري_ك_بارسير_كومباوند": "pyclibrary.c_parser.Compound",
    "بيكليبراري_ك_بارسير_نوع": "pyclibrary.c_parser.Type",
    "بيكليبراري_ك_بارسير_نوع_أضف_كومباتيبيليتي_هاك": "pyclibrary.c_parser.Type.add_compatibility_hack",
    "بيكليبراري_ك_بارسير_نوع_احذف_كومباتيبيليتي_هاك": "pyclibrary.c_parser.Type.remove_compatibility_hack",
    "بيكليبراري_ك_بارسير_نوع_هل_فوند_نوع": "pyclibrary.c_parser.Type.is_fund_type",
    "بيكليبراري_ك_بارسير_نوع_يفال": "pyclibrary.c_parser.Type.eval",
    "بيكليبراري_ك_بارسير_وين_ديفس": "pyclibrary.c_parser.win_defs",
    "بيكليبراري_ك_بارسير_ينوم": "pyclibrary.c_parser.Enum",
    "بيكليبراري_ك_ليبراري_C_فونكتيون": "pyclibrary.c_library.CFunction",
    "بيكليبراري_ك_ليبراري_C_فونكتيون_ارج_ك_نوع": "pyclibrary.c_library.CFunction.arg_c_type",
    "بيكليبراري_ك_ليبراري_C_فونكتيون_بريتي_سيجناتور": "pyclibrary.c_library.CFunction.pretty_signature",
    "بيكليبراري_ك_ليبراري_C_ليبراري": "pyclibrary.c_library.CLibrary",
    "بيكليبراري_ك_ليبراري_C_ليبراري_ميتا": "pyclibrary.c_library.CLibraryMeta",
    "بيكليبراري_ك_ليبراري_استدعاء_نتيجة": "pyclibrary.c_library.CallResult",
    "بيكليبراري_ك_ليبراري_استدعاء_نتيجة_اوتو": "pyclibrary.c_library.CallResult.auto",
    "بيكليبراري_ك_ليبراري_استدعاء_نتيجة_جد_ارج": "pyclibrary.c_library.CallResult.find_arg",
    "بيكليبراري_ك_ليبراري_بويلد_اري": "pyclibrary.c_library.build_array",
    "بيكليبراري_ك_ليبراري_كاست_إلى": "pyclibrary.c_library.cast_to",
    "بيكليبراري_ك_ليبراري_ماك_ميس": "pyclibrary.c_library.make_mess",
    "بيكليبراري_وتيلس_أضف_ليبراري_لوكاتيونس": "pyclibrary.utils.add_library_locations",
    "بيكليبراري_وتيلس_أضف_هيدير_لوكاتيونس": "pyclibrary.utils.add_header_locations",
    "بيكليبراري_وتيلس_تشيك_اوتبوت": "pyclibrary.utils.check_output",
    "بيكليبراري_وتيلس_جد_ليبراري": "pyclibrary.utils.find_library",
    "بيكليبراري_وتيلس_جد_هيدير": "pyclibrary.utils.find_header",
    "بيكليبراري_وتيلس_جلب_ارتش": "pyclibrary.utils.get_arch",
    "بيكليبراري_وتيلس_جلب_شاريد_ليبراري_ارتش": "pyclibrary.utils.get_shared_library_arch",
    "بيكليبراري_وتيلس_ليبراري_مسار": "pyclibrary.utils.LibraryPath",
    "بيكليبراري_يرورس_بي_C_ليب_خطأ": "pyclibrary.errors.PyCLibError",
    "بيكليبراري_يرورس_ديفينيتيون_خطأ": "pyclibrary.errors.DefinitionError",
}

PYCLIBRARY_CONSTS = {
}

IMPORT_MODULES = ['pyclibrary', 'pyclibrary.backends', 'pyclibrary.backends.ctypes', 'pyclibrary.c_library', 'pyclibrary.c_parser', 'pyclibrary.errors', 'pyclibrary.init', 'pyclibrary.thirdparty.find_library', 'pyclibrary.utils']
IMPORT_CHECK = r"(?<![\w.])(?:pyclibrary)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PYCLIBRARY_HELP = [
    "# pyclibrary - مكتبة pyclibrary للغة APL",
]

_PYCLIBRARY_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pyclibrary_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PYCLIBRARY_CONSTS:
        return PYCLIBRARY_CONSTS[word]
    if word in PYCLIBRARY_FUNCS:
        return PYCLIBRARY_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PYCLIBRARY_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PYCLIBRARY_TOKEN.sub(_pyclibrary_replace, text)
