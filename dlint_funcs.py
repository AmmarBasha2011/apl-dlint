"""مولّد تلقائياً — مكتبة dlint لـ APL.

مكتبة dlint للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية dlint، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

DLINT_FUNCS = {
    "دلينت_تري_استدعاء_هل_ريتورنفالوي": "dlint.tree.call_is_returnvalue",
    "دلينت_تري_سام_مودوليس": "dlint.tree.same_modules",
    "دلينت_تري_فونكتيون_هل_يمبتي": "dlint.tree.function_is_empty",
    "دلينت_تري_فونكتيون_يملك_ينلينيكالباكس_مزخرف": "dlint.tree.function_has_inlinecallbacks_decorator",
    "دلينت_تري_كوارج_أي": "dlint.tree.kwarg_any",
    "دلينت_تري_كوارج_بريسينت": "dlint.tree.kwarg_present",
    "دلينت_تري_كوارج_بريميتيف": "dlint.tree.kwarg_primitive",
    "دلينت_تري_كوارج_خطأ": "dlint.tree.kwarg_false",
    "دلينت_تري_كوارج_صحيح": "dlint.tree.kwarg_true",
    "دلينت_تري_كوارج_لاشيء": "dlint.tree.kwarg_none",
    "دلينت_تري_كوارج_مودول_مسار": "dlint.tree.kwarg_module_path",
    "دلينت_تري_كوارج_مودول_مسار_استدعاء": "dlint.tree.kwarg_module_path_call",
    "دلينت_تري_كوارج_نص": "dlint.tree.kwarg_str",
    "دلينت_تري_كوارج_نوت_بريسينت": "dlint.tree.kwarg_not_present",
    "دلينت_تري_مزخرف_اسم": "dlint.tree.decorator_name",
    "دلينت_تري_مودول_مسار": "dlint.tree.module_path",
    "دلينت_تري_مودول_مسار_نص": "dlint.tree.module_path_str",
    "دلينت_تري_نون_يمبتي_ريتورن": "dlint.tree.non_empty_return",
    "دلينت_تري_والك_رد_نداء": "dlint.tree.walk_callback",
    "دلينت_تري_والك_رد_نداء_سام_سكوب": "dlint.tree.walk_callback_same_scope",
    "دلينت_ريدوس_ديتيكت_CR": "dlint.redos.detect.CR",
    "دلينت_ريدوس_ديتيكت_أقصى_نيستيد_كوانتيفيرس": "dlint.redos.detect.max_nested_quantifiers",
    "دلينت_ريدوس_ديتيكت_بويلد_وب_تري": "dlint.redos.detect.build_op_tree",
    "دلينت_ريدوس_ديتيكت_تشاراكتير_مدى": "dlint.redos.detect.CharacterRange",
    "دلينت_ريدوس_ديتيكت_تشاراكتير_مدى_فروم_أي": "dlint.redos.detect.CharacterRange.from_any",
    "دلينت_ريدوس_ديتيكت_تشاراكتير_مدى_فروم_ليتيرال": "dlint.redos.detect.CharacterRange.from_literal",
    "دلينت_ريدوس_ديتيكت_تشاراكتير_مدى_فروم_نوت_ليتيرال": "dlint.redos.detect.CharacterRange.from_not_literal",
    "دلينت_ريدوس_ديتيكت_تشاراكتير_مدى_فروم_نوت_ين": "dlint.redos.detect.CharacterRange.from_not_in",
    "دلينت_ريدوس_ديتيكت_تشاراكتير_مدى_فروم_وب_نود": "dlint.redos.detect.CharacterRange.from_op_node",
    "دلينت_ريدوس_ديتيكت_تشاراكتير_مدى_فروم_ين": "dlint.redos.detect.CharacterRange.from_in",
    "دلينت_ريدوس_ديتيكت_تشاراكتير_مدى_وفيرلاب": "dlint.redos.detect.CharacterRange.overlap",
    "دلينت_ريدوس_ديتيكت_فرّغ": "dlint.redos.detect.dump",
    "دلينت_ريدوس_ديتيكت_فرّغ_تري": "dlint.redos.detect.dump_tree",
    "دلينت_ريدوس_ديتيكت_كاتاستروفيك": "dlint.redos.detect.catastrophic",
    "دلينت_ريدوس_ديتيكت_لارج_كرر": "dlint.redos.detect.large_repeat",
    "دلينت_ريدوس_ديتيكت_موتوالي_ينكلوسيف_التيرناتيون": "dlint.redos.detect.mutually_inclusive_alternation",
    "دلينت_ريدوس_ديتيكت_وب_نود": "dlint.redos.detect.OpNode",
    "دلينت_ريدوس_ديتيكت_وبتيونال_كرر": "dlint.redos.detect.optional_repeat",
    "دلينت_ريدوس_ديتيكت_ينكلوسيف_التيرناتيون_برانتش": "dlint.redos.detect.inclusive_alternation_branch",
    "دلينت_لينتيرس_أساس_أساس_لينتير": "dlint.linters.base.BaseLinter",
    "دلينت_لينتيرس_أساس_أساس_لينتير_جلب_ريسولتس": "dlint.linters.base.BaseLinter.get_results",
    "دلينت_لينتيرس_أساس_أساس_لينتير_فيسيت": "dlint.linters.base.BaseLinter.visit",
    "دلينت_لينتيرس_أساس_فلاك_8_نتيجة": "dlint.linters.base.Flake8Result",
    "دلينت_لينتيرس_باد_بوبين_2_وس_باد_بوبين_2_وس_لينتير": "dlint.linters.bad_popen2_use.BadPopen2UseLinter",
    "دلينت_لينتيرس_باد_بيكريبتو_وس_باد_بيكريبتو_وس_لينتير": "dlint.linters.bad_pycrypto_use.BadPycryptoUseLinter",
    "دلينت_لينتيرس_باد_بيكل_وس_باد_بيكل_وس_لينتير": "dlint.linters.bad_pickle_use.BadPickleUseLinter",
    "دلينت_لينتيرس_باد_تارفيل_وس_باد_تارفيل_وس_لينتير": "dlint.linters.bad_tarfile_use.BadTarfileUseLinter",
    "دلينت_لينتيرس_باد_تيمبفيل_وس_باد_تيمبفيل_وس_لينتير": "dlint.linters.bad_tempfile_use.BadTempfileUseLinter",
    "دلينت_لينتيرس_باد_جل_وس_باد_جل_وس_لينتير": "dlint.linters.bad_gl_use.BadGlUseLinter",
    "دلينت_لينتيرس_باد_دل_وس_باد_دل_وس_لينتير": "dlint.linters.bad_dl_use.BadDlUseLinter",
    "دلينت_لينتيرس_باد_دو_كلينت_وس_باد_دو_كلينت_وس_لينتير": "dlint.linters.bad_duo_client_use.BadDuoClientUseLinter",
    "دلينت_لينتيرس_باد_ديفوسيدكسمل_وس_باد_ديفوسيدكسمل_وس_لينتير": "dlint.linters.bad_defusedxml_use.BadDefusedxmlUseLinter",
    "دلينت_لينتيرس_باد_ري_كاتاستروفيك_وس_باد_ري_كاتاستروفيك_وس_لينتير": "dlint.linters.bad_re_catastrophic_use.BadReCatastrophicUseLinter",
    "دلينت_لينتيرس_باد_ري_كاتاستروفيك_وس_باد_ري_كاتاستروفيك_وس_لينتير_جلب_ريسولتس": "dlint.linters.bad_re_catastrophic_use.BadReCatastrophicUseLinter.get_results",
    "دلينت_لينتيرس_باد_ري_كاتاستروفيك_وس_باد_ري_كاتاستروفيك_وس_لينتير_فيسيت_استدعاء": "dlint.linters.bad_re_catastrophic_use.BadReCatastrophicUseLinter.visit_Call",
    "دلينت_لينتيرس_باد_ريكويستس_وس_باد_ريكويستس_وس_لينتير": "dlint.linters.bad_requests_use.BadRequestsUseLinter",
    "دلينت_لينتيرس_باد_زيبفيل_وس_باد_زيبفيل_وس_لينتير": "dlint.linters.bad_zipfile_use.BadZipfileUseLinter",
    "دلينت_لينتيرس_باد_سل_مودول_اتريبوت_وس_باد_SSL_مودول_اتريبوت_وس_لينتير": "dlint.linters.bad_ssl_module_attribute_use.BadSSLModuleAttributeUseLinter",
    "دلينت_لينتيرس_باد_سوبروسيس_وس_باد_سوبروسيس_وس_لينتير": "dlint.linters.bad_subprocess_use.BadSubprocessUseLinter",
    "دلينت_لينتيرس_باد_سيس_وس_باد_سيس_وس_لينتير": "dlint.linters.bad_sys_use.BadSysUseLinter",
    "دلينت_لينتيرس_باد_شيلف_وس_باد_شيلف_وس_لينتير": "dlint.linters.bad_shelve_use.BadShelveUseLinter",
    "دلينت_لينتيرس_باد_عشوائي_جينيراتور_وس_باد_عشوائي_جينيراتور_وس_لينتير": "dlint.linters.bad_random_generator_use.BadRandomGeneratorUseLinter",
    "دلينت_لينتيرس_باد_عشوائي_جينيراتور_وس_باد_عشوائي_جينيراتور_وس_لينتير_فيسيت_اتريبوت": "dlint.linters.bad_random_generator_use.BadRandomGeneratorUseLinter.visit_Attribute",
    "دلينت_لينتيرس_باد_عشوائي_جينيراتور_وس_باد_عشوائي_جينيراتور_وس_لينتير_فيسيت_يمبورت_فروم": "dlint.linters.bad_random_generator_use.BadRandomGeneratorUseLinter.visit_ImportFrom",
    "دلينت_لينتيرس_باد_كريبتوجرافي_مودول_اتريبوت_وس_باد_كريبتوجرافي_مودول_اتريبوت_وس_لينتير": "dlint.linters.bad_cryptography_module_attribute_use.BadCryptographyModuleAttributeUseLinter",
    "دلينت_لينتيرس_باد_كسمل_وس_باد_XML_وس_لينتير": "dlint.linters.bad_xml_use.BadXMLUseLinter",
    "دلينت_لينتيرس_باد_كسملربك_وس_باد_كسملربك_وس_لينتير": "dlint.linters.bad_xmlrpc_use.BadXmlrpcUseLinter",
    "دلينت_لينتيرس_باد_كسملسيك_مودول_اتريبوت_وس_باد_كسملسيك_مودول_اتريبوت_وس_لينتير": "dlint.linters.bad_xmlsec_module_attribute_use.BadXmlsecModuleAttributeUseLinter",
    "دلينت_لينتيرس_باد_كوماندس_وس_باد_كوماندس_وس_لينتير": "dlint.linters.bad_commands_use.BadCommandsUseLinter",
    "دلينت_لينتيرس_باد_كومبيل_وس_باد_كومبيل_وس_لينتير": "dlint.linters.bad_compile_use.BadCompileUseLinter",
    "دلينت_لينتيرس_باد_مارشال_وس_باد_مارشال_وس_لينتير": "dlint.linters.bad_marshal_use.BadMarshalUseLinter",
    "دلينت_لينتيرس_باد_هاشليب_وس_باد_هاشليب_وس_لينتير": "dlint.linters.bad_hashlib_use.BadHashlibUseLinter",
    "دلينت_لينتيرس_باد_ورليب_3_كوارج_وس_باد_ورليب_3_كوارج_وس_لينتير": "dlint.linters.bad_urllib3_kwarg_use.BadUrllib3KwargUseLinter",
    "دلينت_لينتيرس_باد_ورليب_3_مودول_اتريبوت_وس_باد_ورليب_3_مودول_اتريبوت_وس_لينتير": "dlint.linters.bad_urllib3_module_attribute_use.BadUrllib3ModuleAttributeUseLinter",
    "دلينت_لينتيرس_باد_وس_وس_باد_OS_وس_لينتير": "dlint.linters.bad_os_use.BadOSUseLinter",
    "دلينت_لينتيرس_باد_ونيلوجين_كوارج_وس_باد_واحد_لوجين_كوارج_وس_لينتير": "dlint.linters.bad_onelogin_kwarg_use.BadOneLoginKwargUseLinter",
    "دلينت_لينتيرس_باد_ونيلوجين_مودول_اتريبوت_وس_باد_واحد_لوجين_مودول_اتريبوت_وس_لينتير": "dlint.linters.bad_onelogin_module_attribute_use.BadOneLoginModuleAttributeUseLinter",
    "دلينت_لينتيرس_باد_يامل_وس_باد_YAML_وس_لينتير": "dlint.linters.bad_yaml_use.BadYAMLUseLinter",
    "دلينت_لينتيرس_باد_يتسدانجيراوس_كوارج_وس_باد_يتس_دانجيراوس_كوارج_وس_لينتير": "dlint.linters.bad_itsdangerous_kwarg_use.BadItsDangerousKwargUseLinter",
    "دلينت_لينتيرس_باد_يفال_وس_باد_يفال_وس_لينتير": "dlint.linters.bad_eval_use.BadEvalUseLinter",
    "دلينت_لينتيرس_باد_يكسيك_وس_باد_يكسيك_وس_لينتير": "dlint.linters.bad_exec_use.BadExecUseLinter",
    "دلينت_لينتيرس_باد_ينبوت_وس_باد_ينبوت_وس_لينتير": "dlint.linters.bad_input_use.BadInputUseLinter",
    "دلينت_لينتيرس_باد_ينبوت_وس_باد_ينبوت_وس_لينتير_فيسيت_يمبورت_فروم": "dlint.linters.bad_input_use.BadInputUseLinter.visit_ImportFrom",
    "دلينت_لينتيرس_تويستيد_ريتورنفالوي_ين_ينلينيكالباكس_ريتورن_قيمة_ين_ينلين_كالباكس_لينتير": "dlint.linters.twisted.returnvalue_in_inlinecallbacks.ReturnValueInInlineCallbacksLinter",
    "دلينت_لينتيرس_تويستيد_ريتورنفالوي_ين_ينلينيكالباكس_ريتورن_قيمة_ين_ينلين_كالباكس_لينتير_فيسيت_فونكتيون_ديف": "dlint.linters.twisted.returnvalue_in_inlinecallbacks.ReturnValueInInlineCallbacksLinter.visit_FunctionDef",
    "دلينت_لينتيرس_تويستيد_يلد_ريتورن_ستاتيمينت_يلد_ريتورن_ستاتيمينت_لينتير": "dlint.linters.twisted.yield_return_statement.YieldReturnStatementLinter",
    "دلينت_لينتيرس_تويستيد_يلد_ريتورن_ستاتيمينت_يلد_ريتورن_ستاتيمينت_لينتير_فيسيت_فونكتيون_ديف": "dlint.linters.twisted.yield_return_statement.YieldReturnStatementLinter.visit_FunctionDef",
    "دلينت_لينتيرس_تويستيد_ينلينيكالباكس_يلد_ستاتيمينت_ينلين_كالباكس_يلد_ستاتيمينت_لينتير": "dlint.linters.twisted.inlinecallbacks_yield_statement.InlineCallbacksYieldStatementLinter",
    "دلينت_لينتيرس_تويستيد_ينلينيكالباكس_يلد_ستاتيمينت_ينلين_كالباكس_يلد_ستاتيمينت_لينتير_فيسيت_فونكتيون_ديف": "dlint.linters.twisted.inlinecallbacks_yield_statement.InlineCallbacksYieldStatementLinter.visit_FunctionDef",
    "دلينت_لينتيرس_هيلبيرس_باد_اسم_اتريبوت_وس_اسيجنمينت": "dlint.linters.helpers.bad_name_attribute_use.Assignment",
    "دلينت_لينتيرس_هيلبيرس_باد_اسم_اتريبوت_وس_باد_اسم_اتريبوت_وس_لينتير": "dlint.linters.helpers.bad_name_attribute_use.BadNameAttributeUseLinter",
    "دلينت_لينتيرس_هيلبيرس_باد_اسم_اتريبوت_وس_باد_اسم_اتريبوت_وس_لينتير_فيسيت_اسينك_فونكتيون_ديف": "dlint.linters.helpers.bad_name_attribute_use.BadNameAttributeUseLinter.visit_AsyncFunctionDef",
    "دلينت_لينتيرس_هيلبيرس_باد_اسم_اتريبوت_وس_باد_اسم_اتريبوت_وس_لينتير_فيسيت_فونكتيون_ديف": "dlint.linters.helpers.bad_name_attribute_use.BadNameAttributeUseLinter.visit_FunctionDef",
    "دلينت_لينتيرس_هيلبيرس_باد_بويلتين_وس_باد_بويلتين_وس_لينتير": "dlint.linters.helpers.bad_builtin_use.BadBuiltinUseLinter",
    "دلينت_لينتيرس_هيلبيرس_باد_بويلتين_وس_باد_بويلتين_وس_لينتير_فيسيت_اسم": "dlint.linters.helpers.bad_builtin_use.BadBuiltinUseLinter.visit_Name",
    "دلينت_لينتيرس_هيلبيرس_باد_كوارج_وس_باد_كوارج_وس_لينتير": "dlint.linters.helpers.bad_kwarg_use.BadKwargUseLinter",
    "دلينت_لينتيرس_هيلبيرس_باد_كوارج_وس_باد_كوارج_وس_لينتير_فيسيت_استدعاء": "dlint.linters.helpers.bad_kwarg_use.BadKwargUseLinter.visit_Call",
    "دلينت_لينتيرس_هيلبيرس_باد_مودول_اتريبوت_وس_باد_مودول_اتريبوت_وس_لينتير": "dlint.linters.helpers.bad_module_attribute_use.BadModuleAttributeUseLinter",
    "دلينت_لينتيرس_هيلبيرس_باد_مودول_اتريبوت_وس_باد_مودول_اتريبوت_وس_لينتير_جلب_ريسولتس": "dlint.linters.helpers.bad_module_attribute_use.BadModuleAttributeUseLinter.get_results",
    "دلينت_لينتيرس_هيلبيرس_باد_مودول_اتريبوت_وس_باد_مودول_اتريبوت_وس_لينتير_فيسيت_اتريبوت": "dlint.linters.helpers.bad_module_attribute_use.BadModuleAttributeUseLinter.visit_Attribute",
    "دلينت_لينتيرس_هيلبيرس_باد_مودول_اتريبوت_وس_باد_مودول_اتريبوت_وس_لينتير_فيسيت_اسم": "dlint.linters.helpers.bad_module_attribute_use.BadModuleAttributeUseLinter.visit_Name",
    "دلينت_لينتيرس_هيلبيرس_باد_مودول_وس_باد_مودول_وس_لينتير": "dlint.linters.helpers.bad_module_use.BadModuleUseLinter",
    "دلينت_لينتيرس_هيلبيرس_باد_مودول_وس_باد_مودول_وس_لينتير_فيسيت_يمبورت": "dlint.linters.helpers.bad_module_use.BadModuleUseLinter.visit_Import",
    "دلينت_لينتيرس_هيلبيرس_باد_مودول_وس_باد_مودول_وس_لينتير_فيسيت_يمبورت_فروم": "dlint.linters.helpers.bad_module_use.BadModuleUseLinter.visit_ImportFrom",
    "دلينت_مولتي_مولتي_نود_فيسيتور": "dlint.multi.MultiNodeVisitor",
    "دلينت_مولتي_مولتي_نود_فيسيتور_فيسيت": "dlint.multi.MultiNodeVisitor.visit",
    "دلينت_ناميسباك_ناميسباك": "dlint.namespace.Namespace",
    "دلينت_ناميسباك_ناميسباك_اسم_يمبورتيد": "dlint.namespace.Namespace.name_imported",
    "دلينت_ناميسباك_ناميسباك_اسنام_إلى_اسم": "dlint.namespace.Namespace.asname_to_name",
    "دلينت_ناميسباك_ناميسباك_فروم_مودول_نود": "dlint.namespace.Namespace.from_module_node",
    "دلينت_ناميسباك_ناميسباك_يليجال_مودول_يمبورتيد": "dlint.namespace.Namespace.illegal_module_imported",
    "دلينت_وتيل_لستارتسويث": "dlint.util.lstartswith",
    "دلينت_وتيل_ليندسويث": "dlint.util.lendswith",
    "دلينت_يكستينسيون_فلاك_8_يكستينسيون": "dlint.extension.Flake8Extension",
    "دلينت_يكستينسيون_فلاك_8_يكستينسيون_أضف_خيارات": "dlint.extension.Flake8Extension.add_options",
    "دلينت_يكستينسيون_فلاك_8_يكستينسيون_بارس_خيارات": "dlint.extension.Flake8Extension.parse_options",
    "دلينت_يكستينسيون_فلاك_8_يكستينسيون_جلب_بلوجين_لينتير_كلاسيس": "dlint.extension.Flake8Extension.get_plugin_linter_classes",
    "دلينت_يكستينسيون_فلاك_8_يكستينسيون_جلب_لينتير_كلاسيس": "dlint.extension.Flake8Extension.get_linter_classes",
    "دلينت_يكستينسيون_فلاك_8_يكستينسيون_شغّل": "dlint.extension.Flake8Extension.run",
}

DLINT_CONSTS = {
}

IMPORT_MODULES = ['dlint', 'dlint.extension', 'dlint.linters.bad_commands_use', 'dlint.linters.bad_compile_use', 'dlint.linters.bad_cryptography_module_attribute_use', 'dlint.linters.bad_defusedxml_use', 'dlint.linters.bad_dl_use', 'dlint.linters.bad_duo_client_use', 'dlint.linters.bad_eval_use', 'dlint.linters.bad_exec_use', 'dlint.linters.bad_gl_use', 'dlint.linters.bad_hashlib_use', 'dlint.linters.bad_input_use', 'dlint.linters.bad_itsdangerous_kwarg_use', 'dlint.linters.bad_marshal_use', 'dlint.linters.bad_onelogin_kwarg_use', 'dlint.linters.bad_onelogin_module_attribute_use', 'dlint.linters.bad_os_use', 'dlint.linters.bad_pickle_use', 'dlint.linters.bad_popen2_use', 'dlint.linters.bad_pycrypto_use', 'dlint.linters.bad_random_generator_use', 'dlint.linters.bad_re_catastrophic_use', 'dlint.linters.bad_requests_use', 'dlint.linters.bad_shelve_use', 'dlint.linters.bad_ssl_module_attribute_use', 'dlint.linters.bad_subprocess_use', 'dlint.linters.bad_sys_use', 'dlint.linters.bad_tarfile_use', 'dlint.linters.bad_tempfile_use', 'dlint.linters.bad_urllib3_kwarg_use', 'dlint.linters.bad_urllib3_module_attribute_use', 'dlint.linters.bad_xml_use', 'dlint.linters.bad_xmlrpc_use', 'dlint.linters.bad_xmlsec_module_attribute_use', 'dlint.linters.bad_yaml_use', 'dlint.linters.bad_zipfile_use', 'dlint.linters.base', 'dlint.linters.helpers.bad_builtin_use', 'dlint.linters.helpers.bad_kwarg_use', 'dlint.linters.helpers.bad_module_attribute_use', 'dlint.linters.helpers.bad_module_use', 'dlint.linters.helpers.bad_name_attribute_use', 'dlint.linters.twisted.inlinecallbacks_yield_statement', 'dlint.linters.twisted.returnvalue_in_inlinecallbacks', 'dlint.linters.twisted.yield_return_statement', 'dlint.multi', 'dlint.namespace', 'dlint.redos.detect', 'dlint.tree', 'dlint.util']
IMPORT_CHECK = r"(?<![\w.])(?:dlint)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

DLINT_HELP = [
    "# dlint - مكتبة dlint للغة APL",
]

_DLINT_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _dlint_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in DLINT_CONSTS:
        return DLINT_CONSTS[word]
    if word in DLINT_FUNCS:
        return DLINT_FUNCS[word] + (open_paren or "")
    return match.group(0)


def DLINT_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _DLINT_TOKEN.sub(_dlint_replace, text)
