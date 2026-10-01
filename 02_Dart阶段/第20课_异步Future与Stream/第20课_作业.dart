// =====================================================================
// 第 20 课 作业：异步 Future 与 Stream（咖啡店版）
// =====================================================================
// 【写作业的规矩】
// 1. 只有题目，没有任何代码可抄。每道题都要从空文件开始自己敲，不能复制粘贴例题
// 2. 实在卡住：先翻讲义第 20 课对应小节 → 再看例题 → 还不会就把题目喂给 AI 问思路
// 3. 每写完一道题：先 dart analyze 第20课_作业.dart 看到 No issues found!
//    再 dart run 第20课_作业.dart 跑给它看（异步会真实等待几秒，正常现象）
// 4. 每道题用注释写清楚你这一步在干嘛
// 5. 每道题之间用 print('----- 题N -----'); 隔开
// 6. 姓名日期填这里：
// 姓名：____________    日期：____________
//
// 【小提示】
// - 凡是用到 Stream / StreamSubscription / Stream.periodic 的题，
//   文件最顶部写 import 'dart:async';
// - 凡是函数里要 await，函数（包括 main）必须标 async
// - 定时：Duration(seconds: 1) 或 Duration(milliseconds: 500)
// =====================================================================

// 异步函数 / Stream 函数写在 main 外面：

