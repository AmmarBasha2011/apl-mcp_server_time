Last updated: 2026-12-04

# مكتبة mcp_server_time للغة APL

مكتبة mcp_server_time للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `mcp_server_time`.

## التثبيت

```
عمار مكتبة تحميل mcp_server_time
```

أو من داخل مشروعك:

```apl
استورد mcp_server_time
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `mcp_server_time`، فلازم تكون متسطبة:

```
pip install mcp-server-time
```

## الكلمات اللي بتضيفها

**28 عنصراً عربياً** (الدوال: 21، الثوابت: 7).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `مكب_سيرفير_وقت_ترانسبورت_شغّل` | `mcp_server_time.transport.run` | دالة |
| `مكب_سيرفير_وقت_ترانسبورت_لوكالهوست_وريجين_ميدليوار` | `mcp_server_time.transport.LocalhostOriginMiddleware` | دالة |
| `مكب_سيرفير_وقت_ترانسبورت_هتب_يندبوينت` | `mcp_server_time.transport.http_endpoint` | دالة |
| `مكب_سيرفير_وقت_ترانسبورت_وريجين_الويد` | `mcp_server_time.transport.origin_allowed` | دالة |
| `مكب_سيرفير_وقت_سيرفير_إنشاء_سيرفير` | `mcp_server_time.server.create_server` | دالة |
| `مكب_سيرفير_وقت_سيرفير_جلب_زونينفو` | `mcp_server_time.server.get_zoneinfo` | دالة |
| `مكب_سيرفير_وقت_سيرفير_جلب_لوكال_تز` | `mcp_server_time.server.get_local_tz` | دالة |
| `مكب_سيرفير_وقت_سيرفير_حمّل_زونينفو` | `mcp_server_time.server.load_zoneinfo` | دالة |
| `مكب_سيرفير_وقت_سيرفير_ريجيكت_ونكنون_تولس` | `mcp_server_time.server.reject_unknown_tools` | دالة |
| `مكب_سيرفير_وقت_سيرفير_ريكوير` | `mcp_server_time.server.require` | دالة |
| `مكب_سيرفير_وقت_سيرفير_سيرف` | `mcp_server_time.server.serve` | دالة |
| `مكب_سيرفير_وقت_سيرفير_لاتير_وكورينك` | `mcp_server_time.server.LaterOccurrence` | دالة |
| `مكب_سيرفير_وقت_سيرفير_وقت_تولس` | `mcp_server_time.server.TimeTools` | دالة |
| `مكب_سيرفير_وقت_سيرفير_وقت_سيرفير` | `mcp_server_time.server.TimeServer` | دالة |
| `مكب_سيرفير_وقت_سيرفير_وقت_سيرفير_جلب_كورينت_وقت` | `mcp_server_time.server.TimeServer.get_current_time` | دالة |
| `مكب_سيرفير_وقت_سيرفير_وقت_سيرفير_جلب_وقت_اجو` | `mcp_server_time.server.TimeServer.get_time_ago` | دالة |
| `مكب_سيرفير_وقت_سيرفير_وقت_سيرفير_كونفيرت_وقت` | `mcp_server_time.server.TimeServer.convert_time` | دالة |
| `مكب_سيرفير_وقت_سيرفير_وقت_كونفيرسيون_نتيجة` | `mcp_server_time.server.TimeConversionResult` | دالة |
| `مكب_سيرفير_وقت_سيرفير_وقت_كونفيرسيون_ينبوت` | `mcp_server_time.server.TimeConversionInput` | دالة |
| `مكب_سيرفير_وقت_سيرفير_وقت_نتيجة` | `mcp_server_time.server.TimeResult` | دالة |
| `مكب_سيرفير_وقت_مين` | `mcp_server_time.main` | دالة |
| `مكب_سيرفير_وقت_ترانسبورت_افتراضي_HOST` | `mcp_server_time.transport.DEFAULT_HOST` | ثابت |
| `مكب_سيرفير_وقت_ترانسبورت_افتراضي_PORT` | `mcp_server_time.transport.DEFAULT_PORT` | ثابت |
| `مكب_سيرفير_وقت_سيرفير_سيرفير_فيرسيون` | `mcp_server_time.server.SERVER_VERSION` | ثابت |
| `مكب_سيرفير_وقت_سيرفير_وقت_تولس_GET_TIME_AGO` | `mcp_server_time.server.TimeTools.GET_TIME_AGO` | ثابت |
| `مكب_سيرفير_وقت_سيرفير_وقت_تولس_GET_كورينت_TIME` | `mcp_server_time.server.TimeTools.GET_CURRENT_TIME` | ثابت |
| `مكب_سيرفير_وقت_سيرفير_وقت_تولس_كونفيرت_TIME` | `mcp_server_time.server.TimeTools.CONVERT_TIME` | ثابت |
| `مكب_سيرفير_وقت_سيرفير_ينفاليد_بارامس` | `mcp_server_time.server.INVALID_PARAMS` | ثابت |
