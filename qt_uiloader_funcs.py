"""مولّد تلقائياً — مكتبة qt_uiloader لـ APL.

مكتبة src للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية src، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

QT_UILOADER_FUNCS = {
    "سرك_UI_لودير_UI_لودير": "src.UILoader.UILoader",
    "سرك_UI_لودير_UI_لودير_حمّل": "src.UILoader.UILoader.load",
    "سرك_ديتيكتور_ديتيكت_دنس_بويسونينج": "src.detector.detect_dns_poisoning",
    "سرك_ديتيكتور_هل_فاليد_يب": "src.detector.is_valid_ip",
    "سرك_ريبورت_جينيراتور_جينيرات_بدف_ريبورت": "src.report_generator.generate_pdf_report",
    "سرك_و_لوجيك_U_لوجيك": "src.u_logic.ULogic",
    "سرك_و_لوجيك_U_لوجيك_سيتوب_كونيكتيونس": "src.u_logic.ULogic.setup_connections",
    "سرك_و_لوجيك_U_لوجيك_عند_بوتون_كليكيد": "src.u_logic.ULogic.on_button_clicked",
    "سرك_و_لوجيك_U_لوجيك_عند_بوش_بوتون_كليكيد": "src.u_logic.ULogic.on_pushButton_clicked",
    "سرك_وتيلس_إنشاء_ديريكتوري_يف_نوت_يكسيستس": "src.utils.create_directory_if_not_exists",
    "سرك_وتيلس_حمّل_إعداد": "src.utils.load_config",
    "سرك_وتيلس_فورمات_دنس_ريسبونس": "src.utils.format_dns_response",
    "سرك_وتيلس_هل_سوسبيسياوس_يب": "src.utils.is_suspicious_ip",
    "سرك_وتيلس_هل_فاليد_يب": "src.utils.is_valid_ip",
}

QT_UILOADER_CONSTS = {
}

IMPORT_MODULES = ['src', 'src.UILoader', 'src.detector', 'src.report_generator', 'src.u_logic', 'src.utils']
IMPORT_CHECK = r"(?<![\w.])(?:src)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

QT_UILOADER_HELP = [
    "# qt_uiloader - مكتبة src للغة APL",
]

_QT_UILOADER_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _qt_uiloader_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in QT_UILOADER_CONSTS:
        return QT_UILOADER_CONSTS[word]
    if word in QT_UILOADER_FUNCS:
        return QT_UILOADER_FUNCS[word] + (open_paren or "")
    return match.group(0)


def QT_UILOADER_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _QT_UILOADER_TOKEN.sub(_qt_uiloader_replace, text)
