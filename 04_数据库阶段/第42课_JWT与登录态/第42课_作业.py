# ============================================
# 第 42 课 课后作业 · JWT 与登录态（Python）
# 姓名：____________    日期：____________
# ============================================

# 场景：接着第 41 课的社团活动报名后端。上一课成员能注册、能登录，但登录完什么也没留下；
# 这一课让登录发一张 token，报名、改备注、退报都凭这张 token 认人。
# 在上一课那份工程里继续改，不新建项目。
# 装依赖：pip install pyjwt
# 想重来就删掉 club.db 重跑。

# 题 1：config.py 与签发校验（对应例题 1、2）
# 业务场景：密钥、算法、有效期集中一处；签发和校验各一个函数，别的地方不许直接调 jwt。
# 本题要用到的语法：os.environ.get、datetime.now(timezone.utc)、timedelta、jwt.encode、jwt.decode
# 要求：
#   1. config.py 三样：SECRET_KEY（先读环境变量 CLUB_SECRET_KEY，读不到用一条开发默认值）、
#      ALGORITHM = "HS256"、ACCESS_TOKEN_MINUTES = 30
#   2. security.py 加 create_access_token(member_id)：payload 只有 sub 和 exp，
#      sub 用 str()，exp 用带时区的当前时间加有效期
#   3. security.py 加 decode_token(token)：algorithms 传列表，不传字符串
#   4. 用 secrets 生成一条 32 字节以上的密钥，写进环境变量后重启进程，确认能正常签发
# 怎么验收：连签两个 token，两段 payload 解出来都有 sub 和 exp；
#           把 exp 换成 datetime.now() 加 30 分钟（不带时区）再签一个，
#           解码后算 exp 减当前时间，结果约 28800 秒以上，而不是 1800 秒
# ----------------------------------------------------------------
# 你的密钥是怎么来的（不要贴出完整密钥）：


# 不带时区时算出的剩余秒数：


# 你的代码写在下面：


# 题 2：登录改表单（对应例题 3）
# 业务场景：OAuth2 的登录入口按规范收表单，不收 JSON。
# 本题要用到的语法：OAuth2PasswordRequestForm、Depends、form.username、form.password
# 要求：
#   1. POST /login 的入参改成 OAuth2PasswordRequestForm = Depends()
#   2. 用 form.username、form.password 组装 LoginIn 传给 service，不要让 service 认识表单
#   3. 校验通过后返回 {"access_token": ..., "token_type": "bearer"}
#   4. oauth2_scheme 的 tokenUrl 写成 /login
# 怎么验收：data= 表单请求返回 200，返回体两个键；
#           同样的账号密码用 json= 请求返回 422，第一条 detail 的 loc 是 ["body","username"]
# ----------------------------------------------------------------
# JSON 请求的完整 422 第一条（原样抄）：


# 你的代码写在下面：


# 题 3：取当前成员（对应例题 3）
# 业务场景：把 token 翻译成一个成员对象，供所有受保护接口复用。
# 本题要用到的语法：OAuth2PasswordBearer、Depends 套 Depends、jwt 的异常类、HTTPException 的 headers
# 要求：
#   1. get_current_member(token=Depends(oauth2_scheme), members=Depends(get_member_repo))
#   2. decode 时分别接住 ExpiredSignatureError 和 InvalidTokenError，
#      前者文案「登录已过期」，后者文案「登录状态无效」
#   3. 所有 401 都要带 headers={"WWW-Authenticate": "Bearer"}
#   4. payload 里没有 sub、或 sub 指向的成员已不存在，都按「登录状态无效」处理
#   5. 加 GET /members/me，返回当前成员
# 怎么验收：不带请求头访问 /members/me 是 401、文案 Not authenticated；
#           自己签一个 exp 已经过去的 token，返回 401、文案 登录已过期；
#           把 token 中间那段改了 sub 再发，返回 401、文案 登录状态无效；
#           伪造一个 sub=99 但签名合法的 token（用同一密钥签），也是 401
# ----------------------------------------------------------------
# 四种失败各自的返回体：


# 你的代码写在下面：


