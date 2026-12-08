# ============================================
# 第 32 课 课后作业 · SQLAlchemy 模型与 Session（Python）
# 姓名：____________    日期：____________
# ============================================

from sqlalchemy import create_engine, String, Integer, ForeignKey, select, func
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column, relationship, sessionmaker

# 你写的所有代码（模型、建库、Session、查询）都写在下面。


# ---------- 题1：建三个模型、建库、插数据（对应例题1） ----------
# 业务场景：
#   社团活动报名系统，三张表：
#     members   会员表（id 自增主键、name 文字不许空、phone 文字不许空且唯一）
#     events    活动表（id 自增主键、title 文字不许空、quota 整数默认 0）
#     signups   报名表（member_id、event_id 联合主键，各是外键；
#               不许再加自增 id）
#   关系：Member.signups 与 Event.signups 双向，Signup.member / Signup.event 双向，
#        两边都要写 back_populates。
#   数据如下：
#     会员：阿朱 13800000001、小满 13800000002、老张 13800000003
#     活动：迎新晚会 名额50、编程分享会 名额30
#     报名：阿朱-迎新、小满-迎新、阿朱-编程、老张-编程
#         （用 Signup(member=a, event=e1) 这种对象赋值，不要手填 id）
# 本题要用到的语法：
#   DeclarativeBase、__tablename__、Mapped/mapped_column、ForeignKey、
#   relationship(back_populates=...)、create_engine、create_all、sessionmaker、
#   add_all、flush、commit
# 怎么验收（把结果填在横线上）：
#   三张表是否都建成？______（打印表名核对）
#   会员 ______ 人，活动 ______ 个，报名 ______ 条
# 你的代码写在下面：




# ---------- 题2：查询与统计（对应例题2） ----------
# 业务场景：
#   社长要看每个活动报了多少人：活动名、人数，按活动 id 从小到大；
#   再单独打印"迎新晚会"的报名名单（按报名顺序）。
# 本题要用到的语法：
#   select、func.count、outerjoin、group_by、order_by、
#   session.execute(...).all()、event.signups + 属性链
# 怎么验收（把结果填在横线上）：
#   迎新晚会：______ 人；编程分享会：______ 人
#   迎新名单：____________
# 你的代码写在下面：




# ---------- 题3：relationship 取关联（对应例题3） ----------
# 业务场景：
#   不写 JOIN，顺着对象取数据：
#     ① 阿朱报了哪些活动（打印活动名）；
#     ② 编程分享会都有谁（打印姓名）。
# 本题要用到的语法：
#   session.get(模型, 主键)、member.signups、signup.event.title、event.signups、signup.member.name
# 怎么验收（把结果填在横线上）：
#   阿朱报名活动：____________
#   编程分享会名单：____________
# 你的代码写在下面：




# ---------- 题4：改名额与取消报名（对应例题4） ----------
# 业务场景：
#   ① 迎新晚会名额从 50 改成 60，提交后重新查一遍确认；
#   ② 老张临时退出编程分享会：按联合主键取出那条 Signup 并删除；
#   ③ 统计删除后总报名条数、编程分享会人数。
# 本题要用到的语法：
#   session.get(模型, 主键)、改属性 + commit、session.delete(对象)、
#   select(func.count()).select_from(模型)、where
# 怎么验收（把结果填在横线上）：
#   改后名额：______
#   删后总报名：______ 条；编程分享会：______ 人
# 你的代码写在下面：




# ---------- 题5：迁移演练（对应例题5） ----------
# 业务场景：
#   活动要加"地点"字段。请分两次运行：
#     第一次：用题1的模型建库、插好数据（已经做过就跳过）；
#     第二次：给 Event 模型加一行 place: Mapped[str | None]，
#             原样再运行一次，观察 create_all 和查询分别发生了什么。
#   然后在注释里回答两个问题：
#     ① 报错的完整原文是什么？（抄终端里的最后三行）
#     ② 线上数据不能删，应该用什么工具、按哪三步改表？（写出三条命令）
#   最后做修复：开发期删掉 club_orm.db 重建，插入一个带地点的活动，
#   确认 place 能正常读写。
# 本题要用到的语法：
#   mapped_column(String(50))、Mapped[str | None]、create_all、
#   删除 .db 后重建、插入与查询
# 怎么验收（把结果填在横线上）：
#   第二次运行 create_all 是否报错？______（报错的是查询还是建表？）
#   报错关键字：no such column: ______
#   删库重建后，带地点的活动能否查到 place？______
# 你的代码写在下面：




# ============================================
# 做完检查：
#   5 道题全部运行、在终端真正看到结果；
#   题1 三张表 members / events / signups 建全，会员 3、活动 2、报名 4；
#   题2 迎新晚会 2 人、编程分享会 2 人；迎新名单 阿朱、小满；
#   题3 阿朱报名 迎新晚会、编程分享会；编程名单 阿朱、老张；
#   题4 名额 60；删后总报名 3 条、编程分享会 1 人；
#   题5 第二次 create_all 不报错、查询报 no such column: events.place；
#       Alembic 三条命令顺序正确；删库重建后 place 读写正常（旧数据清空）；
#   所有模型都写了 __tablename__，关系两边都写了 back_populates，
#   查询全部用 select 表达式，没有手拼 SQL 字符串。
# ============================================
