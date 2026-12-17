# ============================================
# 第 40 课 课后作业 · 四层架构（Python）
# 姓名：____________    日期：____________
# ============================================

# 场景：社团活动报名后端。成员报名活动，活动有人数上限，同一人不能重复报同一个活动。
# 整份作业在一个新目录里做，最后目录里是七个文件：
#   database.py  models.py  schemas.py  repository.py  service.py  router.py  main.py
# 每写完一层就单独导入一次，确认这一层不依赖上面还没写的层。
# 想重来就删掉 club.db 再运行。

# 题 1：database.py 和 models.py（对应例题 1）
# 业务场景：先把连接和三张表定死，后面所有层都建立在这上面。
# 本题要用到的语法：create_engine、sessionmaker、DeclarativeBase、mapped_column、relationship
# 要求：
#   1. database.py 只放四样东西：DB 文件名 club.db、engine、SessionLocal、Base，
#      外加一个 get_session 依赖（用 with 包住 session，yield 出去）
#   2. models.py 从 database 导入 Base，定义三张表：
#      members：id 主键、name 字符串 20 且唯一、class_name 字符串 20
#      events：id 主键、title 字符串 40、quota 整数
#      registrations：id 主键、member_id 外键指 members.id、event_id 外键指 events.id、
#      note 字符串 50 且可空；再给 member 和 event 各一条 relationship
#   3. 跑一次导入检查，确认这两个文件没有问题
# 怎么验收：python -c "import models; print('ok')" 打印 ok；
#           在同目录重复运行不会报「表已存在」之类的错（因为这里还没建表，只定义）
# ----------------------------------------------------------------
# 你的代码写在下面：


# 题 2：schemas.py（对应例题 1）
# 业务场景：请求体的校验规则，以及把对象转成字典的三个函数，集中放一处。
# 本题要用到的语法：BaseModel、Field 的长度与大小限制、普通函数
# 要求：
#   1. MemberCreate：name 长度 1 到 20，class_name 长度 1 到 20
#   2. EventCreate：title 长度 1 到 40，quota 必须大于 0
#   3. RegistrationCreate：member_id、event_id 两个整数，note 可空
#   4. RegistrationUpdate：只有 note，可空
#   5. 三个转换函数 member_out、event_out、registration_out，
#      分别输出 id/name/class_name、id/title/quota、id/member_id/event_id/note
# 怎么验收：python -c "import schemas; print('ok')" 打印 ok；
#           MemberCreate(name='', class_name='动医2401') 会抛校验错误
# ----------------------------------------------------------------
# 你的代码写在下面：


# 题 3：repository.py（对应例题 2）
# 业务场景：所有 SQL 关进这一层，上面两层谁也不许写 select。
# 本题要用到的语法：session.get、select、func.count、commit、refresh
# 要求：
#   1. MemberRepository：get、by_name、list_all、add
#   2. EventRepository：get、list_all、add
#   3. RegistrationRepository：get、count_for_event（数某活动已报几人）、
#      by_member_and_event（查某人是否已报某活动）、list_by_event、add、save、remove
#   4. add、save、remove 里负责 commit；add 之后要 refresh 拿到自增 id
#   5. 方法名按业务动作起名，不要出现 select_one、query 这类名字
# 怎么验收：python -c "from repository import RegistrationRepository; print('ok')" 打印 ok；
#           三个仓库里没有任何 if 判断业务资格（不出现「名额」「重复」这类词）
# ----------------------------------------------------------------
# 你的代码写在下面：


# 题 4：service.py（对应例题 3）
# 业务场景：报名的四条规矩都在这一层，错一次就报一次对应的错。
# 本题要用到的语法：类组合、HTTPException
# 要求：
#   1. MemberService：重名报 409「成员已存在」，否则建成员
#   2. EventService：建活动、列活动
#   3. RegistrationService 的 create 按这个顺序判断：
#      成员不存在报 404「成员不存在」；
#      活动不存在报 404「活动不存在」；
#      同一人已报同一活动报 409「已经报过这个活动」；
#      已报人数达到 quota 报 409「名额已满」；
#      四条都过才写库
#   4. list_by_event：活动不存在报 404，否则返回该活动的报名列表
#   5. update 只改 note，记录不存在报 404；delete 同理，返回被删的 id
# 怎么验收：python -c "import service; print('ok')" 打印 ok；
#           service.py 里一处 select( 都没有，SQL 全在仓库层
# ----------------------------------------------------------------
# 你的代码写在下面：


