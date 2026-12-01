# ============================================
# 第 26 课 课后作业 · 文件持久化与路由拆分（Python）
# 姓名：____________    日期：____________
#
# 做题规矩：
# 1. 除了文件末尾的"开店门面"（固定套路），本文件没有现成代码，请自己从头敲；
# 2. 可以翻看《第26课_讲义》里的例题，看懂后自己变通；
# 3. 这节课的"运行结果"在浏览器 /docs 里验收（方法同前：运行、Try it out、
#    Execute、把真实返回填进注释）；
# 4. 本题的账会存进 records.json（在作业文件同目录），随时用 VS Code 打开看；
#    要验证"重启数据还在"：Ctrl + C 关掉程序，再重新运行，再访问接口看数据；
# 5. 问AI！
# 6. 请填写姓名，日期。
#
# 运行方法：
#   终端里执行  python 第26课_作业.py
#   改完代码后，在终端按 Ctrl + C 打烊，再重新运行。
# ============================================

import os
import json
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
import uvicorn

app = FastAPI()

# 你写的所有代码（ok 函数、load/save 函数、RecordIn 模型、RECORDS、接口），
# 都写在这一行下面、文件末尾门面之上。


# ---------- 题1：记账本读写函数 + 列表接口（对应例题1，本题加一个小弯） ----------
# 业务场景：
#   你的记账本 records.json 记录每一笔开销：项目（item，文字）+ 金额（amount，整数）。
#   初始没有文件时，第一次运行要给 3 笔"样例账"（而不是空列表）：
#     1: {"item": "奶茶", "amount": 15}
#     2: {"item": "午饭", "amount": 20}
#     3: {"item": "打车", "amount": 12}
#   自增编号 NEXT_ID 从 4 开始。
#   接口要求：
#     (1) 所有成功响应走 ok()（{"code": 0, "message": "ok", "data": ...}）；
#     (2) load_records()：文件存在就读回（记住：键要转回整数！），
#         文件不存在就返回上面那 3 笔初始账；
#     (3) save_records(data)：写回文件，encoding="utf-8" + ensure_ascii=False + indent=2 一样不能少；
#     (4) GET /records 返回全部账目 {"total": N, "items": [...]}。
# 本题要用到的语法：
#   import os / import json、os.path.exists 判断、
#   with open(..., encoding="utf-8") 读写、json.load / json.dump、
#   {int(k): v for k, v in data.items()}、字典遍历转列表、return ok({...})
# 和例题的不同（注意变通）：
#   例题文件不存在时返回空字典 {}；
#   本题要求文件不存在时返回 3 笔初始账——"没有文件"和"文件里是空的"是两回事，
#   想清楚 load_records 的两个分支各返回什么。
# 怎么验收（把结果数字填在横线上）：
#   第一次运行（还没有 records.json），访问 GET /records ：
#     total = ______
#   关掉程序重跑，再访问 GET /records ：
#     total = ______（还是 3，说明初始账每次都重新生成）
# 你的代码写在下面（ok 函数、load_records、save_records、RECORDS、NEXT_ID、列表接口）：




# ---------- 题2：新增一笔账（对应例题2 的新增，本题加一个小弯） ----------
# 业务场景：
#   新增一笔开销。业务规则：**金额必须大于 0**——如果 amount 小于等于 0，
#   要 raise HTTPException(status_code=400, detail="金额必须大于0")，不入账。
#   正常时：入账、存盘，返回带 id 的新账。
# 本题要用到的语法：
#   class RecordIn(BaseModel)（item: str、amount: int）、POST 接口、
#   请求体参数 record: RecordIn、if 判断 小于等于 0（amount <= 0）、
#   raise HTTPException(status_code=400, ...)、global NEXT_ID、
#   save_records( )、手动拼返回、return ok(...)
# 和例题的不同（注意变通）：
#   例题新增没有业务规则；本题要自己判断金额合不合法——
#   第 25 课讲过"业务规则靠 if 判断"，这里就用上了。
# 怎么验收（把结果抄在下面）：
#   访问 POST /records 填 {"item": "咖啡", "amount": 25}：
#     返回的 id = ______
#   访问 POST /records 填 {"item": "白嫖", "amount": 0}：
#     状态码 = ______，响应体 = ____________________
#   再填 {"item": "退款", "amount": -5}：
#     状态码 = ______
#   打开 records.json，确认咖啡（id=4）已经写进去了：
#     文件里有没有"咖啡"？______
# 你的代码写在下面（RecordIn 模型和 POST 接口）：




