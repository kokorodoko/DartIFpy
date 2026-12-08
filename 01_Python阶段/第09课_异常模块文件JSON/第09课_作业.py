# ============================================
# 第 09 课 课后作业 · 异常、模块、文件、JSON（Python）
# 姓名：____________    日期：____________
# ============================================


# ---------- 题1：点单数量输不错（对应例题1，小变化：输错要反复重问） ----------
# 业务场景：
#   收银台让顾客输入要买几杯奶茶。要求：
#     用 while 循环 + try/except，输入不是整数（比如"三杯"或 abc）时
#     打印"数量必须是整数，请重新输入"，然后继续问，直到输入正确的整数，
#     最后打印"好的，您点了 X 杯"。
#   提示：可以先写一个变量存结果，try 里转换成功就用 break 跳出循环。
# 本题要用到的语法：
#   while 循环、input( )、int( )、try/except ValueError、break
# 你的代码写在下面：




# ---------- 题2：字典取错键的翻车现场（对应例题2，本题要求先踩一次坑） ----------
# 业务场景：
#   菜单是一个字典，顾客可能点到菜单上没有的东西。
#   第一步：先写 menu = {"珍珠奶茶": 12, "椰果奶茶": 14}，
#           直接 print(menu["美式"])（菜单里没有美式），运行一次，
#           把报错最后一行原样抄在下面：
#
#           报错信息：____________________________________________
#
#   第二步：用 try/except 接住 KeyError，取不到时打印"菜单上没有这款"；
#           再补一个 finally，里面打印"点单流程结束"，
#           运行确认：无论取没取到，finally 这句都会打印。
# 本题要用到的语法：
#   字典取值、（故意触发）KeyError、try/except KeyError、finally
# 你的代码（含错误版本和修正后的版本）写在下面：




# ---------- 题3：钱不够的专门铃声（对应例题3，自定义异常换皮） ----------
# 业务场景：
#   奶茶一杯 12 元，顾客付款可能不够。请你：
#     1）自定义一个异常类 MoneyNotEnoughError（继承 Exception，类里写 pass 即可）；
#     2）写函数 pay(price, money)：如果 money < price，
#        raise MoneyNotEnoughError，提示信息写清楚还差多少元
#        （例如钱给了 10、价格 12，提示"还差2元"）；
#        够了就返回 f"收款成功，找零{money - price}元"；
#     3）用 try/except 接住这个自定义异常，分别测试：
#        pay(12, 10) 应打印"下单失败： 还差2元"（提示文字意思对即可）
#        pay(12, 20) 应返回"收款成功，找零8元"
# 本题要用到的语法：
#   class XxxError(Exception)、raise、try/except 自定义异常、f-string
# 你的代码写在下面：




# ---------- 题4：今日特调与幸运折扣（对应例题4，import 换皮） ----------
# 业务场景：
#   用标准库做两件事：
#     1）import random，把菜单写成一个列表（至少 4 款饮品），
#        用 random.choice( ) 随机选出一款打印"今日特调：xxx"；
#     2）from datetime import datetime，打印当前下单时间，
#        格式为"下单时间：年-月-日 时:分"（用 strftime）；
#     3）再用 random.randint(1, 10) 随机抽一个 1~10 的整数，
#        当作折扣券金额打印"您抽到了 X 元抵扣券"。
# 本题要用到的语法：
#   import random、random.choice、random.randint、from datetime import datetime、
#   datetime.now( )、strftime
# 你的代码写在下面：




# ---------- 题5：会员卡存盘（对应例题5，JSON 换皮） ----------
# 业务场景：
#   把一张会员卡信息存进 JSON 文件，下次开门还能读回来。
#     1）定义字典 card = {"name": "小明", "balance": 50, "level": "金卡"}；
#     2）用 with open 把它写进文件"会员卡.json"，
#        json.dump 记得加 ensure_ascii=False、indent=2；
#     3）再用 with open 读回来（读的部分套 try/except FileNotFoundError，
#        文件不存在时打印"会员卡文件不存在"并把数据设为空字典 {}）；
#     4）打印读回的字典，以及持卡人姓名 data["name"]（应为 小明）。
#   运行后去作业文件所在文件夹看看，应该能看到一个"会员卡.json"，
#   用 VS Code 打开它，确认中文没有乱码。
# 本题要用到的语法：
#   import json、with open、encoding="utf-8"、json.dump、json.load、
#   try/except FileNotFoundError
# 你的代码写在下面：




# ---------- 题6（选做）：找不到配置就喊专门的错（对应例题5 + 例题3） ----------
# 业务场景：
#   后端程序启动时要读配置文件 config.json，文件找不到是一种业务错误，
#   不能只打印一句含糊的话。
#     1）自定义异常 ConfigNotFoundError（继承 Exception）；
#     2）写函数 load_config(path)：用 with open + json.load 读文件，
#        如果抛出 FileNotFoundError，就在 except 里
#        raise ConfigNotFoundError(f"配置文件{path}找不到")；
#     3）主程序里用 try/except ConfigNotFoundError 调用
#        load_config("肯定不存在.json")，接住后打印"启动失败：xxx"。
#   提示：这叫"把底层错误翻译成业务错误"，except 里可以再 raise 新异常。
# 本题要用到的语法：
#   自定义异常、try/except FileNotFoundError、except 里 raise 新异常、
#   json.load、再次 try/except 接住自定义异常
# 你的代码写在下面：




# ============================================
# 参考结果：
#   题1 故意输错几次，确认程序不崩且会反复重问；
#   题2 的 KeyError 亲手跑出来并抄好，finally 每次都打印；
#   题3 钱不够和钱给够两种情况都测试；
#   题5 文件夹里真的出现"会员卡.json"且中文不乱码。
# ============================================
