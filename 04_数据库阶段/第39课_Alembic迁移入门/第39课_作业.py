# ============================================
# 第 39 课 课后作业 · Alembic 迁移入门（Python）
# 姓名：____________    日期：____________
# ============================================

# 场景：校园社团活动报名。六道题在同一个工作目录里按顺序做完，
# 前一题的库就是后一题的起点，中途不要删库、不要重建目录。
# 每道题做完先跑验收命令，数字和这里写的一致再往下一题走。
# 迁移编号（那一串十二位十六进制）每台机器都不一样，验收只看它出现在哪、链路对不对。

# 题 1：把环境和配置搭起来（对应例题 1）
# 业务场景：社团要上新系统，结构以后只会越来越复杂，先把迁移工具装好。
# 本题要用到的语法：alembic init、alembic.ini 的连接串、env.py 的 sys.path 与 target_metadata
# 要求：
#   1. 新建工作目录，写 models.py，只放一个 Event 模型，表名 events，四列：
#      id 主键、name 字符串 40、fee 浮点、quota 整数
#   2. 装 alembic，执行 init，生成 migrations 目录
#   3. 改三处配置：ini 里的连接串改成 sqlite:///club.db；env.py 顶部补 sys.path 和
#      from models import Base；target_metadata 改成 Base.metadata
#   4. 故意先把 target_metadata 留成 None，跑一次 autogenerate，把报错第一行抄在下面
#   5. 改好之后再跑 current，记录它到底打印了什么
# 怎么验收：报错以 Can't proceed with --autogenerate option 开头，后面提到
#           does not provide a MetaData object；
#           current 只打印两行 INFO、没有任何版本号；
#           目录里多出一个 club.db，里面还没有任何表
# ----------------------------------------------------------------
# 抄报错第一行：


# 记录 current 的输出：


# 你的代码写在下面：


# 题 2：把 events 表建出来（对应例题 2）
# 业务场景：活动表要落地，从零建表，第一条迁移就这么来。
# 本题要用到的语法：revision --autogenerate、upgrade head、alembic_version
# 要求：
#   1. 模型维持题 1 的四列，不动
#   2. 生成一条迁移，说明写「建 events 表」
#   3. 打开生成的文件，抄下 revision 的值、down_revision 的值，以及 upgrade、downgrade 两个函数体
#   4. 执行升级，再打印版本表和 events 的列
# 怎么验收：生成日志里有 Detected added table 'events'；
#           升级日志的箭头左边是空的，右边是这条迁移的编号；
#           版本表只有一行，值等于 revision；
#           events 四列依次是 id INTEGER、name VARCHAR(40)、fee FLOAT、quota INTEGER
# ----------------------------------------------------------------
# revision 与 down_revision：


# upgrade 和 downgrade 的函数体：


# 你的代码写在下面：


# 题 3：加一个可空列，再退回去看看（对应例题 3）
# 业务场景：活动要能写地点，但老活动没有地点，这一列必须允许为空。
# 本题要用到的语法：可空列的 add_column、downgrade -1、降级对数据的影响
# 要求：
#   1. 模型加 place，可空，字符串 30
#   2. 生成迁移并升级
#   3. 插两行真实数据：外拍活动、费用 15.0、名额 20、地点 南湖公园；
#      作品点评、费用 0.0、名额 30、地点空
#   4. 退一条，打印版本号、events 的列名、行数、全部数据
#   5. 再升回最新，同样打印这四样
# 怎么验收：退一条之后版本号回到题 2 那条，events 只剩四列，行数还是 2，
#           每行只剩四列的值；
#           再升回来 place 列回来了，但两行的 place 都是 None，
#           南湖公园没有回来——这一条要能自己解释清楚为什么
# ----------------------------------------------------------------
# 退一条之后打印的四样：


# 升回最新之后打印的四样：


# 你的代码写在下面：


# 题 4：加一个非空列，先让它报错（对应例题 4）
# 业务场景：活动要看报名状态，这一列不许空，老活动也得有个初始状态。
# 本题要用到的语法：server_default、batch_alter_table 摘默认值、current 判断版本停在哪
# 要求：
#   1. 模型加 status，字符串 10，非空
#   2. 照 autogenerate 的原样生成并升级，把报错里的错误行和 SQL 行抄在下面
#   3. 用 current 看版本号停在哪，记下来
#   4. 改这条迁移：先带 server_default 填「报名中」，再用 batch 把默认值摘掉
#   5. 升级，然后打印建表语句里 status 那一行，以及两行的全部数据
# 怎么验收：报错是 Cannot add a NOT NULL column with default value NULL；
#           SQL 是 ALTER TABLE events ADD COLUMN status VARCHAR(10) NOT NULL；
#           失败后版本号停在题 3 那条，列没加进来，两行数据完好；
#           修好之后两行 status 都是 报名中，
#           建表语句里是 status VARCHAR(10) NOT NULL，后面没有 DEFAULT
# ----------------------------------------------------------------
# 抄报错（错误行 + SQL 行）：


# 失败后 current 停在哪：


# 修好后的 DDL 与数据：


# 你的代码写在下面：


# 题 5：改列名，别让它删了你的数据（对应例题 5）
# 业务场景：name 这个名字太泛，全组约定改成 event_name，长度不变。
# 本题要用到的语法：alter_column 的 new_column_name、autogenerate 对改名的误判
# 要求：
#   1. 模型把 name 改名 event_name，长度 40 不变
#   2. 生成迁移，把日志里两条 Detected 抄下来，并写一句它把改名当成了什么操作
#   3. 照原样升级一次，抄报错
#   4. 改成手写的 alter_column 写法，升级，打印两行数据
# 怎么验收：两条 Detected 分别是 added column 'events.event_name' 和 removed column 'events.name'；
#           原样升级报 Cannot add a NOT NULL column with default value NULL；
#           手写后升级成功，两行的 event_name 仍然是 外拍活动 和 作品点评
# ----------------------------------------------------------------
# 两条 Detected：


# 原样升级的报错：


# 你的代码写在下面：


# 题 6：改列类型，SQLite 只认 batch（对应例题 6）
# 业务场景：会费要用两位小数存，浮点会攒误差，全组决定改成定点数。
# 本题要用到的语法：batch_alter_table 改类型、near TYPE 报错
# 要求：
#   1. 模型把 fee 改成定点数，总长 8、小数位 2
#   2. 生成迁移，抄 Detected type change 那一行
#   3. 照原样升级，抄报错两行
#   4. 改成 batch 写法，升级，打印建表语句里 fee 那一行与两行数据
# 怎么验收：Detected 那行是 from FLOAT() to Numeric(precision=8, scale=2) on 'events.fee'；
#           报错是 near "TYPE": syntax error，SQL 是 ALTER TABLE events ALTER COLUMN fee TYPE NUMERIC(8, 2)；
#           修好后建表语句里是 fee NUMERIC(8, 2) NOT NULL，
#           数据里 15 和 0 后面不带小数点
# ----------------------------------------------------------------
# Detected 那一行：


# 原样升级的报错：


# 你的代码写在下面：


# ============================================
# 做完检查
# ============================================
# 1. 六处报错原文都是从终端抄下来的，不是凭印象写的
# 2. 每一题的 upgrade 都真的跑过，current 和 head 对得上
# 3. 工作目录里只有 models.py、alembic.ini、migrations、club.db 和自己的打印脚本，
#    没有备份文件、没有副本目录
# 4. 每条迁移脚本的说明都能讲清「这一条改了什么、为什么这么改」
# 5. 能不看讲义说清：降级之后 place 的值为什么回不来，
#    以及为什么改类型必须包 batch