# 题 4：报名接口上锁（对应例题 4）
# 业务场景：报名人只能是自己，请求体里不许再出现 member_id。
# 本题要用到的语法：把 Depends 的返回值当参数用、改 pydantic 模型、改 service 签名
# 要求：
#   1. RegistrationCreate 删掉 member_id 字段，只留 event_id 和 note
#   2. RegistrationService.create(body, member_id)：重复报名、名额已满的判断保持原样，
#      但 member_id 用参数传进来的，不用 body 里的
#   3. POST /registrations 加 member=Depends(get_current_member)，把 member.id 传给 service
#   4. GET /registrations 保持公开（活动名单本来就该公开），但注意它返回的字段里
#      只能有 member_id 和 note，不许带成员的密码哈希
# 怎么验收：不带 token 报名返回 401；带 token 报名 201，返回体里的 member_id 等于自己；
#           小南带 token 报名，返回体 member_id 是 2，不是 1
# ----------------------------------------------------------------
# 不带 token 报名的返回：


# 你的代码写在下面：


# 题 5：只能改自己的（对应例题 4）
# 业务场景：加锁不等于分权，改和删都要判归属，而且失败要用 404 不是 403。
# 本题要用到的语法：service 里的归属判断、404 与 403 的区别
# 要求：
#   1. RegistrationService.get(reg_id, member_id)：记录不存在或 member_id 对不上，都抛 404
#   2. update 和 delete 都走 get，不许各自写一遍判断
#   3. PUT /registrations/{id}、DELETE /registrations/{id} 都加 get_current_member
#   4. 做一次反面实验：临时把 get 里的 member_id 判断删掉，重跑小南改阿朱的记录，
#      记录返回码；然后改回去
# 怎么验收：小南改阿朱的记录返回 404；阿朱改自己的成功；
#           小南删阿朱的返回 404、阿朱的记录仍在；
#           反面实验里同一个请求返回 200，且备注真的被改了
# ----------------------------------------------------------------
# 有归属判断时：      小南改阿朱的记录 ______，小南删阿朱的记录 ______
# 去掉归属判断后：    小南改阿朱的记录 ______，备注变成了 ______


# 你的代码写在下面：


# 题 6：整条链路 + 两个实验（对应例题 5）
# 业务场景：从注册一路跑到越权，把每一步的状态码记下来。
# 本题要用到的语法：TestClient、headers 传 Authorization、base64 解 payload、jwt.encode 造过期 token
# 要求：
#   1. 写一个验收脚本，按顺序执行并打印状态码或返回体：
#      建成员 阿朱（动医2401，密码 club12345）、建成员 小南（动医2402，密码 club54321）；
#      用 JSON 登录一次；用表单登录一次；
#      不带 token 看 /members/me；带 token 再看一次；
#      建活动 外拍活动 quota 2；
#      阿朱报名、阿朱重复报名、小南报名；
#      小南改阿朱的报名、阿朱改自己的备注为「带相机」、小南删阿朱的报名；
#      查报名列表；
#      用一个过期 token 访问 /members/me，打印状态码、返回体和 WWW-Authenticate 头；
#      把阿朱 token 的 payload 解出来，改 sub 为 2 再拼回去，访问 /members/me
#   2. 实验一：签一个 payload 为 {"sub": "1", "password": "club12345"} 的 token，
#      把中间那段 base64 解出来，抄下原文
#   3. 实验二：把 create_access_token 里的 timezone.utc 删掉，签一个 30 分钟的 token，
#      解码后算 exp 减当前时间，记下秒数，然后改回去
# 怎么验收：正确版本的输出依次是
#           201、201；
#           JSON 登录 422；表单登录 200 且 token_type 是 bearer；
#           不带 token 401；带 token 返回 {'id': 1, 'name': '阿朱', 'class_name': '动医2401'}；
#           建活动 201；报名 201、重复报名 409、小南报名 201；
#           小南改 404、阿朱改成功且 note 是 带相机、小南删 404；
#           报名列表两条，note 分别是 带相机 和 None；
#           过期 token 401、{'detail': '登录已过期'}、头是 Bearer；
#           改 sub 的 token 401
#           实验一：抄出来的原文里能看到 club12345
#           实验二：剩余秒数在 28000 以上，不是 1800 左右
# ----------------------------------------------------------------
# 正确版本的输出：


# 实验一抄出的 payload：


# 实验二算出的剩余秒数：


# 你的代码写在下面：


# ============================================
# 做完检查
# ============================================
# 1. 全项目搜 user_id / member_id 的赋值，凡是来自请求体的都删干净了
# 2. 401 一律带 WWW-Authenticate: Bearer
# 3. 越权访问返回 404 而不是 403，返回体里也没有「不是你的」这类字眼
# 4. 密钥不在代码里，也不在 git 里
# 5. 能说清：token 为什么能公开、签名到底保证了什么、exp 少写会怎样
# 6. 能说清：认证和授权的区别，用一句话各举一个本项目的例子
