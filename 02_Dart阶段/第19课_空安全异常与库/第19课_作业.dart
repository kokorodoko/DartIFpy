// =====================================================================
// 第 19 课 作业：空安全、异常与库（咖啡店版）
// 姓名：____________    日期：____________
// =====================================================================

// 类 / 异常 / 函数写在 main 外面：

void main() {
  // ---------- 题1：会员资料可能缺这缺那（对应例题1：? / ?? / ??= / ?. / !） ----------
  // 【业务场景】会员资料是一个 Map，昵称、备注、推荐人都可能没填，系统不能崩：
  //   ① 写函数 String buildTitle(String? nickname)：
  //      用 ?? 兜底，返回昵称，没填返回 '匿名顾客'；main 里分别传 '小拿铁' 和 null 打印
  //   ② 写函数 String grantCoupon(String? coupon)：
  //      用 ??= 实现"没券发新人券，有券保持原样"，返回结果；
  //      main 里分别传 null 和 '老客券' 打印
  //   ③ main 里建 Map<String,String> member = {'name':'小拿铁','level':'金卡'}：
  //      用 ?. 取 'phone' 的长度（没这个键，应打印 null，不崩）；
  //      再用 ! 取 'name'（确定有这个键）赋给 String n 并打印
  // 【本题要用到的语法】
  //   String? 可空参数、??、??=、Map 取值可空、?.、! 空断言
  // 你的代码写在下面（函数写 main 外，调用写这下面）：

  // ---------- 题2：收银机开业（对应例题2：late 延迟初始化） ----------
  // 【业务场景】收银机开机时门店名还没下发，开业典礼上才设置；设置前只允许开机：
  //   ① class CashRegister { late String branchName;
  //        void boot() => print('收银机开机自检...');
  //        void open(String name) { branchName = name; print('$branchName 开始营业'); }
  //        void receipt() => print('$branchName 的消费小票');
  //      }
  //   ② main：建机器、boot()、open('豆包咖啡店')、receipt()
  //   ③ 在代码里用注释写一句话：如果在 open 之前调 receipt 会崩什么错？
  // 【本题要用到的语法】
  //   late 字段、类与方法（第17课）
  // 你的代码写在下面：

  // ---------- 题3：余额不足与价格输错（对应例题3：自定义异常 + try/on/finally） ----------
  // 【业务场景】会员卡消费时余额不足要抛专门的异常；收银输入的价格转不成数字要接
  //   FormatException；无论成败都打印一条流水：
  //   ① class BalanceNotEnough implements Exception {
  //        int balance; int need;
  //        BalanceNotEnough(this.balance, this.need);
  //        @override String toString() => '余额不足：余额 $balance，需要 $need';
  //      }
  //   ② void pay(int balance, int need)：need > balance 就 throw BalanceNotEnough(...)，
  //      否则打印 '支付成功，扣款 $need 元'
  //   ③ main：try 里调 pay(20, 35)，on BalanceNotEnough catch (e) 打印 '结账失败：$e'，
  //      finally 打印 '（已记录一笔流水）'
  //   ④ 再写一个 try：int.parse('三十') 用 on FormatException { ... } 接住
  //      （不需要错误对象时可以省略 catch (e)，否则会有未使用警告），
  //      打印 '价格必须是数字'
  //   ⑤ 最后打印 '程序继续运行'
  // 【本题要用到的语法】
  //   implements Exception、throw、try/on...catch/finally、int.parse
  // 你的代码写在下面：

  // ---------- 题4：今天喝什么、卖多少钱（对应例题4：import dart:math） ----------
  // 【业务场景】系统随机推荐一杯咖啡，并用数学工具比较价格：
  //   ① 文件顶部 import 'dart:math';
  //   ② main：List<String> menu = ['美式','拿铁','卡布奇诺','冷萃'];
  //      Random r = Random(); 随机选一杯打印 '今日推荐：xxx'
  //   ③ 用 max(15, 18) 打印 '最高价：18'，用 min(15, 18) 打印 '最低价：15'
  //   ④ 用 r.nextInt(20) 模拟"今天排队人数（0~19）"，打印 '当前排队 N 人'
  // 【本题要用到的语法】
  //   import 'dart:math'、Random、nextInt、max、min
  // 你的代码写在下面：

  // ---------- 题5：三种"不写死类型"各写一遍（对应例题5：var / Object / dynamic） ----------
  // 【业务场景】用三种关键字声明变量，观察它们能装什么、能用什么方法：
  //   ① var priceText = '18元'; 打印它和它的 length；
  //      用注释回答：再写 priceText = 18; 为什么是红线？
  //   ② Object anything = '拿铁'; 再赋成数字 18，打印 anything.toString()；
  //      用注释回答：为什么这里不能直接 anything.length？
  //   ③ dynamic loose = '拿铁'; 打印 loose.length；再赋成 18 并打印 loose；
  //      用注释回答：dynamic 为什么危险（提示：拼错方法名编译期不报错）？
  //   ④ 三行回答用 // 注释直接写在代码旁边即可，不用打印
  // 【本题要用到的语法】
  //   var 类型推断锁死、Object 公共托盘、dynamic 关闭检查、toString、length
  // 你的代码写在下面：

  // ---------- 题6（选做）：一杯咖啡的完整下单防线（本课大综合） ----------
  // 【业务场景】把空安全、异常、随机推荐串成一次真实下单：
  //   ① class SoldOut implements Exception {
  //        String drink; SoldOut(this.drink);
  //        @override String toString() => '$drink 已售罄';
  //      }
  //   ② void order(String drink, int stock, String? note) {
  //        if (stock <= 0) { throw SoldOut(drink); }
  //        String realNote = note ?? '无备注'; // 可空备注兜底
  //        print('出单：$drink，备注：$realNote，库存剩余 ${stock - 1}');
  //      }
  //   ③ main：try 里 order('生椰拿铁', 0, null)，on SoldOut catch (e)
  //      打印 '下单失败：$e'，finally 打印 '（下单流程结束）'
  //   ④ 再正常 order('美式', 5, '少冰') 一次
  //   ⑤ 用 dart:math 的 Random 从 ['美式','拿铁','冷萃'] 随机推荐一杯，
  //      打印 '推荐搭配：xxx'
  // 【本题要用到的语法】
  //   自定义异常 + throw/on/finally、可空参数 + ??、import + Random、类
  // 你的代码写在下面：

}

// =====================================================================
// 【做完检查】
// 1. dart analyze 第19课_作业.dart 必须显示 No issues found!
// 2. dart run 逐题核对（随机题多跑两次确认范围正确）：
//    题1：称呼/券各两行、手机号长度 null、会员名 小拿铁
//    题2：开机自检、开始营业、消费小票
//    题3：余额不足 + 流水 + 价格必须是数字 + 程序继续运行
//    题4：推荐四选一、最高价18、最低价15、排队 0~19
//    题5：四行固定输出 + 三条注释回答
//    题6（选做）：售罄失败 + 流程结束 + 美式出单 + 随机推荐
// =====================================================================