# ---------- 题3：删一笔账（对应例题2 的删除） ----------
# 业务场景：
#   记账记错了要删掉。删除成功返回剩余笔数 remaining；删不存在的编号 404。
#   别忘了：删完要存盘！
# 本题要用到的语法：
#   DELETE 接口、路径参数 int、if id not in RECORDS 判断、
#   raise HTTPException(status_code=404, detail=...)、del 删除、
#   save_records( )、len( )、return ok(...)
# 和例题的不同（注意变通）：
#   例题删的是待办（title/done）；
#   本题删的是账目（item/amount），detail 文案自己定（比如"没有这笔账"）。
# 怎么验收（把结果填在横线上）：
#   访问 DELETE /records/4 （删掉题2加的咖啡）：
#     remaining = ______
#   再访问 DELETE /records/4 删一次：
#     状态码 = ______，响应体 = ____________________
#   打开 records.json：咖啡还在吗？______
# 你的代码写在下面：




# ---------- 题4：改一笔账（对应例题2 的修改） ----------
# 业务场景：
#   记错了金额要改。修改成功返回改后的完整账目；编号不存在 404。
#   注意：修改也要存盘！
# 本题要用到的语法：
#   PUT 接口、路径参数 int、请求体 record: RecordIn、
#   if id not in RECORDS 判断、raise HTTPException、字典改值、
#   save_records( )、return ok(...)
# 和例题的不同（注意变通）：
#   例题改的是待办的 title/done；
#   本题改的是账目的 item/amount，detail 文案用"没有这笔账"。
# 怎么验收（把结果填在横线上）：
#   访问 PUT /records/1 填 {"item": "奶茶", "amount": 18}（奶茶涨价了）：
#     返回的 amount = ______
#   访问 PUT /records/99 填任意内容：
#     状态码 = ______，响应体 = ____________________
#   打开 records.json：1 号账的 amount 变 18 了吗？______
# 你的代码写在下面：




# ---------- 题5（选做）：把记账接口拆进 router（对应例题3） ----------
# 业务场景：
#   接口多了，把全部记账接口搬进新文件 records_router.py，
#   本文件（main）只留组装。
#   要求：
#     (1) 新建 records_router.py，把题1~题4 的接口全部搬进去，
#         开头写 router = APIRouter(prefix="/records", tags=["记账"])，
#         接口里 @app 全部改成 @router；
#     (2) load_records/save_records/RecordIn/ok 这些也一起搬过去；
#     (3) 本文件只保留：import、app = FastAPI()、
#         app.include_router(records_router)（注意 import 的名字要对应）、
#         末尾开店门面；
#     (4) 运行 python 第26课_作业.py（main 文件），功能跟没拆之前完全一样。
# 本题要用到的语法：
#   from records_router import records_router 或 等价写法、
#   APIRouter(prefix=..., tags=...)、@router.xxx、app.include_router(...)
# 和例题的不同（注意变通）：
#   例题拆的是"待办 API"，路由文件叫 todos_router.py、对象叫 router；
#   本题拆的是记账 API，文件名、import 名、前缀、tags 都要自己配套改，
#   别照抄例题的 todos_router/router 不换名。
# 怎么验收（把结果填在横线上）：
#   运行后访问 GET /records ：total = ______（跟题1 一样就对了）
#   打开 /docs：记账接口是不是都归在"记账"分组下？______
# 你的代码写在下面（先建 records_router.py，再把组装写在这里）：




# ========== 开店门面（固定套路，不用改） ==========
if __name__ == "__main__":
    uvicorn.run(app, host="127.0.0.1", port=8000)


# ============================================
# 做完检查：
#   5 道题（题5选做）全部运行、在 /docs 里真正看到结果；
#   题1 没有 records.json 时 total=3，键转回整数没有 KeyError；
#   题2 咖啡 id=4 且写进了文件，amount=0 和 -5 都被 400 拦下；
#   题3 删咖啡后 remaining 正确、再删 404，文件里咖啡没了；
#   题4 奶茶 amount 改成 18 且写进了文件，改 99 号 404；
#   题5 拆文件后功能不变、/docs 里按"记账"分组；
#   全程 records.json 中文正常、缩进整齐，没有乱码和 \uXXXX。
# 都完成后，保存文件，对老师说「交付第26课」。
# ============================================
