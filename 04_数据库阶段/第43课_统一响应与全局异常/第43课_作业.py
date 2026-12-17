# ============================================
# 第 43 课 课后作业 · 统一响应体与全局异常（Python）
# 姓名：____________    日期：____________
# ============================================

# 场景：接着第 42 课的社团活动报名后端。功能已经齐了，但返回体四种长相：
# 成功是裸对象、业务错误是 detail 字符串、参数错误是 detail 数组、500 是纯文本。
# 这一课把它们收成一种，并让 service 彻底不 import fastapi。
# 在上一课那份工程里继续改，不新建项目。
# 想重来就删掉 club.db 重跑。

# 题 1：errors.py（对应例题 2）
# 业务场景：业务层只抛「业务错误」，不关心 HTTP 状态码写在哪。
# 本题要用到的语法：自定义异常、类属性、Exception 的 __init__ 与 super
# 要求：
#   1. 基类 AppError(Exception)，三个类属性：status_code = 400、code = 40000、
#      message = "请求有误"；__init__(message=None) 里只有传了值才覆盖 message，
#      然后 super().__init__(self.message)
#   2. 四个子类，状态码与业务码分别是：
#      AuthError 401 / 40101、NotFoundError 404 / 40401、
#      ConflictError 409 / 40901、BusinessError 400 / 40001
#   3. 业务码规则写进注释：状态码乘 100 再加两位序号
# 怎么验收：python -c "from errors import ConflictError; e=ConflictError('重名'); print(e.status_code, e.code, e.message)"
#           输出 409 40901 重名；不传参数时 message 是「资源冲突」
# ----------------------------------------------------------------
# 你的业务码表：


# 你的代码写在下面：


# 题 2：handlers.py 与注册（对应例题 3）
# 业务场景：把 AppError 接住，变成统一信封，而不是 500。
# 本题要用到的语法：app.exception_handler 装饰器、JSONResponse、Request
# 要求：
#   1. handlers.py 里两个小函数：ok(data=None) 返回 code 0 / message ok / data；
#      body(code, message, data=None) 返回三键字典
#   2. register_handlers(app) 里注册 AppError 的处理器：
#      status_code 用 exc.status_code，body 用 exc.code 和 exc.message
#   3. main.py 里在 include_router 之前调用 register_handlers(app)
# 怎么验收：注册一个重名成员，返回 {"code": 40901, "message": "成员已存在", "data": null}，
#           HTTP 状态码仍是 409；不再出现 {"detail": ...}
# ----------------------------------------------------------------
# 重名时的完整返回体：


# 你的代码写在下面：


# 题 3：422 处理器（对应例题 3）
# 业务场景：把 pydantic 的英文报错变成前端能直接展示的字段级文案。
# 本题要用到的语法：RequestValidationError、exc.errors()、loc 切片、f-string
# 要求：
#   1. 注册 RequestValidationError 的处理器，状态码 422、业务码 42201
#   2. data 是一个字符串列表，每条形如「字段名: 原因」，
#      字段名从 loc 的第二项开始拼（用点连接），不要带 body 这个前缀
#   3. 先按最直觉的写法试一次：content={"detail": exc.errors()}，
#      用一个自定义校验器抛 ValueError 的字段触发，把报错原文记下来
#   4. 再改成字符串拼接，确认同样的请求能正常返回
# 怎么验收：密码 7 位时 data 是 ["password: String should have at least 8 characters"]；
#           触发自定义校验器时，data 里能看到「Value error, ...」而不是 500；
#           直接塞 errors() 的那一版，报错是 Object of type ValueError is not JSON serializable
# ----------------------------------------------------------------
# 直接塞 errors() 的报错原文：


# 改成字符串后，自定义校验器触发的返回体：


# 你的代码写在下面：


# 题 4：兜底与框架错误（对应例题 3）
# 业务场景：路径写错、没带 token、代码写崩，这三种都不该漏出默认长相。
# 本题要用到的语法：StarletteHTTPException、Exception 处理器、logging.getLogger、logger.exception
# 要求：
#   1. 注册 StarletteHTTPException 的处理器：状态码沿用，业务码用状态码乘 100，
#      message 用 str(exc.detail)
#   2. 注册 Exception 的处理器：先 logger.exception 记一条（带请求方法和路径），
#      再返回 500 和业务码 50000、message「服务器内部错误」
#   3. 临时加一个 GET /boom 路由，里面写 return 1 / 0
#   4. 用 TestClient 的默认参数请求 /boom，记录它抛了什么；
#      再用 raise_server_exceptions=False 请求一次，记录状态码和响应体
#   5. 删掉 /boom
# 怎么验收：GET /nope 返回 {"code": 40400, "message": "Not Found", "data": null}；
#           不带 token 访问 /members/me 返回 {"code": 40100, ...}；
#           默认 TestClient 请求 /boom 抛 ZeroDivisionError；
#           关掉开关后拿到 500 和 {"code": 50000, "message": "服务器内部错误", "data": null}，
#           并且控制台能看到 traceback
# ----------------------------------------------------------------
# 默认 TestClient 抛的异常：


