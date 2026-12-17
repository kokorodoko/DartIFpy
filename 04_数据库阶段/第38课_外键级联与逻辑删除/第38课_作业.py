# ============================================
# 第 38 课 课后作业 · 外键级联与逻辑删除（Python）
# 姓名：____________    日期：____________
# ============================================

import os
import sqlite3

from sqlalchemy import (create_engine, String, ForeignKey, select, event,
                        Index, text, func)
from sqlalchemy.orm import (DeclarativeBase, Mapped, mapped_column,
                            relationship, sessionmaker)

# 场景：校园社团活动管理，社团发布活动，活动必须挂在真实社团下。
# 第 1 到 4 题各自建独立的小库，第 5、6 题共用 club_delete.db。
# 想清空重来，把生成的 .db 文件删掉再运行。

# 题 1：三种 ON DELETE 各建一个库，亲眼看结果
# 业务场景：社团注销后，它名下的活动怎么办？三种约定各试一遍。
# 本题要用到的语法：PRAGMA foreign_keys、REFERENCES ... ON DELETE、sqlite3.IntegrityError
# 要求：
#   1. 建三个独立的库，表结构都是 clubs 和 events：
#      events.club_id 外键指向 clubs.id，三个库分别不写 ON DELETE、ON DELETE CASCADE、
#      ON DELETE SET NULL
#   2. 每个库预置一个社团「摄影社」，三个活动：外拍活动、作品点评、器材借用
#   3. 每个库都尝试删除这个社团（SET NULL 那个库的 club_id 必须允许为空）
#   4. 打印三个库删除后的父行数、子行数，SET NULL 那个库打印子行的 id、title、club_id
# 怎么验收：不写 ON DELETE 的库报 IntegrityError | FOREIGN KEY constraint failed，
#           父行 1、子行 3；CASCADE 库父行 0、子行 0；
#           SET NULL 库子行是 (1, 外拍活动, None)、(2, 作品点评, None)、(3, 器材借用, None)
# ----------------------------------------------------------------
# 你的代码写在下面：


# 题 2：外键没开，CASCADE 白写
# 业务场景：建表语句写了 ON DELETE CASCADE，但连接忘了开外键检查。
# 本题要用到的语法：PRAGMA foreign_keys 的默认值、孤儿数据
# 要求：
#   1. 新建一个库，建 clubs 和 events 两表，events.club_id 写 ON DELETE CASCADE
#   2. 这个连接全程不要执行 PRAGMA foreign_keys = ON
#   3. 预置一个社团和三个活动，然后删掉社团
#   4. 打印 PRAGMA foreign_keys 的值、删除后的父行数和子行数
# 怎么验收：外键开关 0；父行 0、子行 3（三个活动成了孤儿）
# ----------------------------------------------------------------
# 你的代码写在下面：


# 题 3：ORM 默认级联，看它到底发了什么 SQL
# 业务场景：用 ORM 删社团，既没写 cascade 也没写 ondelete，先看清默认行为。
# 本题要用到的语法：relationship 默认配置、before_cursor_execute 事件钩子、rollback
# 要求：
#   1. 用声明式模型建 clubs 和 events 两表，relationship 全部用默认配置
#   2. 连接上装 PRAGMA 监听器，把外键打开
#   3. 预置一个社团和三个活动，然后 session.delete 这个社团并 commit
#   4. 出错时 rollback，打印报错全名与第一行；再打印实际执行的语句条数和每条 SQL
# 怎么验收：报错是 IntegrityError | (sqlite3.IntegrityError)
#           NOT NULL constraint failed: events.club_id；语句 3 条，
#           最后一条是 many=True 的 UPDATE events SET club_id=? WHERE events.id = ?
# ----------------------------------------------------------------
# 你的代码写在下面：


