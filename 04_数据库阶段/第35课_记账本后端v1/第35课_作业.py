# ============================================
# 第 35 课 课后作业 · 社团经费报销后端（Python）
# 姓名：____________    日期：____________
# ============================================

from fastapi import FastAPI
import uvicorn

app = FastAPI(title="社团经费报销后端")

# 你写的模型、表、接口函数都写在这一行下面、文件末尾门面之上。
# 数据库文件 club_expense.db 生成在作业同目录；想清空重来，删掉它再运行。


# ---------- 题1：建表、预置分类、成员接口 ----------
# 业务场景：
#   社团经费报销要先有成员和经费分类。
#   三张表：
#     members：id 主键、name 文字唯一；
#     expense_categories：id 主键、name 文字唯一，启动时预置
#       「办公、活动、宣传」三个分类（只在表为空时插入）；
#     expenses：id 主键、amount 浮点、purpose 文字可空，
#       member_id 外键指向 members.id，category_id 外键指向 expense_categories.id。
#   再写两个接口：
#     POST /members 建成员，重名返回 409；
#     GET /members 按 id 升序列出成员。
# 本题要用到的语法：
#   DeclarativeBase、Mapped、mapped_column、ForeignKey、create_all、
#   sessionmaker、依赖注入、HTTPException、select
# 怎么验收（把结果填在横线上）：
#   建成员「启航」状态码：______
#   再建一次同名成员状态码：______
#   GET /members 列表：______
# 你的代码写在下面：




# ---------- 题2：报销记录写接口 ----------
# 业务场景：
#   成员提交报销单，写 POST /expenses。
#   请求体含 member_id、category_id、amount（必须大于 0）、purpose 可空；
#   先检查成员和分类在不在，不在分别返回 404，detail 写明缺的是谁；
#   通过后 add、commit、refresh，返回完整记录。
# 本题要用到的语法：
#   Pydantic BaseModel、Field(gt=0)、session.get、session.commit、session.refresh
# 怎么验收（把结果填在横线上）：
#   三笔报销（办公 12.5 打印纸、活动 50 场地费、宣传 8 海报）状态码：______
#   坏成员状态码：______　坏分类状态码：______
#   amount 传 0 的状态码：______
# 你的代码写在下面：




# ---------- 题3：报销记录查询 ----------
# 业务场景：
#   写 GET /expenses，member_id、category_id 为可选查询参数，
#   按 id 升序、limit 默认 20 且上限 100；
#   再写 GET /expenses/{expense_id}，记录不存在返回 404。
# 本题要用到的语法：
#   可选参数动态拼 where、limit、路径参数、session.get
# 怎么验收（把结果填在横线上）：
#   只查活动类（category_id=2）返回几条：______，id 是多少：______
#   GET /expenses/1 的用途（purpose）：______
#   GET /expenses/99 状态码：______
# 你的代码写在下面：




# ---------- 题4：改报销单与删报销单 ----------
# 业务场景：
#   写 PUT /expenses/{expense_id}：只更新请求里给了的字段，
#   amount、purpose 没传就保持原值，记录不存在返回 404；
#   写 DELETE /expenses/{expense_id}：删除并返回 deleted_id，
#   不存在同样 404。
# 本题要用到的语法：
#   Pydantic 更新模型、if is not None、session.delete、commit
# 怎么验收（把结果填在横线上）：
#   把第一条金额改成 15，返回金额：______
#   改不存在的记录状态码：______
#   删第三条返回：______，再删一次状态码：______
# 你的代码写在下面：




# ---------- 题5：按经费分类统计 ----------
# 业务场景：
#   写 GET /stats/category，必传 member_id，成员不存在返回 404；
#   按分类统计每类笔数和金额合计，按分类名排序，
#   返回每项含 category、count、total。
# 本题要用到的语法：
#   func.count、func.sum、join、group_by、order_by
# 怎么验收（把结果填在横线上）：
#   成员 1 的统计（按返回顺序抄全）：______
#   坏成员状态码：______
# 你的代码写在下面：




# ========== 开店门面（固定套路，不用改） ==========
if __name__ == "__main__":
    uvicorn.run(app, host="127.0.0.1", port=8000)


# ============================================
# 做完检查：
#   五个题全部运行、在 /docs 里真正看到每个接口；
#   题1 建成员 201、重名 409；
#   题2 三笔报销 201，坏成员/坏分类 404，金额 0 返回 422；
#   题3 活动类 1 条且 id=2，第一条用途是打印纸，坏记录 404；
#   题4 第一条改后金额 15.0，删除第三条返回 {'deleted_id': 3}，再删 404；
#   题5 统计顺序为
#     办公 count 1 total 15.0 → 宣传 count 1 total 8.0 → 活动 count 1 total 50.0；
#   所有 SQL 参数都走 ORM 与占位符，没有手拼 SQL 字符串。
# ============================================
