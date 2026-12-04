"""مولّد تلقائياً — مكتبة mcp_server_time لـ APL.

مكتبة mcp_server_time للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية mcp_server_time، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

MCP_SERVER_TIME_FUNCS = {
    "مكب_سيرفير_وقت_ترانسبورت_شغّل": "mcp_server_time.transport.run",
    "مكب_سيرفير_وقت_ترانسبورت_لوكالهوست_وريجين_ميدليوار": "mcp_server_time.transport.LocalhostOriginMiddleware",
    "مكب_سيرفير_وقت_ترانسبورت_هتب_يندبوينت": "mcp_server_time.transport.http_endpoint",
    "مكب_سيرفير_وقت_ترانسبورت_وريجين_الويد": "mcp_server_time.transport.origin_allowed",
    "مكب_سيرفير_وقت_سيرفير_إنشاء_سيرفير": "mcp_server_time.server.create_server",
    "مكب_سيرفير_وقت_سيرفير_جلب_زونينفو": "mcp_server_time.server.get_zoneinfo",
    "مكب_سيرفير_وقت_سيرفير_جلب_لوكال_تز": "mcp_server_time.server.get_local_tz",
    "مكب_سيرفير_وقت_سيرفير_حمّل_زونينفو": "mcp_server_time.server.load_zoneinfo",
    "مكب_سيرفير_وقت_سيرفير_ريجيكت_ونكنون_تولس": "mcp_server_time.server.reject_unknown_tools",
    "مكب_سيرفير_وقت_سيرفير_ريكوير": "mcp_server_time.server.require",
    "مكب_سيرفير_وقت_سيرفير_سيرف": "mcp_server_time.server.serve",
    "مكب_سيرفير_وقت_سيرفير_لاتير_وكورينك": "mcp_server_time.server.LaterOccurrence",
    "مكب_سيرفير_وقت_سيرفير_وقت_تولس": "mcp_server_time.server.TimeTools",
    "مكب_سيرفير_وقت_سيرفير_وقت_سيرفير": "mcp_server_time.server.TimeServer",
    "مكب_سيرفير_وقت_سيرفير_وقت_سيرفير_جلب_كورينت_وقت": "mcp_server_time.server.TimeServer.get_current_time",
    "مكب_سيرفير_وقت_سيرفير_وقت_سيرفير_جلب_وقت_اجو": "mcp_server_time.server.TimeServer.get_time_ago",
    "مكب_سيرفير_وقت_سيرفير_وقت_سيرفير_كونفيرت_وقت": "mcp_server_time.server.TimeServer.convert_time",
    "مكب_سيرفير_وقت_سيرفير_وقت_كونفيرسيون_نتيجة": "mcp_server_time.server.TimeConversionResult",
    "مكب_سيرفير_وقت_سيرفير_وقت_كونفيرسيون_ينبوت": "mcp_server_time.server.TimeConversionInput",
    "مكب_سيرفير_وقت_سيرفير_وقت_نتيجة": "mcp_server_time.server.TimeResult",
    "مكب_سيرفير_وقت_مين": "mcp_server_time.main",
}

MCP_SERVER_TIME_CONSTS = {
    "مكب_سيرفير_وقت_ترانسبورت_افتراضي_HOST": "mcp_server_time.transport.DEFAULT_HOST",
    "مكب_سيرفير_وقت_ترانسبورت_افتراضي_PORT": "mcp_server_time.transport.DEFAULT_PORT",
    "مكب_سيرفير_وقت_سيرفير_سيرفير_فيرسيون": "mcp_server_time.server.SERVER_VERSION",
    "مكب_سيرفير_وقت_سيرفير_وقت_تولس_GET_TIME_AGO": "mcp_server_time.server.TimeTools.GET_TIME_AGO",
    "مكب_سيرفير_وقت_سيرفير_وقت_تولس_GET_كورينت_TIME": "mcp_server_time.server.TimeTools.GET_CURRENT_TIME",
    "مكب_سيرفير_وقت_سيرفير_وقت_تولس_كونفيرت_TIME": "mcp_server_time.server.TimeTools.CONVERT_TIME",
    "مكب_سيرفير_وقت_سيرفير_ينفاليد_بارامس": "mcp_server_time.server.INVALID_PARAMS",
}

IMPORT_MODULES = ['mcp_server_time', 'mcp_server_time.server', 'mcp_server_time.transport']
IMPORT_CHECK = r"(?<![\w.])(?:mcp_server_time)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

MCP_SERVER_TIME_HELP = [
    "# mcp_server_time - مكتبة mcp_server_time للغة APL",
]

_MCP_SERVER_TIME_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _mcp_server_time_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in MCP_SERVER_TIME_CONSTS:
        return MCP_SERVER_TIME_CONSTS[word]
    if word in MCP_SERVER_TIME_FUNCS:
        return MCP_SERVER_TIME_FUNCS[word] + (open_paren or "")
    return match.group(0)


def MCP_SERVER_TIME_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _MCP_SERVER_TIME_TOKEN.sub(_mcp_server_time_replace, text)
