# ============================================
# 第 44 课 课后作业 · 配置与日志（Python）
# 姓名：____________    日期：____________
# ============================================

# 场景：接着第 43 课的社团活动报名后端。功能和统一信封都齐了，
# 但密钥、成本、数据库文件名、端口全部写死在代码里，排查问题也只能靠 print。
# 这一课把写死的值收进配置，再搭一套带 trace_id 的日志。
# 在上一课那份工程里继续改，不新建项目。
# 想重来就删掉 club.db 重跑。

# 题 1：清点写死值，写第一个 Settings 类（对应例题 1、2）
# 业务场景：把散在四个文件里、换环境就会变的值集中到一个配电箱。
# 本题要用到的语法：pydantic-settings 的 BaseSettings、SettingsConfigDict、字段类型注解
# 要求：
#   1. 先在注释里列清单：当前工程里至少找出五个写死的值，分别写在哪个文件
#   2. 新建 config.py，定义 Settings(BaseSettings)，model_config 里设置
#      env_file 为 .env、env_prefix 为 CLUB_、extra 为 ignore
#   3. 字段先写这些：app_name、env、secret_key、access_token_minutes、debug，
#      默认值与旧工程保持一致
# 怎么验收：python -c "from config import Settings; s=Settings(); print(s.app_name, s.env, s.access_token_minutes, s.debug)"
#           输出 社团活动报名后端 dev 30 False
# ----------------------------------------------------------------
# 写死值清单（值 + 所在文件）：


# 你的代码写在下面：


# 题 2：.env 文件与类型转换（对应例题 2）
# 业务场景：同一套配置，本地靠 .env 文件维护，部署时靠系统环境变量覆盖。
# 本题要用到的语法：.env 的键值写法、字段类型自动转换、布尔值解析
# 要求：
#   1. 新建 .env，写四行：CLUB_APP_NAME、CLUB_ACCESS_TOKEN_MINUTES=60、
#      CLUB_DEBUG=true、CLUB_SECRET_KEY（值随便写一个 32 位以上的字符串）
#   2. 重跑题 1 的验收命令，确认 minutes 变成 60、debug 变成 True，
#      且 minutes 的类型是 int、debug 的类型是 bool
#   3. 再用系统环境变量把 CLUB_ACCESS_TOKEN_MINUTES 设成 120，重跑，
#      确认系统环境变量优先于 .env
#   4. 故意把 CLUB_ACCESS_TOKEN_MINUTES 设成中文「半小时」，重跑，
#      把报错类型和报错原文记下来
# 怎么验收：.env 生效时打印 60 和 True；系统环境变量生效时打印 120；
#           写中文时报 ValidationError，type 是 int_parsing
# ----------------------------------------------------------------
# 类型转换失败的报错原文：


# 你的代码写在下面：


# 题 3：多环境门禁与 lru_cache（对应例题 3）
# 业务场景：生产环境必须使用代码里从未出现过的独立密钥，靠校验器强制执行，而不是靠人记。
# 本题要用到的语法：field_validator、info.data、lru_cache
# 要求：
#   1. 把字段补全：algorithm、bcrypt_rounds、database_url、log_level、log_file，
#      默认值与旧工程一致
#   2. 写两个校验器：env 只允许 dev 或 prod；
#      secret_key 在 env 为 prod 且仍以 dev-only 开头时报错，
#      且长度不足 32 时也报错
#   3. 写 get_settings()，外面包 functools.lru_cache
#   4. 把 CLUB_ENV 设成 prod 但不提供新密钥，启动一次，记录完整报错；
#      再用 CLUB_SECRET_KEY 传入一个合法密钥，确认能正常启动
#   5. 写一小段验证 lru_cache：连续两次调用 get_settings，确认是同一个对象；
#      改环境变量后不 cache_clear 时值不变，cache_clear 后才变
# 怎么验收：prod 缺密钥报 ValidationError，消息是
#           生产环境必须用环境变量 CLUB_SECRET_KEY 提供独立密钥；
#           传入合法密钥后正常；两次 get_settings 得到同一个对象
# ----------------------------------------------------------------
# prod 缺密钥的完整报错：


# 你的代码写在下面：


