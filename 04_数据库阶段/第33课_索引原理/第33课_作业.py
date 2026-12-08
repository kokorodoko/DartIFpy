# ============================================
# 第 33 课 课后作业 · 索引原理（Python）
# 姓名：____________    日期：____________
# ============================================

import os, sqlite3, time, random

# 你写的所有代码（建表、造数、建索引、看计划）都写在下面。


# ---------- 题1：造 20 万册书，看全表扫描（对应例题1） ----------
# 业务场景：
#   图书借阅系统的书库有 20 万册书，要按分类查数量。
#   建表 books：id 自增主键、title 文字、category 文字、price 实数、shelf 文字。
#   造数必须严格按下面的规则（随机种子固定，行数和各分类数量才可核对）：
#     random.seed(42)
#     cats = ["文学", "科技", "历史", "童书"]
#     rows = [("书%d" % i, random.choice(cats), round(random.uniform(10, 200), 2),
#              "%02d排" % random.randint(1, 20)) for i in range(200000)]
#   插完后打印：总行数；然后执行
#     SELECT COUNT(*) FROM books WHERE category = '科技'
#   先打印它的 EXPLAIN QUERY PLAN，再打印结果和耗时。
# 本题要用到的语法：
#   CREATE TABLE、executemany + ? 占位符、random.seed、EXPLAIN QUERY PLAN、
#   time.perf_counter()
# 怎么验收（把结果填在横线上）：
#   总行数：______
#   无索引计划：______（是 SCAN 还是 SEARCH？）
#   科技类数量：______
# 你的代码写在下面：




# ---------- 题2：建单列索引，再看计划（对应例题2） ----------
# 业务场景：
#   给 category 建普通索引，再跑题1 那条统计。
#   打印新的执行计划，确认 SCAN 变成了什么。
# 本题要用到的语法：
#   CREATE INDEX idx_books_category ON books(category)、EXPLAIN QUERY PLAN
# 怎么验收（把结果填在横线上）：
#   建索引后计划：______
#   科技类数量是否和题1 一样？______
# 你的代码写在下面：




# ---------- 题3：建联合索引，验最左前缀（对应例题3） ----------
# 业务场景：
#   书库最常查"某分类 + 价格区间"，于是建联合索引 (category, price)。
#   然后分别打印两个查询的计划：
#     ① category = '科技' AND price > 100
#     ② price > 100（不带分类）
# 本题要用到的语法：
#   CREATE INDEX idx_books_category_price ON books(category, price)、
#   EXPLAIN QUERY PLAN
# 怎么验收（把结果填在横线上）：
#   ① 计划：______
#   ② 计划：______
#   ② 里出现的是 SEARCH 还是 SCAN？______
# 你的代码写在下面：




# ---------- 题4：制造两种索引失效（对应例题4） ----------
# 业务场景：
#   同事写了两条"看起来没问题"的查询，计划却都不走索引：
#     ① SELECT COUNT(*) FROM books WHERE price * 2 > 100
#     ② SELECT COUNT(*) FROM books WHERE title LIKE '%三体%'
#   打印它们的执行计划，并在注释里各写一句"怎么改才能走索引"。
# 本题要用到的语法：
#   EXPLAIN QUERY PLAN、LIKE
# 怎么验收（把结果填在横线上）：
#   ① 计划：______
#   ② 计划：______
#   两条查询分别怎么改？（写在注释里）
# 你的代码写在下面：




# ---------- 题5：测索引的写入代价（对应例题5） ----------
# 业务场景：
#   在同一个 books.db 里建两张表 a、b（结构相同：id 自增主键、k 整数、v 文字）。
#   a 不建索引；b 建两个索引 idx_b_k(k)、idx_b_v(v)。
#   各插 2 万行并计时（每张表单独计时），打印两次耗时；
#   再用 PRAGMA index_list('b') 打印 b 的索引清单。
# 本题要用到的语法：
#   CREATE INDEX、time.perf_counter()、PRAGMA index_list('表名')
# 怎么验收（把结果填在横线上）：
#   无索引插入 2 万行：______ 秒
#   两个索引插入 2 万行：______ 秒（比前者慢还是快？______）
#   b 的索引清单：______（几条，第二列是几）
# 你的代码写在下面：




# ============================================
# 做完检查：
#   5 道题全部运行、在终端真正看到计划输出；
#   题1 总行数 200000；无索引计划是 SCAN books；科技类 49961；
#   题2 计划是 SEARCH books USING COVERING INDEX idx_books_category (category=?)；
#       数量仍是 49961；
#   题3 ① 计划是 SEARCH books USING COVERING INDEX idx_books_category_price
#       (category=? AND price>?)；② 计划是 SCAN books USING COVERING INDEX
#       idx_books_category_price（全扫，但只读索引）；
#   题4 ① SCAN books USING COVERING INDEX idx_books_category_price；
#       ② SCAN books；改法写在注释里（列不动、前缀匹配）；
#   题5 两次耗时都打印、有索引的明显更慢；index_list 有 2 条、第二列 0；
#   全部代码没有手拼 SQL 字符串，参数一律用 ? 占位符。
# ============================================
