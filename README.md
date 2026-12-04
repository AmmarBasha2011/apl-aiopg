# مكتبة aiopg للغة APL

مكتبة aiopg للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `aiopg`.

## التثبيت

```
عمار مكتبة تحميل aiopg
```

أو من داخل مشروعك:

```apl
استورد aiopg
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `aiopg`، فلازم تكون متسطبة:

```
pip install aiopg
```

## الكلمات اللي بتضيفها

**84 عنصراً عربياً** (الدوال: 80، الثوابت: 4).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `يوبج_بول_إنشاء_بول` | `aiopg.pool.create_pool` | دالة |
| `يوبج_بول_بول` | `aiopg.pool.Pool` | دالة |
| `يوبج_بول_بول_أغلق` | `aiopg.pool.Pool.close` | دالة |
| `يوبج_بول_بول_اكوير` | `aiopg.pool.Pool.acquire` | دالة |
| `يوبج_بول_بول_امسح` | `aiopg.pool.Pool.clear` | دالة |
| `يوبج_بول_بول_انتظار_كلوسيد` | `aiopg.pool.Pool.wait_closed` | دالة |
| `يوبج_بول_بول_تيرمينات` | `aiopg.pool.Pool.terminate` | دالة |
| `يوبج_بول_بول_ريليس` | `aiopg.pool.Pool.release` | دالة |
| `يوبج_بول_بول_فروم_بول_فيل` | `aiopg.pool.Pool.from_pool_fill` | دالة |
| `يوبج_بول_بول_كورسور` | `aiopg.pool.Pool.cursor` | دالة |
| `يوبج_فيرسيون_معلومات` | `aiopg.VersionInfo` | دالة |
| `يوبج_كونيكتيون_افتراضي_كومبيلير` | `aiopg.connection.DefaultCompiler` | دالة |
| `يوبج_كونيكتيون_اقرأ_كوميتيد_كومبيلير` | `aiopg.connection.ReadCommittedCompiler` | دالة |
| `يوبج_كونيكتيون_ترانساكتيون` | `aiopg.connection.Transaction` | دالة |
| `يوبج_كونيكتيون_ترانساكتيون_بداية` | `aiopg.connection.Transaction.begin` | دالة |
| `يوبج_كونيكتيون_ترانساكتيون_بوينت` | `aiopg.connection.Transaction.point` | دالة |
| `يوبج_كونيكتيون_ترانساكتيون_رولباك` | `aiopg.connection.Transaction.rollback` | دالة |
| `يوبج_كونيكتيون_ترانساكتيون_رولباك_سافيبوينت` | `aiopg.connection.Transaction.rollback_savepoint` | دالة |
| `يوبج_كونيكتيون_ترانساكتيون_ريليس_سافيبوينت` | `aiopg.connection.Transaction.release_savepoint` | دالة |
| `يوبج_كونيكتيون_ترانساكتيون_سافيبوينت` | `aiopg.connection.Transaction.savepoint` | دالة |
| `يوبج_كونيكتيون_ترانساكتيون_كوميت` | `aiopg.connection.Transaction.commit` | دالة |
| `يوبج_كونيكتيون_ديسكونيكت` | `aiopg.connection.disconnect` | دالة |
| `يوبج_كونيكتيون_ريبيتابل_اقرأ_كومبيلير` | `aiopg.connection.RepeatableReadCompiler` | دالة |
| `يوبج_كونيكتيون_سيرياليزابل_كومبيلير` | `aiopg.connection.SerializableCompiler` | دالة |
| `يوبج_كونيكتيون_كورسور` | `aiopg.connection.Cursor` | دالة |
| `يوبج_كونيكتيون_كورسور_أغلق` | `aiopg.connection.Cursor.close` | دالة |
| `يوبج_كونيكتيون_كورسور_انسخ_إلى` | `aiopg.connection.Cursor.copy_to` | دالة |
| `يوبج_كونيكتيون_كورسور_انسخ_فروم` | `aiopg.connection.Cursor.copy_from` | دالة |
| `يوبج_كونيكتيون_كورسور_انسخ_يكسبيرت` | `aiopg.connection.Cursor.copy_expert` | دالة |
| `يوبج_كونيكتيون_كورسور_بداية` | `aiopg.connection.Cursor.begin` | دالة |
| `يوبج_كونيكتيون_كورسور_بداية_نيستيد` | `aiopg.connection.Cursor.begin_nested` | دالة |
| `يوبج_كونيكتيون_كورسور_سكرول` | `aiopg.connection.Cursor.scroll` | دالة |
| `يوبج_كونيكتيون_كورسور_سيتاوتبوتسيز` | `aiopg.connection.Cursor.setoutputsize` | دالة |
| `يوبج_كونيكتيون_كورسور_سيتينبوتسيزيس` | `aiopg.connection.Cursor.setinputsizes` | دالة |
| `يوبج_كونيكتيون_كورسور_فيتشال` | `aiopg.connection.Cursor.fetchall` | دالة |
| `يوبج_كونيكتيون_كورسور_فيتشماني` | `aiopg.connection.Cursor.fetchmany` | دالة |
| `يوبج_كونيكتيون_كورسور_فيتشون` | `aiopg.connection.Cursor.fetchone` | دالة |
| `يوبج_كونيكتيون_كورسور_كالبروك` | `aiopg.connection.Cursor.callproc` | دالة |
| `يوبج_كونيكتيون_كورسور_موجريفي` | `aiopg.connection.Cursor.mogrify` | دالة |
| `يوبج_كونيكتيون_كورسور_نيكستسيت` | `aiopg.connection.Cursor.nextset` | دالة |
| `يوبج_كونيكتيون_كورسور_يكسيكوت` | `aiopg.connection.Cursor.execute` | دالة |
| `يوبج_كونيكتيون_كورسور_يكسيكوتيماني` | `aiopg.connection.Cursor.executemany` | دالة |
| `يوبج_كونيكتيون_كونيكت` | `aiopg.connection.connect` | دالة |
| `يوبج_كونيكتيون_كونيكتيون` | `aiopg.connection.Connection` | دالة |
| `يوبج_كونيكتيون_كونيكتيون_أغلق` | `aiopg.connection.Connection.close` | دالة |
| `يوبج_كونيكتيون_كونيكتيون_تبك_بداية` | `aiopg.connection.Connection.tpc_begin` | دالة |
| `يوبج_كونيكتيون_كونيكتيون_تبك_بريبار` | `aiopg.connection.Connection.tpc_prepare` | دالة |
| `يوبج_كونيكتيون_كونيكتيون_تبك_رولباك` | `aiopg.connection.Connection.tpc_rollback` | دالة |
| `يوبج_كونيكتيون_كونيكتيون_تبك_ريكوفير` | `aiopg.connection.Connection.tpc_recover` | دالة |
| `يوبج_كونيكتيون_كونيكتيون_تبك_كوميت` | `aiopg.connection.Connection.tpc_commit` | دالة |
| `يوبج_كونيكتيون_كونيكتيون_جلب_باراميتير_ستاتوس` | `aiopg.connection.Connection.get_parameter_status` | دالة |
| `يوبج_كونيكتيون_كونيكتيون_جلب_باكيند_بيد` | `aiopg.connection.Connection.get_backend_pid` | دالة |
| `يوبج_كونيكتيون_كونيكتيون_جلب_ترانساكتيون_ستاتوس` | `aiopg.connection.Connection.get_transaction_status` | دالة |
| `يوبج_كونيكتيون_كونيكتيون_رولباك` | `aiopg.connection.Connection.rollback` | دالة |
| `يوبج_كونيكتيون_كونيكتيون_ريسيت` | `aiopg.connection.Connection.reset` | دالة |
| `يوبج_كونيكتيون_كونيكتيون_ضبط_سيسيون` | `aiopg.connection.Connection.set_session` | دالة |
| `يوبج_كونيكتيون_كونيكتيون_ضبط_كلينت_ينكودينج` | `aiopg.connection.Connection.set_client_encoding` | دالة |
| `يوبج_كونيكتيون_كونيكتيون_ضبط_يسولاتيون_ليفيل` | `aiopg.connection.Connection.set_isolation_level` | دالة |
| `يوبج_كونيكتيون_كونيكتيون_كانسيل` | `aiopg.connection.Connection.cancel` | دالة |
| `يوبج_كونيكتيون_كونيكتيون_كسيد` | `aiopg.connection.Connection.xid` | دالة |
| `يوبج_كونيكتيون_كونيكتيون_كورسور` | `aiopg.connection.Connection.cursor` | دالة |
| `يوبج_كونيكتيون_كونيكتيون_كوميت` | `aiopg.connection.Connection.commit` | دالة |
| `يوبج_كونيكتيون_كونيكتيون_لوبجيكت` | `aiopg.connection.Connection.lobject` | دالة |
| `يوبج_كونيكتيون_كونيكتيون_يسيكسيكوتينج` | `aiopg.connection.Connection.isexecuting` | دالة |
| `يوبج_كونيكتيون_يسولاتيون_كومبيلير` | `aiopg.connection.IsolationCompiler` | دالة |
| `يوبج_كونيكتيون_يسولاتيون_كومبيلير_بداية` | `aiopg.connection.IsolationCompiler.begin` | دالة |
| `يوبج_كونيكتيون_يسولاتيون_كومبيلير_رولباك` | `aiopg.connection.IsolationCompiler.rollback` | دالة |
| `يوبج_كونيكتيون_يسولاتيون_كومبيلير_رولباك_سافيبوينت` | `aiopg.connection.IsolationCompiler.rollback_savepoint` | دالة |
| `يوبج_كونيكتيون_يسولاتيون_كومبيلير_ريليس_سافيبوينت` | `aiopg.connection.IsolationCompiler.release_savepoint` | دالة |
| `يوبج_كونيكتيون_يسولاتيون_كومبيلير_سافيبوينت` | `aiopg.connection.IsolationCompiler.savepoint` | دالة |
| `يوبج_كونيكتيون_يسولاتيون_كومبيلير_كوميت` | `aiopg.connection.IsolationCompiler.commit` | دالة |
| `يوبج_كونيكتيون_يسولاتيون_ليفيل` | `aiopg.connection.IsolationLevel` | دالة |
| `يوبج_وتيلس_إنشاء_كومبليتيد_فوتور` | `aiopg.utils.create_completed_future` | دالة |
| `يوبج_وتيلس_جلب_رونينج_لوب` | `aiopg.utils.get_running_loop` | دالة |
| `يوبج_وتيلس_كلوسابل_كويوي` | `aiopg.utils.ClosableQueue` | دالة |
| `يوبج_وتيلس_كلوسابل_كويوي_أغلق` | `aiopg.utils.ClosableQueue.close` | دالة |
| `يوبج_وتيلس_كلوسابل_كويوي_جلب` | `aiopg.utils.ClosableQueue.get` | دالة |
| `يوبج_وتيلس_كلوسابل_كويوي_جلب_نويت` | `aiopg.utils.ClosableQueue.get_nowait` | دالة |
| `يوبج_وتيلس_كلوسابل_كويوي_قسيز` | `aiopg.utils.ClosableQueue.qsize` | دالة |
| `يوبج_وتيلس_كلوسابل_كويوي_يمبتي` | `aiopg.utils.ClosableQueue.empty` | دالة |
| `يوبج_افتراضي_مهلة` | `aiopg.DEFAULT_TIMEOUT` | ثابت |
| `يوبج_بول_مهلة` | `aiopg.pool.TIMEOUT` | ثابت |
| `يوبج_كونيكتيون_مهلة` | `aiopg.connection.TIMEOUT` | ثابت |
| `يوبج_كونيكتيون_وساينوتسوك` | `aiopg.connection.WSAENOTSOCK` | ثابت |
