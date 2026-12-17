# ============================================
# 第 41 课 课后作业 · 密码哈希与注册登录（Python）
# 姓名：____________    日期：____________
# ============================================

# 场景：接着第 40 课的社团活动报名后端。这次给成员加账号：注册要密码，登录要能验证，
# 而且数据库里不许出现任何明文。
# 在上一课那份七文件工程里继续改，不要新建一套。
# 装依赖：pip install bcrypt
# 想重来就删掉 club.db，再跑一次迁移（或者 create_all）重新建表。

# 题 1：security.py（对应例题 4）
# 业务场景：把「密码怎么变哈希、怎么验」收进一个文件，任何层都能调用它。
# 本题要用到的语法：bcrypt.gensalt、hashpw、checkpw、模块级常量、try except
# 要求：
#   1. 常量 ROUNDS = 12；模块级常量 DUMMY_HASH，用一条假密码算出来（导入时就算好）
#   2. hash_password(raw)：先 encode 成 utf-8 字节；超过 72 字节就抛 ValueError；
#      否则用 gensalt(rounds=ROUNDS) 出哈希，再 decode 成字符串返回
#   3. verify_password(raw, hashed)：hashed 为空或 None 时直接返回 False；
#      用 try 包住 checkpw，遇到 ValueError 也返回 False
#   4. 两个函数都写类型标注，hash_password 的返回值标成 str
# 怎么验收：同一个密码算两次，两个哈希不相等，但都 verify 通过；
#           拿另一个密码去 verify，返回 False；
#           25 个汉字的密码调用 hash_password，抛 ValueError，文案含 72
# ----------------------------------------------------------------
# 你的代码写在下面：


# 题 2：给 members 表加 password_hash（对应例题 3）
# 业务场景：库里已经有阿朱、小南两条没有密码的老数据，直接加非空列会炸。
# 本题要用到的语法：Alembic 的 revision autogenerate、upgrade、down_revision、nullable
# 要求：
#   1. models.py 的 Member 加一列 password_hash，类型 String(100)，可空
#   2. 先用「没有这一列」的 models 生成一条基线迁移并 upgrade，
#      确认 alembic_version 表里有了一条记录
#   3. 再把这一列加进 models，重新 autogenerate，打开生成的脚本确认三件事：
#      down_revision 指向上一条基线、upgrade 里是 add_column、nullable 是 True
#   4. 执行 upgrade，用 sqlite 查 members 的列名和两条老数据
#   5. 用老成员「阿朱」随便输一个密码去调登录（题 5 写完再回来做这一步），
#      确认返回 401 而不是 500
# 怎么验收：members 的列名依次是 id、name、class_name、password_hash；
#           两条老数据的 password_hash 都是 None，其它字段没变；
#           alembic_version 里是最新那一条的 revision
# ----------------------------------------------------------------
# 基线迁移的 revision：


# 加列迁移的 revision 和 down_revision：


# 老数据查询结果：


# 你的迁移脚本关键几行写在下面：


# 题 3：schemas.py 与 repository.py（对应例题 4）
# 业务场景：入口校验和出口白名单，一个在北京一个在广州，两边都要卡住。
# 本题要用到的语法：Field 的 min_length 和 max_length、普通函数
# 要求：
#   1. MemberCreate 加 password：长度 8 到 64，必填
#   2. 新增 LoginIn：username、password 两个字符串
#   3. member_out 只输出 id、name、class_name 三个字段，不许出现 password_hash
#   4. repository 里确认已有 by_name（按名字查一个成员），没有就补上
# 怎么验收：python -c "import schemas; print('ok')" 打印 ok；
#           用 7 个字符的密码构造 MemberCreate，抛校验错误；8 个字符通过
# ----------------------------------------------------------------
# 你的代码写在下面：


