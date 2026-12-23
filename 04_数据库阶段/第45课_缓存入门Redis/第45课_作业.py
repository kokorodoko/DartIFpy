# ============================================
# 第 45 课 课后作业 · 缓存入门（Redis）（Python）
# 姓名：____________    日期：____________
# ============================================

# 场景：接着第 44 课的社团活动报名后端。统一信封、配置、日志全齐了，
# 但每次查看某个活动的报名列表都要查库，活动不存在时还会被反复查到。
# 这一课给报名列表加上 Redis 缓存：读的时候先看缓存，写了就删，查不到也记一笔。
# 在上一课那份工程里继续改，不新建项目。
# 想重来就删掉 club.db 重跑；跑之前先让 redis-server 起来。

# 题 1：装 Redis、连上它，把地址收进配置（对应例题 2）
# 业务场景：缓存是独立服务，先得让它在 6379 端口跑起来，Python 才连得上。
# 本题要用到的语法：redis-server 与 redis-cli、redis.Redis、decode_responses、
#                  protocol、pydantic-settings 字段
# 要求：
#   1. 用 Docker、WSL、移植版 zip 任意一种把 Redis 服务跑起来，
#      另开一个终端敲 redis-cli ping，看到 PONG
#   2. pip install redis
#   3. 在 config.py 的 Settings 里加两个字段：
#      redis_url 默认 redis://127.0.0.1:6379/0，cache_ttl_seconds 默认 60
#   4. 写一段小脚本：建一个 decode_responses=True、protocol=2 的连接并 ping；
#      往 demo:club:name 写一个中文名字；再用一个不加 decode_responses 的连接
#      get 同一个键，把 repr 和类型名记下来；最后用解码过的连接再 get 一次
#   5. 把端口临时改成 6399 连一次，把异常类型和报错原文记下来
# 怎么验收：ping 打印 True；不加 decode_responses 时打印 b'...' 和 bytes，
#           加了解码打印的是中文和 str；6399 报 ConnectionError，原文含 10061
# ----------------------------------------------------------------
# 两种连接 get 到的结果与类型：


# 6399 端口的报错原文：


# 你的代码写在下面：


# 题 2：基础命令热身（对应例题 3）
# 业务场景：把这一课要用的 String、过期、INCR、SET NX、Hash 逐个敲一遍。
# 本题要用到的语法：SET EX、GET、TTL、EXPIRE、PERSIST、INCR、SET NX EX、
#                  HSET mapping、HGETALL、HINCRBY
# 要求：
#   1. 连上 0 号库（decode_responses=True、protocol=2），先 flushdb
#   2. 把 club:views 置 0，连续 INCR 三次，记录三次结果
#   3. 对 club:lock 连做两次 SET NX EX 10，记录两次返回值和第一次之后的 TTL
#   4. 给 club:session 设 ex=60 读一次 TTL，再 EXPIRE 成 10 读一次，
#      再 PERSIST 读一次，记录三次 TTL
#   5. HSET club:event:1，mapping 里 title 为 外拍活动、quota 为 2；
#      读 HGETALL 和 HGET quota（注意记下值的类型）；
#      再 HINCRBY quota 减 1，记录返回值
#   6. 对 club:views 做一次 hgetall，把异常类型和报错原文记下来
# 怎么验收：INCR 依次为 1、2、3；SET NX 第一次 True 第二次 None；
#           三次 TTL 依次是 60、10、-1；HINCRBY 返回 1；
#           最后报 ResponseError，原文含 WRONGTYPE
# ----------------------------------------------------------------
# INCR 三次的结果：


# 三次 TTL：


# WRONGTYPE 报错原文：


# 你的代码写在下面：


# 题 3：cache.py 与报名列表的缓存读取（对应例题 4）
# 业务场景：GET /registrations?event_id= 每次都去查库；活动详情变得少、查得频，
# 适合在 service 层前面贴一张便签。
# 本题要用到的语法：模块级单例、json.dumps 与 json.loads、
#                  FastAPI 依赖注入、Cache Aside 读路径
# 要求：
#   1. 新建 cache.py，定义 Cache 类：构造参数 url 和 default_ttl；
#      get_json 取不到返回 None，取到用 json.loads 还原；
#      set_json 用 json.dumps(ensure_ascii=False) 存，ex 用 ttl 或默认 TTL；
#      delete 支持一次删多个 key；文件末尾建模块级单例 cache
#   2. RegistrationService 构造函数加 cache 参数；
#      list_by_event(event_id) 改成先读缓存，key 为 regs:event:{event_id}，
#      命中（注意判断方式）直接返回；没命中就查库，把结果转成字典列表后
#      写进缓存再返回
#   3. router 的 get_reg_service 把 cache 传进去；报名列表接口改成直接返回
#      service 的结果（不用再逐个 registration_out）
#   4. 写验收脚本：建成员、登录、建一个活动（先不报名），
#      用 SQLAlchemy 的 event 计数器数 SQL 条数，连续查两次
#      GET /registrations?event_id=1
# 怎么验收：第一次 2 条 SQL、第二次 0 条；两次返回的 data 都是空列表；
#           Redis 里 regs:event:1 的值是 []，TTL 是 60
# ----------------------------------------------------------------
# 第一次、第二次的 SQL 条数：


