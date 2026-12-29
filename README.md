Last updated: 2026-12-05

# مكتبة pyclibrary للغة APL

مكتبة pyclibrary للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `pyclibrary`.

## التثبيت

```
عمار مكتبة تحميل pyclibrary
```

أو من داخل مشروعك:

```apl
استورد pyclibrary
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `pyclibrary`، فلازم تكون متسطبة:

```
pip install pyclibrary
```

## الكلمات اللي بتضيفها

**77 عنصراً عربياً** (الدوال: 77، الثوابت: 0).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `بيكليبراري_باكيندس_جلب_ليبراري_مسار` | `pyclibrary.backends.get_library_path` | دالة |
| `بيكليبراري_باكيندس_كتيبيس_C_أنواع_C_ليبراري` | `pyclibrary.backends.ctypes.CTypesCLibrary` | دالة |
| `بيكليبراري_باكيندس_كتيبيس_جلب_ليبراري_مسار` | `pyclibrary.backends.ctypes.get_library_path` | دالة |
| `بيكليبراري_باكيندس_كتيبيس_ماك_ميس` | `pyclibrary.backends.ctypes.make_mess` | دالة |
| `بيكليبراري_باكيندس_كتيبيس_يدينتيفي_ليبراري` | `pyclibrary.backends.ctypes.identify_library` | دالة |
| `بيكليبراري_باكيندس_كتيبيس_ينيت_كليبراري` | `pyclibrary.backends.ctypes.init_clibrary` | دالة |
| `بيكليبراري_باكيندس_يدينتيفي_ليبراري` | `pyclibrary.backends.identify_library` | دالة |
| `بيكليبراري_باكيندس_ينيت_ليبراريس` | `pyclibrary.backends.init_libraries` | دالة |
| `بيكليبراري_ثيردبارتي_جد_ليبراري_ديفين_جد_ليباري` | `pyclibrary.thirdparty.find_library.define_find_libary` | دالة |
| `بيكليبراري_ك_بارسير_C_بارسير` | `pyclibrary.c_parser.CParser` | دالة |
| `بيكليبراري_ك_بارسير_C_بارسير_أضف_ديف` | `pyclibrary.c_parser.CParser.add_def` | دالة |
| `بيكليبراري_ك_بارسير_C_بارسير_احذف_كومينتس` | `pyclibrary.c_parser.CParser.remove_comments` | دالة |
| `بيكليبراري_ك_بارسير_C_بارسير_اكتب_ذاكرة_مؤقتة` | `pyclibrary.c_parser.CParser.write_cache` | دالة |
| `بيكليبراري_ك_بارسير_C_بارسير_بارس_ديفس` | `pyclibrary.c_parser.CParser.parse_defs` | دالة |
| `بيكليبراري_ك_بارسير_C_بارسير_باكينج_عند` | `pyclibrary.c_parser.CParser.packing_at` | دالة |
| `بيكليبراري_ك_بارسير_C_بارسير_بروسيس_تيبيديف` | `pyclibrary.c_parser.CParser.process_typedef` | دالة |
| `بيكليبراري_ك_بارسير_C_بارسير_بروسيس_ديكلاراتور` | `pyclibrary.c_parser.CParser.process_declarator` | دالة |
| `بيكليبراري_ك_بارسير_C_بارسير_بروسيس_ستروكت` | `pyclibrary.c_parser.CParser.process_struct` | دالة |
| `بيكليبراري_ك_بارسير_C_بارسير_بروسيس_فاريابل` | `pyclibrary.c_parser.CParser.process_variable` | دالة |
| `بيكليبراري_ك_بارسير_C_بارسير_بروسيس_فونكتيون` | `pyclibrary.c_parser.CParser.process_function` | دالة |
| `بيكليبراري_ك_بارسير_C_بارسير_بروسيس_كل` | `pyclibrary.c_parser.CParser.process_all` | دالة |
| `بيكليبراري_ك_بارسير_C_بارسير_بروسيس_ماكرو_ديفن` | `pyclibrary.c_parser.CParser.process_macro_defn` | دالة |
| `بيكليبراري_ك_بارسير_C_بارسير_بروسيس_نوع` | `pyclibrary.c_parser.CParser.process_type` | دالة |
| `بيكليبراري_ك_بارسير_C_بارسير_بروسيس_ينوم` | `pyclibrary.c_parser.CParser.process_enum` | دالة |
| `بيكليبراري_ك_بارسير_C_بارسير_بريبروسيس` | `pyclibrary.c_parser.CParser.preprocess` | دالة |
| `بيكليبراري_ك_بارسير_C_بارسير_برينت_كل` | `pyclibrary.c_parser.CParser.print_all` | دالة |
| `بيكليبراري_ك_بارسير_C_بارسير_بويلد_بارسير` | `pyclibrary.c_parser.CParser.build_parser` | دالة |
| `بيكليبراري_ك_بارسير_C_بارسير_جد` | `pyclibrary.c_parser.CParser.find` | دالة |
| `بيكليبراري_ك_بارسير_C_بارسير_جد_نص` | `pyclibrary.c_parser.CParser.find_text` | دالة |
| `بيكليبراري_ك_بارسير_C_بارسير_جد_هيديرس` | `pyclibrary.c_parser.CParser.find_headers` | دالة |
| `بيكليبراري_ك_بارسير_C_بارسير_حمّل_ذاكرة_مؤقتة` | `pyclibrary.c_parser.CParser.load_cache` | دالة |
| `بيكليبراري_ك_بارسير_C_بارسير_حمّل_ملف` | `pyclibrary.c_parser.CParser.load_file` | دالة |
| `بيكليبراري_ك_بارسير_C_بارسير_ريم_ديف` | `pyclibrary.c_parser.CParser.rem_def` | دالة |
| `بيكليبراري_ك_بارسير_C_بارسير_كومبيل_فن_ماكرو` | `pyclibrary.c_parser.CParser.compile_fn_macro` | دالة |
| `بيكليبراري_ك_بارسير_C_بارسير_هل_فوند_نوع` | `pyclibrary.c_parser.CParser.is_fund_type` | دالة |
| `بيكليبراري_ك_بارسير_C_بارسير_يفال` | `pyclibrary.c_parser.CParser.eval` | دالة |
| `بيكليبراري_ك_بارسير_C_بارسير_يفال_بريبروسيسور_يكسبر` | `pyclibrary.c_parser.CParser.eval_preprocessor_expr` | دالة |
| `بيكليبراري_ك_بارسير_C_بارسير_يفال_نوع` | `pyclibrary.c_parser.CParser.eval_type` | دالة |
| `بيكليبراري_ك_بارسير_C_بارسير_يفال_يكسبر` | `pyclibrary.c_parser.CParser.eval_expr` | دالة |
| `بيكليبراري_ك_بارسير_C_بارسير_يكسباند_فن_ماكرو` | `pyclibrary.c_parser.CParser.expand_fn_macro` | دالة |
| `بيكليبراري_ك_بارسير_C_بارسير_يكسباند_ماكروس` | `pyclibrary.c_parser.CParser.expand_macros` | دالة |
| `بيكليبراري_ك_بارسير_C_بارسير_يمبورت_قاموس` | `pyclibrary.c_parser.CParser.import_dict` | دالة |
| `بيكليبراري_ك_بارسير_اتحاد` | `pyclibrary.c_parser.Union` | دالة |
| `بيكليبراري_ك_بارسير_برينت_بارس_ريسولتس` | `pyclibrary.c_parser.print_parse_results` | دالة |
| `بيكليبراري_ك_بارسير_ريكومبين` | `pyclibrary.c_parser.recombine` | دالة |
| `بيكليبراري_ك_بارسير_ستروكت` | `pyclibrary.c_parser.Struct` | دالة |
| `بيكليبراري_ك_بارسير_سطّح` | `pyclibrary.c_parser.flatten` | دالة |
| `بيكليبراري_ك_بارسير_كول` | `pyclibrary.c_parser.kwl` | دالة |
| `بيكليبراري_ك_بارسير_كومباوند` | `pyclibrary.c_parser.Compound` | دالة |
| `بيكليبراري_ك_بارسير_نوع` | `pyclibrary.c_parser.Type` | دالة |
| `بيكليبراري_ك_بارسير_نوع_أضف_كومباتيبيليتي_هاك` | `pyclibrary.c_parser.Type.add_compatibility_hack` | دالة |
| `بيكليبراري_ك_بارسير_نوع_احذف_كومباتيبيليتي_هاك` | `pyclibrary.c_parser.Type.remove_compatibility_hack` | دالة |
| `بيكليبراري_ك_بارسير_نوع_هل_فوند_نوع` | `pyclibrary.c_parser.Type.is_fund_type` | دالة |
| `بيكليبراري_ك_بارسير_نوع_يفال` | `pyclibrary.c_parser.Type.eval` | دالة |
| `بيكليبراري_ك_بارسير_وين_ديفس` | `pyclibrary.c_parser.win_defs` | دالة |
| `بيكليبراري_ك_بارسير_ينوم` | `pyclibrary.c_parser.Enum` | دالة |
| `بيكليبراري_ك_ليبراري_C_فونكتيون` | `pyclibrary.c_library.CFunction` | دالة |
| `بيكليبراري_ك_ليبراري_C_فونكتيون_ارج_ك_نوع` | `pyclibrary.c_library.CFunction.arg_c_type` | دالة |
| `بيكليبراري_ك_ليبراري_C_فونكتيون_بريتي_سيجناتور` | `pyclibrary.c_library.CFunction.pretty_signature` | دالة |
| `بيكليبراري_ك_ليبراري_C_ليبراري` | `pyclibrary.c_library.CLibrary` | دالة |
| `بيكليبراري_ك_ليبراري_C_ليبراري_ميتا` | `pyclibrary.c_library.CLibraryMeta` | دالة |
| `بيكليبراري_ك_ليبراري_استدعاء_نتيجة` | `pyclibrary.c_library.CallResult` | دالة |
| `بيكليبراري_ك_ليبراري_استدعاء_نتيجة_اوتو` | `pyclibrary.c_library.CallResult.auto` | دالة |
| `بيكليبراري_ك_ليبراري_استدعاء_نتيجة_جد_ارج` | `pyclibrary.c_library.CallResult.find_arg` | دالة |
| `بيكليبراري_ك_ليبراري_بويلد_اري` | `pyclibrary.c_library.build_array` | دالة |
| `بيكليبراري_ك_ليبراري_كاست_إلى` | `pyclibrary.c_library.cast_to` | دالة |
| `بيكليبراري_ك_ليبراري_ماك_ميس` | `pyclibrary.c_library.make_mess` | دالة |
| `بيكليبراري_وتيلس_أضف_ليبراري_لوكاتيونس` | `pyclibrary.utils.add_library_locations` | دالة |
| `بيكليبراري_وتيلس_أضف_هيدير_لوكاتيونس` | `pyclibrary.utils.add_header_locations` | دالة |
| `بيكليبراري_وتيلس_تشيك_اوتبوت` | `pyclibrary.utils.check_output` | دالة |
| `بيكليبراري_وتيلس_جد_ليبراري` | `pyclibrary.utils.find_library` | دالة |
| `بيكليبراري_وتيلس_جد_هيدير` | `pyclibrary.utils.find_header` | دالة |
| `بيكليبراري_وتيلس_جلب_ارتش` | `pyclibrary.utils.get_arch` | دالة |
| `بيكليبراري_وتيلس_جلب_شاريد_ليبراري_ارتش` | `pyclibrary.utils.get_shared_library_arch` | دالة |
| `بيكليبراري_وتيلس_ليبراري_مسار` | `pyclibrary.utils.LibraryPath` | دالة |
| `بيكليبراري_يرورس_بي_C_ليب_خطأ` | `pyclibrary.errors.PyCLibError` | دالة |
| `بيكليبراري_يرورس_ديفينيتيون_خطأ` | `pyclibrary.errors.DefinitionError` | دالة |