# 题 4：注册（对应例题 4）
# 业务场景：注册接口要挡住重名、挡住超长密码，然后把哈希存进去。
# 本题要用到的语法：HTTPException、try except 翻译状态码、构造 ORM 对象
# 要求：
#   1. MemberService.create 里按顺序做四件事：查重名、算哈希、接住 ValueError 转 422、
#      入库
#   2. 重名返回 409，文案自定；密码超长返回 422
#   3. 入库时把 password_hash 传进 Member，不许只传 name 和 class_name
#   4. 注册成功后，用 sqlite 直接查库确认那一列是 $2b$ 开头
# 怎么验收：注册返回 201；同名的第二次返回 409；
#           7 个字符的密码返回 422，文案里有 at least 8 characters；
#           库里那一列是 60 个字符、以 $2b$12$ 开头、同密码两个账号不相等
# ----------------------------------------------------------------
# 库里查到的哈希（前 7 位 + 后 6 位）：


# 你的代码写在下面：


# 题 5：登录（对应例题 4）
# 业务场景：登录接口不能告诉别人「这个账号到底存不存在」。
# 本题要用到的语法：同一个 401 文案、假哈希陪跑、依赖注入
# 要求：
#   1. MemberService.login：按 username 查成员；
#      查不到时先跑一次 verify_password(body.password, DUMMY_HASH)，再抛 401
#   2. 查到了但密码不对，抛同一个 401、同一句文案
#   3. 成功时只返回 id 和 name，不许返回 password_hash，也不许返回哈希的片段
#   4. router 里加 POST /login，接到 MemberService 上
# 怎么验收：正确密码返回 200 和 {'id': 1, 'name': '阿朱'}；
#           密码错的返回体与账号不存在时的返回体逐字相同，都是 {'detail': '成员或密码错误'}；
#           把某人的 password_hash 手动改成 NULL，再用正确密码登录，是 401
# ----------------------------------------------------------------
# 两种失败各自的返回体：


# 你的代码写在下面：


# 题 6：一组请求跑完，再亲手制造两个假成功（对应例题 5）
# 业务场景：验收要跑数据，不是看代码像不像。
# 本题要用到的语法：TestClient、sqlite3 直接查库、故意改坏代码后对比
# 要求：
#   1. 写一个验收脚本，按顺序发这些请求并打印状态码或返回体：
#      建成员 阿朱（动医2401，密码 club12345）、建成员 小南（动医2402，密码 club54321）、
#      再建一次阿朱；用 7 个字符的密码建成员小北；
#      阿朱登录（正确密码）、阿朱登录（错密码）、查无此人登录；
#      最后直接查库打印两行 name 和 password_hash，再打印成员列表
#   2. 记录完整输出，逐行对照验收值
#   3. 实验一：把 hash_password 里的 decode() 去掉，重跑注册，
#      查库打印值的类型，再去登录，把报错原文记下来，然后改回去
#   4. 实验二：把 create 里构造 Member 时的 password_hash 参数删掉，
#      重跑注册和登录，记录「注册返回什么、登录返回什么」，然后改回去
#   5. 写清：这两个实验里，为什么注册接口都没有报错
# 怎么验收：正确版本的输出依次是
#           201、201、409；422 且文案里有 at least 8 characters；
#           登录成功 {'id': 1, 'name': '阿朱'}；
#           密码错 {'detail': '成员或密码错误'}；
#           成员不存在 {'detail': '成员或密码错误'}；
#           库里两行哈希都以 $2b$12$ 开头且互不相同；
#           成员列表两条，class_name 分别是 动医2401、动医2402
#           实验一：库里存的是 bytes 类型，登录报
#           AttributeError: 'bytes' object has no attribute 'encode'
#           实验二：注册照样 201，登录一律 401，库里那一列是 None
# ----------------------------------------------------------------
# 正确版本的输出：


# 实验一的输出与报错原文：


# 实验二的输出：


# 为什么注册接口都没有报错：


# 你的代码写在下面：


# ============================================
# 做完检查
# ============================================
# 1. 全项目搜不到明文的 password 列，只有 password_hash
# 2. 任何一个返回成员的接口，返回体里都没有 hash 字样
# 3. 密码错和账号不存在，返回体逐字相同
# 4. 老数据（password_hash 为 NULL）登录是 401，不是 500
# 5. 能不看讲义说清：为什么盐不用单独存一列、为什么成本档位不能随便调低
# 6. 能说清：为什么 hashpw 之前要先查重名，顺序反了会多花多少时间