# Redis 里 regs:event:1 的值与 TTL：


# 你的代码写在下面：


# 题 4：报名、改备注、取消都要删缓存（对应例题 4）
# 业务场景：写操作不改缓存，下一次读就会拿到旧的报名列表。
# 本题要用到的语法：私有方法封装、写后删缓存
# 要求：
#   1. 在 RegistrationService 里写 _clear_event_cache(event_id)，删掉
#      regs:event:{event_id}
#   2. 在 create（报名成功之后）、update（改完备注保存之后）、
#      delete（删掉记录之后）三个方法的最后各调用一次
#   3. 依次执行：报名活动 1 → 查列表 → 改备注为 带相机 → 查列表 →
#      删掉这条报名 → 查列表；每一步都记录缓存 key 的 exists 和接口返回的 data
# 怎么验收：三次写操作之后 exists 都是 0；报名后列表 1 条，
#           改备注后 note 变成 带相机，删除后列表又变回空列表
# ----------------------------------------------------------------
# 报名后、改备注后、删除后的列表内容：


# 你的代码写在下面：


# 题 5：不存在的活动，缓存空标记防穿透（对应例题 5）
# 业务场景：有人拿不存在的活动 id 反复查报名列表，缓存永远没有它，每次都打库。
# 本题要用到的语法：空结果缓存、标记值、NotFoundError
# 要求：
#   1. list_by_event 里，缓存取出来的是字符串 "missing" 时，
#      直接抛 NotFoundError("活动不存在")，不查库
#   2. 缓存没取到时先查活动是否存在；不存在就把 "missing" 写进缓存
#      （TTL 用 30 或 60 都行），再抛 NotFoundError("活动不存在")
#   3. 连续两次请求 GET /registrations?event_id=999，记录两次的 SQL 条数和返回体
# 怎么验收：两次返回体都是 40401 活动不存在；第一次 SQL 1 条、第二次 0 条；
#           Redis 里 regs:event:999 的值是 "missing"（带引号的 JSON 字符串），TTL 大于 0
# ----------------------------------------------------------------
# 两次的 SQL 条数与返回体：


# Redis 里 regs:event:999 的值与 TTL：


# 你的代码写在下面：


# 题 6：三大坑小实验与整条链路验收（对应例题 5）
# 业务场景：把穿透、击穿、雪崩各验证一次，再把这一课改过的接口从头走一遍。
# 本题要用到的语法：json.loads、bool 真假判断、SET NX EX、random.randint
# 要求：
#   1. 小实验一：往 Redis 存一个值为 "[]" 的 key，读出来 json.loads 后
#      打印它本身、bool() 的结果和 is not None 的结果
#   2. 小实验二：删掉 lock:club，连续两次 SET NX EX 10，记录两次返回值
#   3. 小实验三：基准 TTL 取 60，用 random.randint(0, 30) 算三次抖动后的 TTL，
#      记录三次结果
#   4. 整条链路：建成员阿朱 → 登录 → 建活动外拍活动（名额 2）→
#      查报名列表两次（记录 SQL 条数）→ 报名 → 查列表 → 改备注 → 查列表 →
#      删除报名 → 查列表 → 查一次不存在的活动 999
#   5. 把每一步的返回 code 和 data 摘出来，确认与上面各题一致
# 怎么验收：bool([]) 为 False 且 is not None 为 True；SET NX 第一次 True 第二次 None；
#           三次抖动 TTL 不全相同；链路上前两次查询 SQL 是 2 和 0，
#           报名后列表出现 1 条，改备注后 note 变化，删除后回到空列表，
#           999 返回 40401 活动不存在
# ----------------------------------------------------------------
# 小实验的三个结果：


# 整条链路每步的 code 与 data：


# 你的代码写在下面：


# ============================================
# 做完检查
# ============================================
# 1. redis-server 在 6379 上跑着，ping 返回 PONG；配置里 redis_url 与 cache_ttl_seconds 就位
# 2. cache.py 存在且只做一件事：对象以 JSON 进、JSON 出，带默认 TTL
# 3. 查报名列表第一次 2 条 SQL、第二次 0 条，空列表也能被缓存住
# 4. 报名、改备注、删除之后缓存 key 都被删掉，重查拿到的是最新数据
# 5. 不存在的活动第一次查库、第二次不查库，且两次都返回 40401 活动不存在
# 6. 能说清 if cached 与 if cached is not None 在空列表上的区别
# 7. 能各用一句话说出穿透、击穿、雪崩的场景与解法