void main() async {
  // ---------- 题1：咖啡机做一杯要等 1 秒（对应例题1：async / await / Future.delayed） ----------
  // 【业务场景】点一杯美式，咖啡机现磨需要 1 秒，做好后提示取餐：
  //   ① 在 main 外写 Future<String> brew(String name) async { ... }：
  //      先 await Future.delayed(Duration(seconds: 1)); 再 return '$name 做好了';
  //   ② main 里（main 已标 async）依次：
  //      print('已下单，等待制作') → await brew('美式') 拿到结果打印 → print('请到取餐口取咖啡')
  // 【本题要用到的语法】
  //   Future<String> 返回类型、async、await、Future.delayed、Duration
  // 【和例题的不同】例题是做奶茶等 2 秒；本题是做咖啡等 1 秒，打印文案按题面写，
  //   且要求你自己写出完整的 brew 函数（例题函数给在代码里，作业没有）。
  // 【最终应该打印】（约 1 秒后）
  //   已下单，等待制作
  //   美式 做好了
  //   请到取餐口取咖啡
  // 你的代码写在下面（brew 写 main 外，调用写这下面）：

  // ---------- 题2：先查会员，再查优惠券（对应例题2：Future 盒子 + 串行 await） ----------
  // 【业务场景】查优惠券必须先知道会员是谁，两步有依赖，必须排队：
  //   ① Future<String> fetchMember(String id) async：等 500 毫秒，return '会员$id'
  //   ② Future<String> fetchCoupon(String member) async：等 500 毫秒，
  //      return '$member 的优惠券：买一送一'
  //   ③ 再写 Future<int> todayPoints() async { return 66; }
  //   ④ main 里：
  //      - 不 await，写 Future<int> box = todayPoints(); 打印 '没拆的小票：$box'
  //      - int p = await todayPoints(); 打印 '今日积分：$p'
  //      - print('开始查询...')
  //      - String m = await fetchMember('VIP8');
  //      - String c = await fetchCoupon(m);   // 第二步的参数就是第一步的结果
  //      - 打印 c，再 print('查询完毕')
  // 【本题要用到的语法】
  //   多个 async 函数、不 await 拿到 Future 实例、两个 await 串行
  // 【和例题的不同】例题是查会员+订单、积分 88；本题是查会员+优惠券、积分 66，
  //   多了一个"先打印小票再拆票"的对照，要自己安排打印顺序。
  // 【最终应该打印】（约 1 秒后，第一行小票字样以实际 Instance 输出为准）
  //   没拆的小票：Instance of 'Future<int>'
  //   今日积分：66
  //   开始查询...
  //   会员VIP8 的优惠券：买一送一
  //   查询完毕
  // 你的代码写在下面：

  // ---------- 题3：扣款失败的两种接法（对应例题3：try-catch + then/catchError/whenComplete） ----------
  // 【业务场景】会员卡扣款可能因为"余额不足"失败，要求两种写法各写一遍：
  //   ① Future<String> charge(bool ok) async：等 300 毫秒，
  //      ok 为 false 就 throw Exception('余额不足，扣款失败')，否则 return '扣款成功'
  //   ② 写法一：try { await charge(false) 并打印结果 } catch (e) { 打印 'try-catch 接住：$e' }
  //      finally { 打印 '无论成败都归还银行卡' }
  //   ③ 写法二：await charge(false).then((r) => print(r))
  //      .catchError((e) => print('catchError 接住：$e'))
  //      .whenComplete(() => print('链式流程结束'));
  //   ④ 最后 print(await charge(true)); 验证成功情况
  // 【本题要用到的语法】
  //   async 里 throw、try/catch/finally、then/catchError/whenComplete 链式
  // 【和例题的不同】例题是"支付网关超时"；本题是"余额不足，扣款失败"，
  //   finally/whenComplete 的文案按题面写（还银行卡、链式流程结束）。
  // 【最终应该打印】
  //   try-catch 接住：Exception: 余额不足，扣款失败
  //   无论成败都归还银行卡
  //   catchError 接住：Exception: 余额不足，扣款失败
  //   链式流程结束
  //   扣款成功
  // 你的代码写在下面：

  // ---------- 题4：咖啡机进度心跳（对应例题4：Stream.periodic + listen + cancel） ----------
  // 【业务场景】咖啡机每隔 1 秒上报一次制作进度，上报 3 次后关机：
  //   ① 文件顶部确保 import 'dart:async';
  //   ② main 里：int cup = 0;
  //      Stream<int> heartbeat = Stream.periodic(Duration(seconds: 1), (n) => n);
  //   ③ StreamSubscription<int> sub = heartbeat.listen((n) {
  //        cup++; print('第 ${n + 1} 秒，正在制作第 $cup 杯');
  //      });
  //   ④ await Future.delayed(Duration(milliseconds: 3200));
  //      await sub.cancel();
  //      print('咖啡机关机，共制作 $cup 杯');
  // 【本题要用到的语法】
  //   import 'dart:async'、Stream.periodic、listen、StreamSubscription、cancel
  // 【和例题的不同】例题是门口叫号机；本题是咖啡机进度心跳，文案换成"制作第 N 杯"，
  //   计数变量名用 cup，别照抄 count。
  // 【最终应该打印】（约 3.2 秒后）
  //   第 1 秒，正在制作第 1 杯
  //   第 2 秒，正在制作第 2 杯
  //   第 3 秒，正在制作第 3 杯
  //   咖啡机关机，共制作 3 杯
  // 你的代码写在下面：

  // ---------- 题5：咖啡出杯流水线（对应例题5：async* + yield + await for） ----------
  // 【业务场景】三杯咖啡一杯杯现做，每杯间隔 600 毫秒，前台逐杯取走：
  //   ① Stream<String> coffeeLine(List<String> names) async* {
  //        for (String name in names) {
  //          await Future.delayed(Duration(milliseconds: 600));
  //          yield '$name 出杯';
  //        }
  //      }
  //   ② main 里用 await for 逐杯接收 ['美式','拿铁','卡布奇诺']，
  //      每杯打印 '前台取走：xxx'；流结束后打印 '今日流水线收工'
  // 【本题要用到的语法】
  //   Stream<String>、async*、yield、await for、List 字面量
  // 【和例题的不同】例题是奶茶 3 杯间隔 500 毫秒、打印"取到"；本题是咖啡、
  //   间隔 600 毫秒、打印"前台取走"，名单内容也不同。
  // 【最终应该打印】（约 1.8 秒后）
  //   前台取走：美式 出杯
  //   前台取走：拿铁 出杯
  //   前台取走：卡布奇诺 出杯
  //   今日流水线收工
  // 你的代码写在下面：

  // ---------- 题6（选做）：一次完整的异步点单（本课大综合） ----------
  // 【业务场景】会员点单要串行经过"查会员 → 扣款 → 出杯"，任一步失败都要友好提示：
  //   ① Future<String> checkMember(bool ok) async {
  //        await Future.delayed(Duration(milliseconds: 300));
  //        if (!ok) { throw Exception('会员服务连不上'); }
  //        return '会员VIP8';
  //      }
  //   ② Future<String> charge(String member, bool ok) async {
  //        await Future.delayed(Duration(milliseconds: 300));
  //        if (!ok) { throw Exception('余额不足'); }
  //        return '$member 扣款 18 元成功';
  //      }
  //   ③ Stream<String> makeCups() async* {
  //        for (String name in ['美式', '拿铁']) {
  //          await Future.delayed(Duration(milliseconds: 400));
  //          yield '$name 出杯';
  //        }
  //      }
  //   ④ main：用一个大 try-catch 包住：先 await checkMember(false)（故意让它失败），
  //      成功才继续 await charge(...)，再 await for 收两杯咖啡；
  //      catch (e) 打印 '点单失败，请稍后再试：$e'；
  //      finally 打印 '点单流程结束'
  //   ⑤ 再把 checkMember(false) 改成 checkMember(true)、charge 第二参传 true，
  //      另写一段（可放在同一个 main 里、第一道流程之后）跑通成功分支，
  //      成功分支也要 finally 风格地打印 '点单流程结束'
  // 【本题要用到的语法】
  //   串行 await、async 内 throw + try-catch-finally、async*/yield、await for
  // 【和例题的不同】没有一道例题把"两步串行请求 + Stream 出杯 + 失败/成功两条分支"
  //   串在一起；这就是真实 App 点单接口的骨架，写出来说明异步你真的上手了。
  // 【最终应该打印】（失败分支在前，约 0.3 秒；成功分支在后，约 2 秒）
  //   点单失败，请稍后再试：Exception: 会员服务连不上
  //   点单流程结束
  //   会员VIP8 扣款 18 元成功
  //   美式 出杯
  //   拿铁 出杯
  //   全部咖啡已出齐
  //   点单流程结束
  //   （成功分支里"全部咖啡已出齐"在 await for 循环结束后打印，别漏）
  // 你的代码写在下面：

}

// =====================================================================
// 【做完检查】
// 1. dart analyze 第20课_作业.dart 必须显示 No issues found!
// 2. dart run 逐题核对（异步会等待，耐心看打印顺序，顺序错了就是 await 没写对）：
//    题1：下单 →（1秒）美式做好了 → 取餐
//    题2：小票 Instance → 积分66 → 会员 → 优惠券买一送一
//    题3：两种接法各接住一次"余额不足"，最后扣款成功
//    题4：（3.2秒）3 次制作进度 + 关机共制作 3 杯
//    题5：（1.8秒）3 杯咖啡依次出杯 + 收工
//    题6（选做）：失败分支友好提示，成功分支扣款+两杯出杯，两个"点单流程结束"
// 3. 全部跑对后说「交付第20课」
// =====================================================================
