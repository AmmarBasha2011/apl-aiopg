"""مولّد تلقائياً — مكتبة aiopg لـ APL.

مكتبة aiopg للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية aiopg، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

AIOPG_FUNCS = {
    "يوبج_بول_إنشاء_بول": "aiopg.pool.create_pool",
    "يوبج_بول_بول": "aiopg.pool.Pool",
    "يوبج_بول_بول_أغلق": "aiopg.pool.Pool.close",
    "يوبج_بول_بول_اكوير": "aiopg.pool.Pool.acquire",
    "يوبج_بول_بول_امسح": "aiopg.pool.Pool.clear",
    "يوبج_بول_بول_انتظار_كلوسيد": "aiopg.pool.Pool.wait_closed",
    "يوبج_بول_بول_تيرمينات": "aiopg.pool.Pool.terminate",
    "يوبج_بول_بول_ريليس": "aiopg.pool.Pool.release",
    "يوبج_بول_بول_فروم_بول_فيل": "aiopg.pool.Pool.from_pool_fill",
    "يوبج_بول_بول_كورسور": "aiopg.pool.Pool.cursor",
    "يوبج_فيرسيون_معلومات": "aiopg.VersionInfo",
    "يوبج_كونيكتيون_افتراضي_كومبيلير": "aiopg.connection.DefaultCompiler",
    "يوبج_كونيكتيون_اقرأ_كوميتيد_كومبيلير": "aiopg.connection.ReadCommittedCompiler",
    "يوبج_كونيكتيون_ترانساكتيون": "aiopg.connection.Transaction",
    "يوبج_كونيكتيون_ترانساكتيون_بداية": "aiopg.connection.Transaction.begin",
    "يوبج_كونيكتيون_ترانساكتيون_بوينت": "aiopg.connection.Transaction.point",
    "يوبج_كونيكتيون_ترانساكتيون_رولباك": "aiopg.connection.Transaction.rollback",
    "يوبج_كونيكتيون_ترانساكتيون_رولباك_سافيبوينت": "aiopg.connection.Transaction.rollback_savepoint",
    "يوبج_كونيكتيون_ترانساكتيون_ريليس_سافيبوينت": "aiopg.connection.Transaction.release_savepoint",
    "يوبج_كونيكتيون_ترانساكتيون_سافيبوينت": "aiopg.connection.Transaction.savepoint",
    "يوبج_كونيكتيون_ترانساكتيون_كوميت": "aiopg.connection.Transaction.commit",
    "يوبج_كونيكتيون_ديسكونيكت": "aiopg.connection.disconnect",
    "يوبج_كونيكتيون_ريبيتابل_اقرأ_كومبيلير": "aiopg.connection.RepeatableReadCompiler",
    "يوبج_كونيكتيون_سيرياليزابل_كومبيلير": "aiopg.connection.SerializableCompiler",
    "يوبج_كونيكتيون_كورسور": "aiopg.connection.Cursor",
    "يوبج_كونيكتيون_كورسور_أغلق": "aiopg.connection.Cursor.close",
    "يوبج_كونيكتيون_كورسور_انسخ_إلى": "aiopg.connection.Cursor.copy_to",
    "يوبج_كونيكتيون_كورسور_انسخ_فروم": "aiopg.connection.Cursor.copy_from",
    "يوبج_كونيكتيون_كورسور_انسخ_يكسبيرت": "aiopg.connection.Cursor.copy_expert",
    "يوبج_كونيكتيون_كورسور_بداية": "aiopg.connection.Cursor.begin",
    "يوبج_كونيكتيون_كورسور_بداية_نيستيد": "aiopg.connection.Cursor.begin_nested",
    "يوبج_كونيكتيون_كورسور_سكرول": "aiopg.connection.Cursor.scroll",
    "يوبج_كونيكتيون_كورسور_سيتاوتبوتسيز": "aiopg.connection.Cursor.setoutputsize",
    "يوبج_كونيكتيون_كورسور_سيتينبوتسيزيس": "aiopg.connection.Cursor.setinputsizes",
    "يوبج_كونيكتيون_كورسور_فيتشال": "aiopg.connection.Cursor.fetchall",
    "يوبج_كونيكتيون_كورسور_فيتشماني": "aiopg.connection.Cursor.fetchmany",
    "يوبج_كونيكتيون_كورسور_فيتشون": "aiopg.connection.Cursor.fetchone",
    "يوبج_كونيكتيون_كورسور_كالبروك": "aiopg.connection.Cursor.callproc",
    "يوبج_كونيكتيون_كورسور_موجريفي": "aiopg.connection.Cursor.mogrify",
    "يوبج_كونيكتيون_كورسور_نيكستسيت": "aiopg.connection.Cursor.nextset",
    "يوبج_كونيكتيون_كورسور_يكسيكوت": "aiopg.connection.Cursor.execute",
    "يوبج_كونيكتيون_كورسور_يكسيكوتيماني": "aiopg.connection.Cursor.executemany",
    "يوبج_كونيكتيون_كونيكت": "aiopg.connection.connect",
    "يوبج_كونيكتيون_كونيكتيون": "aiopg.connection.Connection",
    "يوبج_كونيكتيون_كونيكتيون_أغلق": "aiopg.connection.Connection.close",
    "يوبج_كونيكتيون_كونيكتيون_تبك_بداية": "aiopg.connection.Connection.tpc_begin",
    "يوبج_كونيكتيون_كونيكتيون_تبك_بريبار": "aiopg.connection.Connection.tpc_prepare",
    "يوبج_كونيكتيون_كونيكتيون_تبك_رولباك": "aiopg.connection.Connection.tpc_rollback",
    "يوبج_كونيكتيون_كونيكتيون_تبك_ريكوفير": "aiopg.connection.Connection.tpc_recover",
    "يوبج_كونيكتيون_كونيكتيون_تبك_كوميت": "aiopg.connection.Connection.tpc_commit",
    "يوبج_كونيكتيون_كونيكتيون_جلب_باراميتير_ستاتوس": "aiopg.connection.Connection.get_parameter_status",
    "يوبج_كونيكتيون_كونيكتيون_جلب_باكيند_بيد": "aiopg.connection.Connection.get_backend_pid",
    "يوبج_كونيكتيون_كونيكتيون_جلب_ترانساكتيون_ستاتوس": "aiopg.connection.Connection.get_transaction_status",
    "يوبج_كونيكتيون_كونيكتيون_رولباك": "aiopg.connection.Connection.rollback",
    "يوبج_كونيكتيون_كونيكتيون_ريسيت": "aiopg.connection.Connection.reset",
    "يوبج_كونيكتيون_كونيكتيون_ضبط_سيسيون": "aiopg.connection.Connection.set_session",
    "يوبج_كونيكتيون_كونيكتيون_ضبط_كلينت_ينكودينج": "aiopg.connection.Connection.set_client_encoding",
    "يوبج_كونيكتيون_كونيكتيون_ضبط_يسولاتيون_ليفيل": "aiopg.connection.Connection.set_isolation_level",
    "يوبج_كونيكتيون_كونيكتيون_كانسيل": "aiopg.connection.Connection.cancel",
    "يوبج_كونيكتيون_كونيكتيون_كسيد": "aiopg.connection.Connection.xid",
    "يوبج_كونيكتيون_كونيكتيون_كورسور": "aiopg.connection.Connection.cursor",
    "يوبج_كونيكتيون_كونيكتيون_كوميت": "aiopg.connection.Connection.commit",
    "يوبج_كونيكتيون_كونيكتيون_لوبجيكت": "aiopg.connection.Connection.lobject",
    "يوبج_كونيكتيون_كونيكتيون_يسيكسيكوتينج": "aiopg.connection.Connection.isexecuting",
    "يوبج_كونيكتيون_يسولاتيون_كومبيلير": "aiopg.connection.IsolationCompiler",
    "يوبج_كونيكتيون_يسولاتيون_كومبيلير_بداية": "aiopg.connection.IsolationCompiler.begin",
    "يوبج_كونيكتيون_يسولاتيون_كومبيلير_رولباك": "aiopg.connection.IsolationCompiler.rollback",
    "يوبج_كونيكتيون_يسولاتيون_كومبيلير_رولباك_سافيبوينت": "aiopg.connection.IsolationCompiler.rollback_savepoint",
    "يوبج_كونيكتيون_يسولاتيون_كومبيلير_ريليس_سافيبوينت": "aiopg.connection.IsolationCompiler.release_savepoint",
    "يوبج_كونيكتيون_يسولاتيون_كومبيلير_سافيبوينت": "aiopg.connection.IsolationCompiler.savepoint",
    "يوبج_كونيكتيون_يسولاتيون_كومبيلير_كوميت": "aiopg.connection.IsolationCompiler.commit",
    "يوبج_كونيكتيون_يسولاتيون_ليفيل": "aiopg.connection.IsolationLevel",
    "يوبج_وتيلس_إنشاء_كومبليتيد_فوتور": "aiopg.utils.create_completed_future",
    "يوبج_وتيلس_جلب_رونينج_لوب": "aiopg.utils.get_running_loop",
    "يوبج_وتيلس_كلوسابل_كويوي": "aiopg.utils.ClosableQueue",
    "يوبج_وتيلس_كلوسابل_كويوي_أغلق": "aiopg.utils.ClosableQueue.close",
    "يوبج_وتيلس_كلوسابل_كويوي_جلب": "aiopg.utils.ClosableQueue.get",
    "يوبج_وتيلس_كلوسابل_كويوي_جلب_نويت": "aiopg.utils.ClosableQueue.get_nowait",
    "يوبج_وتيلس_كلوسابل_كويوي_قسيز": "aiopg.utils.ClosableQueue.qsize",
    "يوبج_وتيلس_كلوسابل_كويوي_يمبتي": "aiopg.utils.ClosableQueue.empty",
}

AIOPG_CONSTS = {
    "يوبج_افتراضي_مهلة": "aiopg.DEFAULT_TIMEOUT",
    "يوبج_بول_مهلة": "aiopg.pool.TIMEOUT",
    "يوبج_كونيكتيون_مهلة": "aiopg.connection.TIMEOUT",
    "يوبج_كونيكتيون_وساينوتسوك": "aiopg.connection.WSAENOTSOCK",
}

IMPORT_MODULES = ['aiopg', 'aiopg.connection', 'aiopg.pool', 'aiopg.utils']
IMPORT_CHECK = r"(?<![\w.])(?:aiopg)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

AIOPG_HELP = [
    "# aiopg - مكتبة aiopg للغة APL",
]

_AIOPG_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _aiopg_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in AIOPG_CONSTS:
        return AIOPG_CONSTS[word]
    if word in AIOPG_FUNCS:
        return AIOPG_FUNCS[word] + (open_paren or "")
    return match.group(0)


def AIOPG_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _AIOPG_TOKEN.sub(_aiopg_replace, text)