# 题 4：.env.example 与 .gitignore（对应例题 3）
# 业务场景：真实 .env 不能进 Git，但新加入的人需要知道要填哪些字段。
# 本题要用到的语法：.gitignore 规则、占位文件
# 要求：
#   1. 新建 .env.example，把全部配置项列出来，值用不包含真实秘密的占位
#   2. 在 .gitignore 里补上一行 .env（如果还没有）
#   3. 用 git status 确认 .env 不出现在待提交列表里，
#      .env.example 正常出现
#   4. 在注释里写清两个文件各自的分工
# 怎么验收：git check-ignore .env 有输出；.env.example 能被 git 看到；
#           .env.example 里没有任何真实密钥
# ----------------------------------------------------------------
# 两个文件的分工：


# 你的代码写在下面：


# 题 5：日志体系 setup_logging（对应例题 4）
# 业务场景：替代 print，日志要分级、同时输出到屏幕和文件、文件能自动滚动。
# 本题要用到的语法：logging.config.dictConfig、StreamHandler、RotatingFileHandler、
#                  格式化器、过滤器、getLogger
# 要求：
#   1. 新建 logging_setup.py，先定义 trace_id 的 ContextVar 和 TraceFilter
#      （这一题过滤器可以先读默认值，下一题再接通中间件）
#   2. setup_logging(settings) 里用 dictConfig 配两个处理器：
#      屏幕用 StreamHandler，文件用 RotatingFileHandler，
#      单文件 1MB、保留 3 个旧文件、编码 utf-8
#   3. 格式化统一包含时间、级别、trace、logger 名字、消息五段；
#      logger 名字用 club，propagate 设成 False
#   4. 在 main.py 里、创建 app 之前调用 setup_logging，
#      并把原来的 print 换成 logger.info 或 logger.error
#   5. 启动一次，确认屏幕和 club.log 里都有同样格式的日志
# 怎么验收：club.log 存在且每行都含时间和 INFO 字样；
#           同一行在屏幕和文件里各出现一次（没有重复打印）；
#           把 CLUB_LOG_LEVEL 设成 WARNING 后，info 日志不再出现
# ----------------------------------------------------------------
# 一条真实日志的完整样子：


# 你的代码写在下面：


# 题 6：trace_id 中间件与整条链路验收（对应例题 5）
# 业务场景：一次请求经过的所有日志共享同一个 id，用户报故障时能精确捞出他的全部记录。
# 本题要用到的语法：BaseHTTPMiddleware、ContextVar 的 set 与 reset、
#                  uuid、请求头与响应头、time.perf_counter
# 要求：
#   1. 新建 middleware.py，定义 TraceMiddleware：
#      请求头带 X-Trace-Id 就沿用，否则用 uuid 生成 8 位十六进制；
#      开始打一条日志，结束再打一条并带上状态码和耗时（毫秒）
#   2. 响应头里回传同一个 X-Trace-Id
#   3. 注意 reset 的顺序：先打结束日志，最后才在 finally 里 reset；
#      故意先写一版「call_next 一结束就 reset」，观察结束日志的 trace 变成什么，
#      再改回正确顺序
#   4. 写一个并发小实验：用 asyncio.gather 同时跑两个协程，
#      对比普通全局变量和 ContextVar 的结果，确认普通变量会串
#   5. 写整条链路的验收脚本：建成员、登录、建活动、报名各跑一遍，
#      再分别验证自动生成和外部传入的 X-Trace-Id
# 怎么验收：自动生成时响应头有 8 位 id；传入 beef0001 时响应头原样返回，
#           club.log 里这一次请求的开始和结束两行都是 beef0001；
#           并发实验里普通全局变量两个结果相同，ContextVar 两个结果不同
# ----------------------------------------------------------------
# 错误顺序下结束日志的 trace：


# 并发实验的两组结果：


# 你的代码写在下面：


# ============================================
# 做完检查
# ============================================
# 1. 工程里已经没有写死的密钥、成本、数据库地址和端口，全部来自 get_settings
# 2. .env 被 git 忽略，.env.example 可以提交且不含真实秘密
# 3. 配置写错时服务在启动阶段就失败，而不是运行到一半才炸
# 4. 生产环境不使用默认密钥，校验器能拦住
# 5. 日志同时输出到屏幕和滚动文件，级别可以靠配置切换
# 6. 一次请求的所有日志共享同一个 trace_id，响应头能拿到它
# 7. 能说清：为什么 trace_id 必须用 ContextVar，不能用普通全局变量
