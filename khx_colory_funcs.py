"""مولّد تلقائياً — مكتبة khx_colory لـ APL.

مكتبة khx_colory للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية khx_colory، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

KHX_COLORY_FUNCS = {
    "خكس_كولوري_ستيليس_بارس_ستيل": "khx_colory.styles.parse_style",
    "خكس_كولوري_ستيليس_جلب_افيلابل_ستيليس": "khx_colory.styles.get_available_styles",
    "خكس_كولوري_ستيليس_جلب_ستيل": "khx_colory.styles.get_style",
    "خكس_كولوري_ستيليس_ستيل": "khx_colory.styles.Style",
    "خكس_كولوري_ستيليس_ستيل_ابلي": "khx_colory.styles.Style.apply",
    "خكس_كولوري_ستيليس_ستيل_افيلابل_ستيليس": "khx_colory.styles.Style.available_styles",
    "خكس_كولوري_ستيليس_ستيل_ريسيت": "khx_colory.styles.Style.reset",
    "خكس_كولوري_ستيليس_ستيل_كومبيناتيون": "khx_colory.styles.StyleCombination",
    "خكس_كولوري_ستيليس_ستيل_كومبيناتيون_أضف_ستيل": "khx_colory.styles.StyleCombination.add_style",
    "خكس_كولوري_ستيليس_ستيل_كومبيناتيون_ابلي": "khx_colory.styles.StyleCombination.apply",
    "خكس_كولوري_ستيليس_ستيل_كومبيناتيون_احذف_ستيل": "khx_colory.styles.StyleCombination.remove_style",
    "خكس_كولوري_ستيليس_ستيل_كومبيناتيون_ريسيت": "khx_colory.styles.StyleCombination.reset",
    "خكس_كولوري_ستيليس_ستيل_نوع": "khx_colory.styles.StyleType",
    "خكس_كولوري_ستيليس_ستيليس": "khx_colory.styles.Styles",
    "خكس_كولوري_كلي_إنشاء_بارسير": "khx_colory.cli.create_parser",
    "خكس_كولوري_كلي_كمد_برينت": "khx_colory.cli.cmd_print",
    "خكس_كولوري_كلي_كمد_ديمو": "khx_colory.cli.cmd_demo",
    "خكس_كولوري_كلي_كمد_قائمة": "khx_colory.cli.cmd_list",
    "خكس_كولوري_كلي_مين": "khx_colory.cli.main",
    "خكس_كولوري_كور_ديمو": "khx_colory.core.demo",
    "خكس_كولوري_كور_ضبط_كولور_ينابليد": "khx_colory.core.set_color_enabled",
    "خكس_كولوري_كور_كولوري": "khx_colory.core.Colory",
    "خكس_كولوري_كور_كولوري_إنشاء_نص": "khx_colory.core.Colory.create_text",
    "خكس_كولوري_كور_كولوري_برينت_نص": "khx_colory.core.Colory.print_text",
    "خكس_كولوري_كور_كولوري_جلب_افيلابل_ستيليس": "khx_colory.core.Colory.get_available_styles",
    "خكس_كولوري_كور_كولوري_جلب_افيلابل_كولورس": "khx_colory.core.Colory.get_available_colors",
    "خكس_كولوري_كور_كولوري_ديسابل_كولور": "khx_colory.core.Colory.disable_color",
    "خكس_كولوري_كور_كولوري_ديمو_توافيق": "khx_colory.core.Colory.demo_combinations",
    "خكس_كولوري_كور_كولوري_ديمو_ستيليس": "khx_colory.core.Colory.demo_styles",
    "خكس_كولوري_كور_كولوري_ديمو_كل": "khx_colory.core.Colory.demo_all",
    "خكس_كولوري_كور_كولوري_ديمو_كولورس": "khx_colory.core.Colory.demo_colors",
    "خكس_كولوري_كور_كولوري_كولوريد_نص": "khx_colory.core.Colory.colored_text",
    "خكس_كولوري_كور_كولوري_هل_كولور_ينابليد": "khx_colory.core.Colory.is_color_enabled",
    "خكس_كولوري_كور_كولوري_ينابل_كولور": "khx_colory.core.Colory.enable_color",
    "خكس_كولوري_كور_هل_كولور_ينابليد": "khx_colory.core.is_color_enabled",
    "خكس_كولوري_كولورس_جلب_افيلابل_كولورس": "khx_colory.colors.get_available_colors",
    "خكس_كولوري_كولورس_جلب_كولور": "khx_colory.colors.get_color",
    "خكس_كولوري_كولورس_كولور": "khx_colory.colors.Color",
    "خكس_كولوري_كولورس_كولور_RGB": "khx_colory.colors.ColorRGB",
    "خكس_كولوري_كولورس_كولور_RGB_إلى_هيكس": "khx_colory.colors.ColorRGB.to_hex",
    "خكس_كولوري_كولورس_كولور_RGB_بج": "khx_colory.colors.ColorRGB.bg",
    "خكس_كولوري_كولورس_كولور_RGB_فج": "khx_colory.colors.ColorRGB.fg",
    "خكس_كولوري_كولورس_كولور_RGB_فروم_هيكس": "khx_colory.colors.ColorRGB.from_hex",
    "خكس_كولوري_كولورس_كولور_افيلابل_كولورس": "khx_colory.colors.Color.available_colors",
    "خكس_كولوري_كولورس_كولور_بج": "khx_colory.colors.Color.bg",
    "خكس_كولوري_كولورس_كولور_فج": "khx_colory.colors.Color.fg",
    "خكس_كولوري_كولورس_كولور_نوع": "khx_colory.colors.ColorType",
    "خكس_كولوري_كولورس_كولورس": "khx_colory.colors.Colors",
    "خكس_كولوري_كويك_برينت": "khx_colory.quick_print",
    "خكس_كولوري_كويك_كولوريد": "khx_colory.quick_colored",
    "خكس_كولوري_نص_برينت_كولوريد": "khx_colory.text.print_colored",
    "خكس_كولوري_نص_بلاك": "khx_colory.text.black",
    "خكس_كولوري_نص_بلوي": "khx_colory.text.blue",
    "خكس_كولوري_نص_بولد": "khx_colory.text.bold",
    "خكس_كولوري_نص_جرين": "khx_colory.text.green",
    "خكس_كولوري_نص_جلب_نص_طول": "khx_colory.text.get_text_length",
    "خكس_كولوري_نص_ريد": "khx_colory.text.red",
    "خكس_كولوري_نص_ستريب_انسي": "khx_colory.text.strip_ansi",
    "خكس_كولوري_نص_ستريكيثراوغ": "khx_colory.text.strikethrough",
    "خكس_كولوري_نص_سيان": "khx_colory.text.cyan",
    "خكس_كولوري_نص_كولور_نص": "khx_colory.text.ColorText",
    "خكس_كولوري_نص_كولور_نص_انسخ": "khx_colory.text.ColorText.copy",
    "خكس_كولوري_نص_كولور_نص_ريندير": "khx_colory.text.ColorText.render",
    "خكس_كولوري_نص_كولوريد": "khx_colory.text.colored",
    "خكس_كولوري_نص_ماجينتا": "khx_colory.text.magenta",
    "خكس_كولوري_نص_ونديرلين": "khx_colory.text.underline",
    "خكس_كولوري_نص_وهيت": "khx_colory.text.white",
    "خكس_كولوري_نص_يتاليك": "khx_colory.text.italic",
    "خكس_كولوري_نص_يلو": "khx_colory.text.yellow",
}

KHX_COLORY_CONSTS = {
    "خكس_كولوري_ستيليس_ستيل_RESET_ALL": "khx_colory.styles.Style.RESET_ALL",
    "خكس_كولوري_كولورس_كولور_RESET": "khx_colory.colors.Color.RESET",
    "خكس_كولوري_كولورس_كولور_RESET_BG": "khx_colory.colors.Color.RESET_BG",
    "خكس_كولوري_كولورس_كولور_RESET_FG": "khx_colory.colors.Color.RESET_FG",
}

IMPORT_MODULES = ['khx_colory', 'khx_colory.cli', 'khx_colory.colors', 'khx_colory.core', 'khx_colory.styles', 'khx_colory.text']
IMPORT_CHECK = r"(?<![\w.])(?:khx_colory)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

KHX_COLORY_HELP = [
    "# khx_colory - مكتبة khx_colory للغة APL",
]

_KHX_COLORY_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _khx_colory_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in KHX_COLORY_CONSTS:
        return KHX_COLORY_CONSTS[word]
    if word in KHX_COLORY_FUNCS:
        return KHX_COLORY_FUNCS[word] + (open_paren or "")
    return match.group(0)


def KHX_COLORY_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _KHX_COLORY_TOKEN.sub(_khx_colory_replace, text)