# 题 5：router.py 和 main.py（对应例题 4）
# 业务场景：路由只接单不干活，依赖从 session 一路装配到 service。
# 本题要用到的语法：APIRouter、Depends 套 Depends、include_router
# 要求：
#   1. 三个 router：members、events、registrations，各自带 prefix 和 tags
#   2. 依赖按这个链条写：get_session 发给三个仓库，仓库再发给三个 service
#   3. 接口清单（路径前缀按上面的 prefix 拼）：
#      POST 空路径 建成员 201、GET 空路径 成员列表
#      POST 空路径 建活动 201、GET 空路径 活动列表
#      POST 空路径 报名 201、GET 空路径 按 event_id 查报名列表
#      PUT /{reg_id} 改备注、DELETE /{reg_id} 取消报名
#   4. main.py：建表、建 app、include 三个 router，文件末尾保留
#      if __name__ == "__main__": 里 uvicorn.run(app, host="127.0.0.1", port=8000)
#   5. 建表那几行允许在 main 顶部，但删库只是练习用，别出现在真实项目里
# 怎么验收：python router.py 不报错（导入即通过）；
#           router.py 里 select( 出现 0 次、HTTPException 出现 0 次
# ----------------------------------------------------------------
# 你的代码写在下面：


# 题 6：同一组请求逐行对数值（对应例题 5）
# 业务场景：重构完必须证明行为没变，顺便亲手制造一次「假成功」。
# 本题要用到的语法：TestClient、故意改动后对比输出
# 要求：
#   1. 写一个验收脚本，按顺序发这些请求并打印状态码或返回体：
#      建成员 阿朱（动医2401）、建成员 小南（动医2402）、再建一次阿朱；
#      建活动 外拍活动 quota 2、建活动 作品点评 quota 1；
#      阿朱报外拍、小南报外拍、阿朱再报外拍；
#      小南报点评、阿朱报点评（打印状态码和返回体）；
#      用不存在的成员报名、用不存在的活动报名；
#      查外拍报名列表、把第一条备注改成「带相机」、删掉第二条、再查外拍列表、
#      最后打印成员列表
#   2. 记录完整输出，逐行对照下面的验收值
#   3. 把 MemberRepository.add 和 RegistrationRepository.add 里的 commit 和 refresh
#      换成一句 flush，其余不动，重跑同一个脚本，把输出也记下来
#   4. 恢复 commit，再跑一次确认回到正确值，并写清「为什么状态码还是 201」
# 怎么验收：正确版本的输出依次是
#           201、201、409；201、201；
#           201、201、409；201、409 且返回体是 {'detail': '名额已满'}；
#           404、404；
#           外拍列表两条，id 为 1 和 2，note 都是 None；
#           改备注后 note 是 带相机；删第二条返回 {'deleted_id': 2}；外拍只剩 1 条；
#           成员列表两人，班级分别是 动医2401、动医2402
#           漏 commit 的版本：建成员 201、重复建 201、报名全 404、列表全空
# ----------------------------------------------------------------
# 正确版本的输出：


# 漏 commit 版本的输出：


# 为什么状态码还是 201：


# 你的代码写在下面：


# ============================================
# 做完检查
# ============================================
# 1. 七个文件都在，每层只 import 它下面那层，没有反向 import
# 2. router.py 里搜不到 select( 和 HTTPException，service.py 里搜不到 select(
# 3. 正确版本的输出和验收值逐行一致，不是「差不多」
# 4. 能不看讲义说清：漏 commit 时数据去哪了、为什么 201 会骗人
# 5. 能说清四条报名规则为什么是这个判断顺序（先查重还是先查满，会改变哪条报错）
