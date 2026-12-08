"""مولّد تلقائياً — مكتبة pinginstaller لـ APL.

مكتبة pinginstaller للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية pinginstaller، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PINGINSTALLER_FUNCS = {
    "بينجينستالير_تشيك_افيلابل_وبداتيس_تشيك": "pinginstaller.check_available_updates.check",
    "بينجينستالير_دونلود_يمل_جلب_يمل": "pinginstaller.download_yml.get_yml",
    "بينجينستالير_وتيلس_بورج_باكاج_ذاكرة_مؤقتة": "pinginstaller.utils.purge_package_cache",
    "بينجينستالير_وتيلس_جلب_افتراضي_ينف_بريفيكس": "pinginstaller.utils.get_default_env_prefix",
    "بينجينستالير_وتيلس_جلب_فيربوسيتي_أعلام": "pinginstaller.utils.get_verbosity_flags",
    "بينجينستالير_وتيلس_جلب_كوندا_مفتاح": "pinginstaller.utils.get_conda_key",
    "بينجينستالير_وتيلس_جلب_مامبا_ور_كوندا": "pinginstaller.utils.get_mamba_or_conda",
    "بينجينستالير_وتيلس_كوندا_ينف_يكسيستس": "pinginstaller.utils.conda_env_exists",
    "بينجينستالير_وتيلس_كونفيجور_شورت_بكجس_دير": "pinginstaller.utils.configure_short_pkgs_dir",
    "بينجينستالير_وتيلس_لونج_مسار": "pinginstaller.utils.long_path",
    "بينجينستالير_وتيلس_وارن_يف_ونيدريف": "pinginstaller.utils.warn_if_onedrive",
    "بينجينستالير_وتيلس_ينستال_هاوسيكيبينج": "pinginstaller.utils.install_housekeeping",
    "بينجينستالير_ينستال_حدّث_حدّث": "pinginstaller.Install_Update.update",
    "بينجينستالير_ينستال_حدّث_حدّث_بينجينستالير": "pinginstaller.Install_Update.update_pinginstaller",
    "بينجينستالير_ينستال_حدّث_فيكس_غوستفيسيون_كبو": "pinginstaller.Install_Update.fix_ghostvision_cpu",
    "بينجينستالير_ينستال_حدّث_ينستال": "pinginstaller.Install_Update.install",
    "بينجينستالير_ينستال_حدّث_ينستال_حدّث": "pinginstaller.Install_Update.install_update",
    "بينجينستالير_ينستال_حدّث_ينسور_ويزارد_ينفيرونمينت": "pinginstaller.Install_Update.ensure_wizard_environment",
}

PINGINSTALLER_CONSTS = {
    "بينجينستالير_ينستال_حدّث_بينجويزارد_ENV_YML": "pinginstaller.Install_Update.PINGWIZARD_ENV_YML",
}

IMPORT_MODULES = ['pinginstaller', 'pinginstaller.Install_Update', 'pinginstaller.check_available_updates', 'pinginstaller.download_yml', 'pinginstaller.utils']
IMPORT_CHECK = r"(?<![\w.])(?:pinginstaller)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PINGINSTALLER_HELP = [
    "# pinginstaller - مكتبة pinginstaller للغة APL",
]

_PINGINSTALLER_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pinginstaller_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PINGINSTALLER_CONSTS:
        return PINGINSTALLER_CONSTS[word]
    if word in PINGINSTALLER_FUNCS:
        return PINGINSTALLER_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PINGINSTALLER_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PINGINSTALLER_TOKEN.sub(_pinginstaller_replace, text)
