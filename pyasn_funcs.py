"""مولّد تلقائياً — مكتبة pyasn لـ APL.

مكتبة pyasn للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية pyasn، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PYASN_FUNCS = {
    "بياسن_بياسن": "pyasn.pyasn",
    "بياسن_بياسن_جلب_اس_اسم": "pyasn.pyasn.get_as_name",
    "بياسن_بياسن_جلب_اس_بريفيكسيس": "pyasn.pyasn.get_as_prefixes",
    "بياسن_بياسن_جلب_اس_بريفيكسيس_يفيكتيف": "pyasn.pyasn.get_as_prefixes_effective",
    "بياسن_بياسن_جلب_اس_حجم": "pyasn.pyasn.get_as_size",
    "بياسن_بياسن_راديكس_راديكس": "pyasn.pyasn_radix.Radix",
    "بياسن_بياسن_كونفيرت_32_بيت_إلى_اسدوت_اسن_فورمات": "pyasn.pyasn.convert_32bit_to_asdot_asn_format",
    "بياسن_بياسن_كونفيرت_اسدوت_إلى_32_بيت_اسن": "pyasn.pyasn.convert_asdot_to_32bit_asn",
    "بياسن_بياسن_لوكوب": "pyasn.pyasn.lookup",
    "بياسن_مرتكس_افتح_ارتشيف": "pyasn.mrtx.open_archive",
    "بياسن_مرتكس_بارس_مرت_ملف": "pyasn.mrtx.parse_mrt_file",
    "بياسن_مرتكس_بجب_اتريبوت": "pyasn.mrtx.BgpAttribute",
    "بياسن_مرتكس_بجب_اتريبوت_مسار_ديتيل": "pyasn.mrtx.BgpAttribute.path_detail",
    "بياسن_مرتكس_فرّغ_بريفيكسيس_إلى_ملف": "pyasn.mrtx.dump_prefixes_to_file",
    "بياسن_مرتكس_فرّغ_بريفيكسيس_إلى_نص_ملف": "pyasn.mrtx.dump_prefixes_to_text_file",
    "بياسن_مرتكس_فرّغ_سكرين_مرت_ملف": "pyasn.mrtx.dump_screen_mrt_file",
    "بياسن_مرتكس_مرت_TD_1_ريكورد": "pyasn.mrtx.MrtTD1Record",
    "بياسن_مرتكس_مرت_TD_2_ريكورد": "pyasn.mrtx.MrtTD2Record",
    "بياسن_مرتكس_مرت_ريكورد": "pyasn.mrtx.MrtRecord",
    "بياسن_مرتكس_مرت_ريكورد_التالي_فرّغ_تابل_ريكورد": "pyasn.mrtx.MrtRecord.next_dump_table_record",
    "بياسن_مرتكس_مرت_ريكورد_جلب_أول_وريجين_اس": "pyasn.mrtx.MrtRecord.get_first_origin_as",
    "بياسن_مرتكس_هل_اسن_بوجوس": "pyasn.mrtx.is_asn_bogus",
}

PYASN_CONSTS = {
    "بياسن_مرتكس_AF_INET": "pyasn.mrtx.AF_INET",
    "بياسن_مرتكس_AF_INET6": "pyasn.mrtx.AF_INET6",
    "بياسن_مرتكس_IS_بيثون2": "pyasn.mrtx.IS_PYTHON2",
    "بياسن_مرتكس_بجب_اتريبوت_ATTR_AS_PATH": "pyasn.mrtx.BgpAttribute.ATTR_AS_PATH",
    "بياسن_مرتكس_مرت_ريكورد_T2_PEER_INDEX": "pyasn.mrtx.MrtRecord.T2_PEER_INDEX",
    "بياسن_مرتكس_مرت_ريكورد_T2_RIB_IPV4": "pyasn.mrtx.MrtRecord.T2_RIB_IPV4",
    "بياسن_مرتكس_مرت_ريكورد_T2_RIB_IPV6": "pyasn.mrtx.MrtRecord.T2_RIB_IPV6",
    "بياسن_مرتكس_مرت_ريكورد_TYPE_TABLE_DUMP": "pyasn.mrtx.MrtRecord.TYPE_TABLE_DUMP",
    "بياسن_مرتكس_مرت_ريكورد_TYPE_TABLE_DUMP_V2": "pyasn.mrtx.MrtRecord.TYPE_TABLE_DUMP_V2",
}

IMPORT_MODULES = ['pyasn', 'pyasn.mrtx', 'pyasn.pyasn_radix']
IMPORT_CHECK = r"(?<![\w.])(?:pyasn)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PYASN_HELP = [
    "# pyasn - مكتبة pyasn للغة APL",
]

_PYASN_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pyasn_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PYASN_CONSTS:
        return PYASN_CONSTS[word]
    if word in PYASN_FUNCS:
        return PYASN_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PYASN_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PYASN_TOKEN.sub(_pyasn_replace, text)
