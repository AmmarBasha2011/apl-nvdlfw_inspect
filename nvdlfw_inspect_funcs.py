"""مولّد تلقائياً — مكتبة nvdlfw_inspect لـ APL.

مكتبة nvdlfw_inspect للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية nvdlfw_inspect، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

NVDLFW_INSPECT_FUNCS = {
    "نفدلفو_ينسبيكت_أساس_أساس_إعداد_API_مابير": "nvdlfw_inspect.base.BaseConfigAPIMapper",
    "نفدلفو_ينسبيكت_أساس_أساس_إعداد_API_مابير_بارس_إعداد_اند_ابي": "nvdlfw_inspect.base.BaseConfigAPIMapper.parse_config_and_api",
    "نفدلفو_ينسبيكت_أساس_أساس_ناميسباك_API": "nvdlfw_inspect.base.BaseNamespaceAPI",
    "نفدلفو_ينسبيكت_أساس_أساس_ناميسباك_API_استدعاء_فيتور": "nvdlfw_inspect.base.BaseNamespaceAPI.call_feature",
    "نفدلفو_ينسبيكت_أساس_أساس_ناميسباك_API_اوتبوت_اسيرتيونس_هوك": "nvdlfw_inspect.base.BaseNamespaceAPI.output_assertions_hook",
    "نفدلفو_ينسبيكت_أساس_أساس_ناميسباك_API_راوت_ابي": "nvdlfw_inspect.base.BaseNamespaceAPI.route_api",
    "نفدلفو_ينسبيكت_أساس_أساس_ناميسباك_API_راوتينج_شرط": "nvdlfw_inspect.base.BaseNamespaceAPI.routing_condition",
    "نفدلفو_ينسبيكت_أساس_أساس_ناميسباك_API_ستيب": "nvdlfw_inspect.base.BaseNamespaceAPI.step",
    "نفدلفو_ينسبيكت_أساس_أساس_ناميسباك_API_ضبط_ابي_طبّق": "nvdlfw_inspect.base.BaseNamespaceAPI.set_api_map",
    "نفدلفو_ينسبيكت_أساس_أساس_ناميسباك_API_ضبط_افتراضي_ابي_يمبل": "nvdlfw_inspect.base.BaseNamespaceAPI.set_default_api_impl",
    "نفدلفو_ينسبيكت_أساس_أساس_ناميسباك_API_ضبط_فيتوريس": "nvdlfw_inspect.base.BaseNamespaceAPI.set_features",
    "نفدلفو_ينسبيكت_أساس_أساس_ناميسباك_API_نهاية_ديبوج": "nvdlfw_inspect.base.BaseNamespaceAPI.end_debug",
    "نفدلفو_ينسبيكت_أساس_أساس_ناميسباك_API_هاندل_مولتي_فيتور_اوتبوت": "nvdlfw_inspect.base.BaseNamespaceAPI.handle_multi_feature_output",
    "نفدلفو_ينسبيكت_أساس_أساس_ناميسباك_API_هل_مولتيبل_فيتور_ينفوكاتيون_الويد": "nvdlfw_inspect.base.BaseNamespaceAPI.is_multiple_feature_invocation_allowed",
    "نفدلفو_ينسبيكت_أساس_أساس_ناميسباك_API_ينبوت_اسيرتيونس_هوك": "nvdlfw_inspect.base.BaseNamespaceAPI.input_assertions_hook",
    "نفدلفو_ينسبيكت_إعداد_ماناجير_أساس_سبيك": "nvdlfw_inspect.config_manager.BaseSpec",
    "نفدلفو_ينسبيكت_إعداد_ماناجير_أساس_سبيك_فيريفي_فاليديتي": "nvdlfw_inspect.config_manager.BaseSpec.verify_validity",
    "نفدلفو_ينسبيكت_إعداد_ماناجير_أساس_سبيك_ينيتياليز": "nvdlfw_inspect.config_manager.BaseSpec.initialize",
    "نفدلفو_ينسبيكت_إعداد_ماناجير_إعداد_سبيك": "nvdlfw_inspect.config_manager.ConfigSpec",
    "نفدلفو_ينسبيكت_إعداد_ماناجير_إعداد_سبيك_أضف_يكستينسيون": "nvdlfw_inspect.config_manager.ConfigSpec.add_extension",
    "نفدلفو_ينسبيكت_إعداد_ماناجير_إعداد_سبيك_ريسيت": "nvdlfw_inspect.config_manager.ConfigSpec.reset",
    "نفدلفو_ينسبيكت_إعداد_ماناجير_إعداد_سبيك_فيريفي_فاليديتي": "nvdlfw_inspect.config_manager.ConfigSpec.verify_validity",
    "نفدلفو_ينسبيكت_إعداد_ماناجير_إعداد_سبيك_ينيتياليز": "nvdlfw_inspect.config_manager.ConfigSpec.initialize",
    "نفدلفو_ينسبيكت_إعداد_ماناجير_إعداد_ماناجير": "nvdlfw_inspect.config_manager.ConfigManager",
    "نفدلفو_ينسبيكت_إعداد_ماناجير_إعداد_ماناجير_جلب_إعداد_فور_لير": "nvdlfw_inspect.config_manager.ConfigManager.get_config_for_layer",
    "نفدلفو_ينسبيكت_إعداد_ماناجير_إعداد_ماناجير_ريسيت": "nvdlfw_inspect.config_manager.ConfigManager.reset",
    "نفدلفو_ينسبيكت_إعداد_ماناجير_سبيك_اتريبوت_مكرر": "nvdlfw_inspect.config_manager.spec_attribute_iterator",
    "نفدلفو_ينسبيكت_إعداد_ماناجير_ضبط_كل_سبيك_اتريبوتيس": "nvdlfw_inspect.config_manager.set_all_spec_attributes",
    "نفدلفو_ينسبيكت_إعداد_ماناجير_فيتور_نوت_فاوند_خطأ": "nvdlfw_inspect.config_manager.feature_not_found_error",
    "نفدلفو_ينسبيكت_إعداد_ماناجير_لير_سبيك": "nvdlfw_inspect.config_manager.LayerSpec",
    "نفدلفو_ينسبيكت_إعداد_ماناجير_لير_سبيك_فيريفي_فاليديتي": "nvdlfw_inspect.config_manager.LayerSpec.verify_validity",
    "نفدلفو_ينسبيكت_إعداد_ماناجير_لير_سبيك_ينيتياليز": "nvdlfw_inspect.config_manager.LayerSpec.initialize",
    "نفدلفو_ينسبيكت_إعداد_ماناجير_هل_لير_ين_كفج": "nvdlfw_inspect.config_manager.is_layer_in_cfg",
    "نفدلفو_ينسبيكت_ابي_جلب_تينسور_ريدوكتيون_جمّع": "nvdlfw_inspect.api.get_tensor_reduction_group",
    "نفدلفو_ينسبيكت_ابي_ستيب": "nvdlfw_inspect.api.step",
    "نفدلفو_ينسبيكت_ابي_سجل_ميساج": "nvdlfw_inspect.api.log_message",
    "نفدلفو_ينسبيكت_ابي_ضبط_تينسور_ريدوكتيون_جمّع": "nvdlfw_inspect.api.set_tensor_reduction_group",
    "نفدلفو_ينسبيكت_ابي_قائمة_فيتوريس": "nvdlfw_inspect.api.list_features",
    "نفدلفو_ينسبيكت_ابي_نهاية_ديبوج": "nvdlfw_inspect.api.end_debug",
    "نفدلفو_ينسبيكت_ابي_يكسبلين_فيتوريس": "nvdlfw_inspect.api.explain_features",
    "نفدلفو_ينسبيكت_ابي_ينفير_اند_اسيجن_لير_ناميس": "nvdlfw_inspect.api.infer_and_assign_layer_names",
    "نفدلفو_ينسبيكت_ابي_ينيتياليز": "nvdlfw_inspect.api.initialize",
    "نفدلفو_ينسبيكت_ابي_ينيتياليز_ترينينج_ستيب": "nvdlfw_inspect.api.initialize_training_step",
    "نفدلفو_ينسبيكت_تسجيل_أساس_لوجير": "nvdlfw_inspect.logging.BaseLogger",
    "نفدلفو_ينسبيكت_تسجيل_أساس_لوجير_سجل_سكالار": "nvdlfw_inspect.logging.BaseLogger.log_scalar",
    "نفدلفو_ينسبيكت_تسجيل_برينت_رانك_0": "nvdlfw_inspect.logging.print_rank_0",
    "نفدلفو_ينسبيكت_تسجيل_برينت_ن": "nvdlfw_inspect.logging.print_n",
    "نفدلفو_ينسبيكت_تسجيل_تينسوربورد_لوجير": "nvdlfw_inspect.logging.TensorboardLogger",
    "نفدلفو_ينسبيكت_تسجيل_تينسوربورد_لوجير_سجل_سكالار": "nvdlfw_inspect.logging.TensorboardLogger.log_scalar",
    "نفدلفو_ينسبيكت_تسجيل_جلب_لوجير": "nvdlfw_inspect.logging.get_logger",
    "نفدلفو_ينسبيكت_تسجيل_كوستوم_اسيرت": "nvdlfw_inspect.logging.custom_assert",
    "نفدلفو_ينسبيكت_تسجيل_ماك_افتراضي_إحصاءات_لوجير": "nvdlfw_inspect.logging.make_default_statistics_logger",
    "نفدلفو_ينسبيكت_تسجيل_متري_لوجير": "nvdlfw_inspect.logging.MetricLogger",
    "نفدلفو_ينسبيكت_تسجيل_متري_لوجير_أضف_لوجير": "nvdlfw_inspect.logging.MetricLogger.add_logger",
    "نفدلفو_ينسبيكت_تسجيل_متري_لوجير_سجل_سكالار": "nvdlfw_inspect.logging.MetricLogger.log_scalar",
    "نفدلفو_ينسبيكت_تسجيل_ملف_لوجير": "nvdlfw_inspect.logging.FileLogger",
    "نفدلفو_ينسبيكت_تسجيل_ملف_لوجير_سجل_سكالار": "nvdlfw_inspect.logging.FileLogger.log_scalar",
    "نفدلفو_ينسبيكت_تسجيل_ملف_لوجير_سجل_ميساج": "nvdlfw_inspect.logging.FileLogger.log_message",
    "نفدلفو_ينسبيكت_تسجيل_ملف_لوجير_ينيتياليز": "nvdlfw_inspect.logging.FileLogger.initialize",
    "نفدلفو_ينسبيكت_تسجيل_وراب_تينسوربورد_وريتير": "nvdlfw_inspect.logging.wrap_tensorboard_writer",
    "نفدلفو_ينسبيكت_تسجيل_ينابل_تسجيل_عند_كورينت_ستيب": "nvdlfw_inspect.logging.enable_logging_at_current_step",
    "نفدلفو_ينسبيكت_تسجيل_ينيتياليز_لوجير": "nvdlfw_inspect.logging.initialize_logger",
    "نفدلفو_ينسبيكت_ديبوج_فيتوريس_جينيريك_فيتور_ابي_جينيريك_إعداد_API_مابير": "nvdlfw_inspect.debug_features.generic_feature_api.GenericConfigAPIMapper",
    "نفدلفو_ينسبيكت_ديبوج_فيتوريس_جينيريك_فيتور_ابي_جينيريك_إعداد_API_مابير_بارس_إعداد_اند_ابي": "nvdlfw_inspect.debug_features.generic_feature_api.GenericConfigAPIMapper.parse_config_and_api",
    "نفدلفو_ينسبيكت_ديبوج_فيتوريس_جينيريك_فيتور_ابي_جينيريك_فراميورك_API": "nvdlfw_inspect.debug_features.generic_feature_api.GenericFrameworkAPI",
    "نفدلفو_ينسبيكت_ديبوج_فيتوريس_جينيريك_فيتور_ابي_جينيريك_فراميورك_API_اوتبوت_اسيرتيونس_هوك": "nvdlfw_inspect.debug_features.generic_feature_api.GenericFrameworkAPI.output_assertions_hook",
    "نفدلفو_ينسبيكت_ديبوج_فيتوريس_جينيريك_فيتور_ابي_جينيريك_فراميورك_API_راوتينج_شرط": "nvdlfw_inspect.debug_features.generic_feature_api.GenericFrameworkAPI.routing_condition",
    "نفدلفو_ينسبيكت_ديبوج_فيتوريس_جينيريك_فيتور_ابي_جينيريك_فراميورك_API_هل_مولتيبل_فيتور_ينفوكاتيون_الويد": "nvdlfw_inspect.debug_features.generic_feature_api.GenericFrameworkAPI.is_multiple_feature_invocation_allowed",
    "نفدلفو_ينسبيكت_ديبوج_فيتوريس_جينيريك_فيتور_ابي_جينيريك_فراميورك_API_ينبوت_اسيرتيونس_هوك": "nvdlfw_inspect.debug_features.generic_feature_api.GenericFrameworkAPI.input_assertions_hook",
    "نفدلفو_ينسبيكت_ديبوج_ماناجير_ديبوج_ماناجير": "nvdlfw_inspect.debug_manager.DebugManager",
    "نفدلفو_ينسبيكت_ديبوج_ماناجير_ديبوج_ماناجير_أغلق": "nvdlfw_inspect.debug_manager.DebugManager.close",
    "نفدلفو_ينسبيكت_ديبوج_ماناجير_ديبوج_ماناجير_جلب_يكستينسيون_ابي": "nvdlfw_inspect.debug_manager.DebugManager.get_extension_api",
    "نفدلفو_ينسبيكت_ديبوج_ماناجير_ديبوج_ماناجير_حمّل_إعداد": "nvdlfw_inspect.debug_manager.DebugManager.load_config",
    "نفدلفو_ينسبيكت_ديبوج_ماناجير_ديبوج_ماناجير_ستيب": "nvdlfw_inspect.debug_manager.DebugManager.step",
    "نفدلفو_ينسبيكت_ديبوج_ماناجير_ديبوج_ماناجير_قائمة_فيتوريس": "nvdlfw_inspect.debug_manager.DebugManager.list_features",
    "نفدلفو_ينسبيكت_ديبوج_ماناجير_ديبوج_ماناجير_يكسبلين_فيتوريس": "nvdlfw_inspect.debug_manager.DebugManager.explain_features",
    "نفدلفو_ينسبيكت_ديبوج_ماناجير_ديبوج_ماناجير_ينيتياليز_ترينينج_ستيب": "nvdlfw_inspect.debug_manager.DebugManager.initialize_training_step",
    "نفدلفو_ينسبيكت_ريجيستري_ابي_ميثود": "nvdlfw_inspect.registry.api_method",
    "نفدلفو_ينسبيكت_ريجيستري_ريجيستري": "nvdlfw_inspect.registry.Registry",
    "نفدلفو_ينسبيكت_ريجيستري_ريجيستري_ريجيستير_فيتور": "nvdlfw_inspect.registry.Registry.register_feature",
    "نفدلفو_ينسبيكت_ريجيستري_ريجيستري_ريجيستير_ناميسباك_ابي": "nvdlfw_inspect.registry.Registry.register_namespace_api",
    "نفدلفو_ينسبيكت_ريجيستري_ريجيستري_ريسيت": "nvdlfw_inspect.registry.Registry.reset",
    "نفدلفو_ينسبيكت_ريجيستري_ريجيستري_فاليدات_اند_ينيت": "nvdlfw_inspect.registry.Registry.validate_and_init",
    "نفدلفو_ينسبيكت_ريجيستري_ناميسباك_بيانات": "nvdlfw_inspect.registry.NamespaceData",
    "نفدلفو_ينسبيكت_وتيلس_API_ذاكرة_مؤقتة_يدينتيفير": "nvdlfw_inspect.utils.APICacheIdentifier",
    "نفدلفو_ينسبيكت_وتيلس_API_ذاكرة_مؤقتة_يدينتيفير_جلب_استدعاء_ديتيلس": "nvdlfw_inspect.utils.APICacheIdentifier.get_call_details",
    "نفدلفو_ينسبيكت_وتيلس_API_ذاكرة_مؤقتة_يدينتيفير_جلب_فريد_يدينتيفير": "nvdlfw_inspect.utils.APICacheIdentifier.get_unique_identifier",
    "نفدلفو_ينسبيكت_وتيلس_API_ذاكرة_مؤقتة_يدينتيفير_ساف_استدعاء_ديتيلس": "nvdlfw_inspect.utils.APICacheIdentifier.save_call_details",
    "نفدلفو_ينسبيكت_وتيلس_ألحق_بارينت_دوكسترينج": "nvdlfw_inspect.utils.append_parent_docstring",
    "نفدلفو_ينسبيكت_وتيلس_جاثير_الونج_أول_ديم": "nvdlfw_inspect.utils.gather_along_first_dim",
    "نفدلفو_ينسبيكت_وتيلس_جاثير_تينسور_عند_آخر_رانك": "nvdlfw_inspect.utils.gather_tensor_on_last_rank",
    "نفدلفو_ينسبيكت_وتيلس_جلب_ديستريبوتيد_رانك": "nvdlfw_inspect.utils.get_distributed_rank",
    "نفدلفو_ينسبيكت_وتيلس_جلب_ديستريبوتيد_ورلد_حجم": "nvdlfw_inspect.utils.get_distributed_world_size",
    "نفدلفو_ينسبيكت_وتيلس_سينجل_ميساج_لوجير": "nvdlfw_inspect.utils.SingleMessageLogger",
    "نفدلفو_ينسبيكت_وتيلس_سينجل_ميساج_لوجير_سجل_ميساج_ونك": "nvdlfw_inspect.utils.SingleMessageLogger.log_message_once",
    "نفدلفو_ينسبيكت_وتيلس_يمبورت_اند_يكسيك_مودول": "nvdlfw_inspect.utils.import_and_exec_module",
}

NVDLFW_INSPECT_CONSTS = {
}

IMPORT_MODULES = ['nvdlfw_inspect', 'nvdlfw_inspect.api', 'nvdlfw_inspect.base', 'nvdlfw_inspect.config_manager', 'nvdlfw_inspect.debug_features.generic_feature_api', 'nvdlfw_inspect.debug_manager', 'nvdlfw_inspect.logging', 'nvdlfw_inspect.registry', 'nvdlfw_inspect.utils']
IMPORT_CHECK = r"(?<![\w.])(?:nvdlfw_inspect)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

NVDLFW_INSPECT_HELP = [
    "# nvdlfw_inspect - مكتبة nvdlfw_inspect للغة APL",
]

_NVDLFW_INSPECT_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _nvdlfw_inspect_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in NVDLFW_INSPECT_CONSTS:
        return NVDLFW_INSPECT_CONSTS[word]
    if word in NVDLFW_INSPECT_FUNCS:
        return NVDLFW_INSPECT_FUNCS[word] + (open_paren or "")
    return match.group(0)


def NVDLFW_INSPECT_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _NVDLFW_INSPECT_TOKEN.sub(_nvdlfw_inspect_replace, text)