# 关掉开关后的状态码与响应体：


# 你的代码写在下面：


# 题 5：全项目换血（对应例题 2、4）
# 业务场景：把 HTTPException 从业务层连根拔掉，并给每个成功返回套上信封。
# 本题要用到的语法：批量替换、ok()、response_model 的冲突
# 要求：
#   1. service.py 里的每个 raise HTTPException 换成对应的 AppError 子类，
#      换完删掉 from fastapi import HTTPException
#   2. router.py 里 get_current_member 的三个 401 也换掉，删掉 HTTPException 的 import
#   3. 所有成功返回都用 ok(...) 包起来，包括登录和删除
#   4. 做一次冲突实验：随便挑一个接口加上 response_model=（先用一个只含 id 和 name 的模型），
#      再请求它，记录报错类型和第一条 detail 的 loc
#   5. 把 response_model 删掉
# 怎么验收：service.py 与 router.py 里搜 HTTPException 都是 0 结果；
#           每个接口的返回体都有 code、message、data 三个键；
#           冲突实验报 ResponseValidationError，loc 里第一项是 response
# ----------------------------------------------------------------
# 冲突实验的报错类型与第一条 loc：


# 你的代码写在下面：


# 题 6：整条链路验收（对应例题 5）
# 业务场景：同一组请求，跑出统一的十行输出。
# 本题要用到的语法：TestClient、取 data 里的 access_token、对比改造前后
# 要求：
#   1. 写验收脚本，按顺序发这些请求并打印完整返回体：
#      建成员阿朱（动医2401，club12345）、重名、密码 7 位；
#      表单登录（打印 token_type）、密码错；
#      不带 token 看 /members/me、带 token 再看一次；
#      建活动外拍 quota 2、报名、重复报名、查报名列表；
#      请求一个不存在的路径
#   2. 记录完整输出，逐行对照验收值
#   3. 再写三行对比：改造前重名返回什么、改造后返回什么、前端需要改什么
# 怎么验收：输出依次是
#           {'code': 0, 'message': 'ok', 'data': {'id': 1, 'name': '阿朱', 'class_name': '动医2401'}}
#           {'code': 40901, 'message': '成员已存在', 'data': None}
#           {'code': 42201, 'message': '参数校验失败', 'data': ['password: String should have at least 8 characters']}
#           bearer
#           {'code': 40101, 'message': '成员或密码错误', 'data': None}
#           {'code': 40100, 'message': 'Not authenticated', 'data': None}
#           {'code': 0, 'message': 'ok', 'data': {'id': 1, 'name': '阿朱', 'class_name': '动医2401'}}
#           {'code': 0, 'message': 'ok', 'data': {'id': 1, 'title': '外拍活动', 'quota': 2}}
#           {'code': 0, 'message': 'ok', 'data': {'id': 1, 'member_id': 1, 'event_id': 1, 'note': None}}
#           {'code': 40901, 'message': '已经报过这个活动', 'data': None}
#           {'code': 0, 'message': 'ok', 'data': [{'id': 1, 'member_id': 1, 'event_id': 1, 'note': None}]}
#           {'code': 40400, 'message': 'Not Found', 'data': None}
# ----------------------------------------------------------------
# 完整输出：


# 改造前 / 改造后 / 前端要改什么：


# 你的代码写在下面：


# ============================================
# 做完检查
# ============================================
# 1. service.py 与 router.py 里都没有 HTTPException
# 2. 404 能区分「路径不存在」（40400）和「资源不存在」（40401）
# 3. 500 也走统一信封，且日志里有完整 traceback
# 4. 没有任何接口同时使用 response_model 和 ok()
# 5. 能说清：为什么不把成功响应也统一成 HTTP 200
# 6. 能说清：错误处理器自己抛异常会发生什么，怎么避免