# 题 4：两种正确配置，数语句条数
# 业务场景：同一份删除需求，分别用 ORM 自己删和交给数据库删。
# 本题要用到的语法：cascade="all, delete-orphan"、passive_deletes=True、ForeignKey 的 ondelete
# 要求：
#   1. 写一个可传参的函数，用参数控制 relationship 的 cascade、passive_deletes
#      和外键的 ondelete，每次调用建一个独立的库
#   2. 第一次调用：cascade 为 all, delete-orphan，passive_deletes 为 False，ondelete 不写
#   3. 第二次调用：cascade 为 all, delete-orphan，passive_deletes 为 True，ondelete 为 CASCADE
#   4. 每次都预置一个社团和三个活动，删除社团，打印语句条数、每条 SQL 和剩余父子行数
# 怎么验收：第一次 4 条语句，最后两条是 DELETE events（many=True）和 DELETE clubs
#           第二次 2 条语句，只剩 SELECT clubs 和 DELETE clubs；两次都是父行 0、子行 0
# ----------------------------------------------------------------
# 你的代码写在下面：


# 题 5：把删除改成逻辑删除
# 业务场景：社团注销后活动记录要留档，不能真删。改成打标记。
# 本题要用到的语法：is_deleted 字段、UPDATE 代替 DELETE、查询过滤、func.count
# 要求：
#   1. 用 ORM 建 club_delete.db，clubs 表加 is_deleted 字段，默认 0
#      events 外键写 ondelete RESTRICT，relationship 保持默认配置
#   2. 预置摄影社（外拍活动、作品点评、器材借用）和羽毛球社（周末约球）
#   3. 先直接 session.delete 摄影社，接住报错并 rollback，打印报错第一行
#   4. 改成把摄影社的 is_deleted 置 1，commit
#   5. 打印全部活动的 title 和 club_id、clubs 的总行数、只查 is_deleted 为 0 的社团名
# 怎么验收：直接删报 NOT NULL constraint failed: events.club_id；
#           逻辑删除后四场活动都在，活动归属不变；
#           clubs 总行数 2，存活社团只有羽毛球社
# ----------------------------------------------------------------
# 你的代码写在下面：


# 题 6：部分唯一索引，让删掉的名字可以重建
# 业务场景：社团名不能重复，但已经注销的社团不该继续占着名字。
# 本题要用到的语法：Index(..., unique=True, sqlite_where=...)、text、唯一约束冲突
# 要求：
#   1. 给题 5 的 clubs 表加一个只对活行生效的唯一索引，索引名 ux_clubs_name_alive
#   2. 在逻辑删除摄影社之后，重建一个同名的新摄影社，打印它的 id
#   3. 再建第二个活着的摄影社，接住报错并打印第一行
#   4. 尝试把旧的摄影社恢复成存活，接住报错并打印第一行
#   5. 删掉新建的那个摄影社，再恢复旧的，打印存活社团的 id 和 name、全部活动的 title 和 club_id
# 怎么验收：重建的新社团 id 是 3；再建同名报 UNIQUE constraint failed: clubs.name；
#           直接恢复也报 UNIQUE constraint failed: clubs.name；
#           删掉新的再恢复成功，存活社团是 (1, 摄影社)、(2, 羽毛球社)，四场活动归属不变
# ----------------------------------------------------------------
# 你的代码写在下面：


# 做完检查（逐条对上才算通过）：
# 1. 题 1：三种行为分别是拒绝删除、父子全清、子行外键变 None
# 2. 题 2：外键开关 0，父行 0、子行 3，能说出这就是孤儿数据
# 3. 题 3：报 NOT NULL constraint failed: events.club_id，3 条语句，
#    能指出 ORM 是先把子行外键置空而不是删子行
# 4. 题 4：4 条与 2 条的差距，能说清谁在干活
# 5. 题 5：逻辑删除后四场活动一条没少，存活社团只剩羽毛球社
# 6. 题 6：重建成功、撞名被拦、恢复撞名被拦、删掉新的后恢复成功
