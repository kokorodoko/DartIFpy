# ============================================
# 第 37 课 课后作业 · N+1 查询与预加载（Python）
# 姓名：____________    日期：____________
# ============================================

from sqlalchemy import create_engine, String, ForeignKey, select, event
from sqlalchemy.orm import (DeclarativeBase, Mapped, mapped_column,
                            relationship, sessionmaker, joinedload, selectinload)

# 本课所有题共用一个 library.db，生成在作业同目录；想清空重来就删掉它。


# 题 1：建模型与种子数据
# 业务场景：系统里有读者、图书、借阅记录三类数据，先把表和初始数据准备好。
# 本题要用到的语法：声明式模型、mapped_column、ForeignKey、relationship、create_all
# 要求：
#   1. readers 表：id 主键，name 字符串非空
#   2. books 表：id 主键，title 字符串非空
#   3. loans 表：id 主键，reader_id 外键指向 readers，book_id 外键指向 books
#   4. 双向 relationship，集合关系带 order_by
#   5. 预置 5 本图书：数据库入门、Dart实战、FastAPI指南、算法图解、网络原理
#      预置 4 位读者和 10 笔借阅：
#      阿朱借 数据库入门、算法图解、网络原理
#      小南借 Dart实战
#      阿和借 FastAPI指南、数据库入门
#      美美借 算法图解、Dart实战、网络原理、FastAPI指南
# 怎么验收：运行后查库，三张表行数分别是 4、5、10
# ----------------------------------------------------------------
# 你的代码写在下面：


# 题 2：懒加载循环，数出 N+1
# 业务场景：馆长要一份每位读者借阅数量的清单，先按最直觉的写法实现。
# 本题要用到的语法：before_cursor_execute 事件钩子、select、循环访问关系
# 要求：
#   1. 注册事件钩子收集全部 SQL
#   2. 查全部读者按 id 升序，循环里打印每位读者的借阅数
#   3. 打印实际执行的 SQL 条数
# 怎么验收：输出顺序为阿朱 3、小南 1、阿和 2、美美 4，SQL 条数是 5
# ----------------------------------------------------------------
# 你的代码写在下面：


# 题 3：用 joinedload 改造
# 业务场景：题 2 的写法在读者过千时会发上千条 SQL，改成一条 JOIN 取齐。
# 本题要用到的语法：joinedload、options、unique
# 要求：
#   1. 同一份清单改用 joinedload 预加载 loans
#   2. 打印 SQL 条数和最终 SQL 原文
# 怎么验收：SQL 条数是 1，原文里出现 LEFT OUTER JOIN，借阅数和题 2 完全一致
# ----------------------------------------------------------------
# 你的代码写在下面：


# 题 4：selectinload 与多对一方向
# 业务场景：对比第二种预加载策略，再处理从借阅记录取书名的反方向场景。
# 本题要用到的语法：selectinload、多对一 joinedload
# 要求：
#   1. 读者清单改用 selectinload，打印 SQL 条数，确认是 2 条
#   2. 查全部借阅记录按 id 升序，循环里访问每笔记录的图书标题
#      先懒加载跑一遍数 SQL，再用 joinedload 跑一遍数 SQL
# 怎么验收：selectinload 是 2 条；多对一懒加载是 6 条，joinedload 后是 1 条
# ----------------------------------------------------------------
# 你的代码写在下面：


# 题 5：脱离会话报错与修复
# 业务场景：有同事写了个函数把读者对象 return 出去，调用方在会话外打印借阅记录。
# 本题要用到的语法：Session 生命周期、DetachedInstanceError、预加载
# 要求：
#   1. 先复现错误：会话内取出阿朱，会话关闭后访问她的 loans，记下报错全名
#   2. 用两种方式修复：
#      A. 会话内把借阅的图书 id 转成普通列表再带出来
#      B. 查询时加 joinedload，再把对象带出会话
# 怎么验收：修复前报错全名是 sqlalchemy.orm.exc.DetachedInstanceError；
#           两种修复后都能在会话外打印，阿朱第一笔借阅的图书 id 是 1，
#           对应书名是 数据库入门
# ----------------------------------------------------------------
# 你的代码写在下面：


# 做完检查（逐条对上才算通过）：
# 1. 三张表行数：readers 4、books 5、loans 10
# 2. 借阅数：阿朱 3、小南 1、阿和 2、美美 4
# 3. 一对多方向：懒加载 5 条 SQL，joinedload 1 条，selectinload 2 条
# 4. 多对一方向：懒加载 6 条 SQL，joinedload 1 条
# 5. DetachedInstanceError 复现成功，两种修复都跑通，
#    会话外第一笔借阅图书 id 为 1，书名为 数据库入门
