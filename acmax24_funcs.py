"""مولّد تلقائياً — مكتبة acmax24 لـ APL.

مكتبة acmax24 للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية acmax24، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

ACMAX24_FUNCS = {
    "اكماكس_24_AC_أقصى_24": "acmax24.ACMax24",
    "اكماكس_24_AC_أقصى_24_إيقاف": "acmax24.ACMax24.stop",
    "اكماكس_24_AC_أقصى_24_انتظار_فور_ينيتيال_حالة": "acmax24.ACMax24.wait_for_initial_state",
    "اكماكس_24_AC_أقصى_24_بدء": "acmax24.ACMax24.start",
    "اكماكس_24_AC_أقصى_24_تشانج_ينبوت_فور_اوتبوت": "acmax24.ACMax24.change_input_for_output",
    "اكماكس_24_AC_أقصى_24_جلب_اوتبوت": "acmax24.ACMax24.get_output",
    "اكماكس_24_AC_أقصى_24_جلب_ينابليد_اوتبوتس": "acmax24.ACMax24.get_enabled_outputs",
    "اكماكس_24_AC_أقصى_24_جلب_ينابليد_ينبوتس": "acmax24.ACMax24.get_enabled_inputs",
    "اكماكس_24_AC_أقصى_24_جلب_ينبوت": "acmax24.ACMax24.get_input",
    "اكماكس_24_AC_أقصى_24_حدّث": "acmax24.ACMax24.update",
    "اكماكس_24_AC_أقصى_24_ريستور_حالة": "acmax24.ACMax24.restore_state",
    "اكماكس_24_AC_أقصى_24_ساف_حالة": "acmax24.ACMax24.save_state",
    "اكماكس_24_AC_أقصى_24_ستيب_اوتبوت_فولوم": "acmax24.ACMax24.step_output_volume",
    "اكماكس_24_AC_أقصى_24_ضبط_اوتبوت_فولوم": "acmax24.ACMax24.set_output_volume",
    "اكماكس_24_AC_أقصى_24_موت_اوتبوت": "acmax24.ACMax24.mute_output",
    "اكماكس_24_اوتبوت": "acmax24.Output",
    "اكماكس_24_ترانسبورت": "acmax24.Transport",
    "اكماكس_24_ترانسبورت_إيقاف": "acmax24.Transport.stop",
    "اكماكس_24_ترانسبورت_بدء": "acmax24.Transport.start",
    "اكماكس_24_ترانسبورت_بروسيس": "acmax24.Transport.process",
    "اكماكس_24_ترانسبورت_ترانسبورت_ثريد": "acmax24.Transport.transport_thread",
    "اكماكس_24_ترانسبورت_ترانسبورت_ثريد_رونلوب": "acmax24.Transport.transport_thread_runloop",
    "اكماكس_24_ترانسبورت_ريفريش": "acmax24.Transport.refresh",
    "اكماكس_24_ترانسبورت_ريفريش_تاسك": "acmax24.Transport.refresh_task",
    "اكماكس_24_ترانسبورت_ريفريش_سيجنال_ستاتوس": "acmax24.Transport.refresh_signal_status",
    "اكماكس_24_ترانسبورت_سيند": "acmax24.Transport.send",
    "اكماكس_24_ينبوت": "acmax24.Input",
    "اكماكس_24_ينبوت_اوتبوت": "acmax24.InputOutput",
}

ACMAX24_CONSTS = {
    "اكماكس_24_INPUT_MAX": "acmax24.INPUT_MAX",
    "اكماكس_24_SEND_مهلة": "acmax24.SEND_TIMEOUT",
    "اكماكس_24_اوتبوت_MAX": "acmax24.OUTPUT_MAX",
    "اكماكس_24_ريفريش_ينتيرفال": "acmax24.REFRESH_INTERVAL",
}

IMPORT_MODULES = ['acmax24']
IMPORT_CHECK = r"(?<![\w.])(?:acmax24)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

ACMAX24_HELP = [
    "# acmax24 - مكتبة acmax24 للغة APL",
]

_ACMAX24_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _acmax24_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in ACMAX24_CONSTS:
        return ACMAX24_CONSTS[word]
    if word in ACMAX24_FUNCS:
        return ACMAX24_FUNCS[word] + (open_paren or "")
    return match.group(0)


def ACMAX24_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _ACMAX24_TOKEN.sub(_acmax24_replace, text)
