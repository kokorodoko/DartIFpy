// =====================================================================
// 第 22 课 Dart 阶段上机考试（闭卷，90 分钟，满分 100 分）
// =====================================================================
// 姓名：____________    日期：____________    得分：__________
//
// 【考试规矩】
// 1. 闭卷：不看讲义、不看作业、不搜网页；可以查 VS Code 的自动补全
// 2. 一、二、三题直接把答案写在每题下面的"我的答案："注释行上
// 3. 第四题在本文件 main 中真实写代码，dart analyze 到 No issues found!
//    且 dart run 输出正确才算对
// 4. 交卷前自己运行一遍，读码题可以在脑子里跑，也可以动手跑验证
// 5. 全中文作答，代码变量名可以用英文，打印内容必须和题目要求一字不差
// =====================================================================

// ===================== 一、判断题（每题 3 分，共 30 分） =====================
// 正确写"对"，错误写"错"，写在"我的答案"后面。

// 1. 用 var a = '奶茶'; 声明后，后面还可以写 a = 123; 让它装数字。
//    我的答案：______

// 2. String? name; 声明后，可以直接写 print(name.length);，编译能通过。
//    我的答案：______

// 3. final int price = 15; 之后不能再让 price 指向别的值。
//    我的答案：______

// 4. 在 async 函数里调用另一个 async 函数却不写 await，能直接拿到结果值。
//    我的答案：______

// 5. 重写 == 运算符的同时，必须一起重写 hashCode。
//    我的答案：______

// 6. Dart 一个类可以用 extends 同时继承好几个父类。
//    我的答案：______

// 7. mixin（混入）里面可以像普通类一样写构造函数。
//    我的答案：______

// 8. 普通的 Stream 默认可以被多个 listen 同时订阅。
//    我的答案：______

// 9. int.tryParse('abc') 转换失败时会抛出 FormatException 异常。
//    我的答案：______

// 10. 建 List 时可以用 collection-for 在方括号里批量生成元素。
//     我的答案：______

// ===================== 二、读代码写输出（每题 6 分，共 24 分） =====================
// 只读代码，把打印结果逐行写在"我的输出"下面（不要漏行）。

// 11.
// void main() {
//   int a = 17;
//   int b = 5;
//   print(a ~/ b);
//   print(a % b);
//   print('美式 $a 元，$b 杯');
// }
//    我的输出：
//    ______
//    ______
//    ______

// 12.
// void main() {
//   List<int> prices = [15, 18, 20];
//   int sum = prices.fold(0, (a, b) => a + b);
//   print(sum);
//   List<String> tags = [for (int p in prices) '¥$p'];
//   print(tags);
// }
//    我的输出：
//    ______
//    ______

// 13.
// class Drink {
//   String name;
//   Drink(this.name);
//   void make() => print('做饮品 $name');
// }
// class Tea extends Drink {
//   Tea(String n) : super(n);
//   @override
//   void make() => print('泡茶 $name');
// }
// void main() {
//   List<Drink> ds = [Drink('柠檬'), Tea('茉莉')];
//   for (Drink d in ds) {
//     d.make();
//   }
// }
//    我的输出：
//    ______
//    ______

// 14.
// Future<String> brew() async {
//   await Future.delayed(Duration(milliseconds: 100));
//   return '咖啡好了';
// }
// void main() async {
//   String? coupon;
//   print(coupon ?? '无券');
//   coupon ??= '新人券';
//   print(coupon);
//   print('等');
//   print(await brew());
//   print('取');
// }
//    我的输出（共 5 行）：
//    ______
//    ______
//    ______
//    ______
//    ______

// ===================== 三、选择题（每题 4 分，共 16 分） =====================
// 把选项字母写在"我的答案"后面。

// 15. 变量声明为 String? name;，想安全地取得它的长度（为 null 时结果也是 null，
//     不崩溃），应该写：
//     A. name.length        B. name!.length        C. name?.length        D. name.length!
//     我的答案：______

// 16. 在 async 函数中 await 一个可能抛异常的 Future，最规范的错误处理方式是：
//     A. 不用处理，Future 会自己消失
//     B. 用 try-catch 包住 await，或在 Future 链上写 catchError
//     C. 加一个 ! 就不会报错
//     D. 把函数的 async 去掉
//     我的答案：______

// 17. 关于 factory 工厂构造函数，正确的是：
//     A. 它必须每次都 new 一个全新对象，不能做别的
//     B. 它可以先加工数据、做类型转换，甚至返回已有对象，再交出去
//     C. 它不能和命名构造一起使用
//     D. 它只能用在泛型类上
//     我的答案：______

// 18. 代码写了 if (drink is Coffee) { drink.addShot(); }，大括号里能直接调用
//     Coffee 的 addShot 方法，是因为：
//     A. 加了 ! 空断言
//     B. is 判断成立后编译器做了"类型提升"，自动把它当 Coffee
//     C. Coffee 是所有类的父类
//     D. dynamic 关闭了检查
//     我的答案：______

// ===================== 四、上机编码（共 30 分） =====================
// 在下面 main 外面和 main 里面真实写代码，要求 analyze 无问题、运行输出完全一致。

// 19.（12 分）写一个结账函数：
//     int settleBill(List<int> prices, bool vip)
//     规则：先求所有价格之和；vip 为 true 时总价打 8 折并向下取整（~/），
//     false 时原价返回。
//     main 中分别调用 settleBill([15, 18, 20], true) 和
//     settleBill([15, 18, 20], false)，并打印：
//       会员价：42
//       原价：53
//     （提示：53*8/10 = 42.4，向下取整为 42）

// 20.（18 分）写一个 Coffee 类并完成异步点单：
//   ① class Coffee：两个字段 String name、int price；普通构造；
//     重写 toString 返回 '$name（¥$price）'；
//     方法 Future<String> order() async：await 延迟 300 毫秒，
//     返回 '$name 出杯'。
//   ② main 中：建 Coffee('美式', 15) 和 Coffee('拿铁', 18) 两杯，
//     依次 await 下单并打印返回结果，再打印 '结账：${两杯价格之和} 元'。
//   ③ 再写一个 Future<String> risky(bool ok) async：ok 为 false 时
//     throw Exception('咖啡机故障')；main 里用 try-catch 调 risky(false)，
//     捕获后打印 '已处理故障：Exception: 咖啡机故障'。
//   期望输出（顺序如此，前两杯之间有约 0.3 秒间隔）：
//     美式 出杯
//     拿铁 出杯
//     结账：33 元
//     已处理故障：Exception: 咖啡机故障

void main() async {
  // 第 19、20 题的代码写在这里（需要的类和函数写在 main 外面、本注释下方）：

}

// =====================================================================
// 【交卷自查】
// 1. 一~三题答案都写了；第四题 dart analyze 显示 No issues found!
// 2. dart run 第22课_上机考试.dart 的输出和 19、20 题期望逐字一致
// 3. 交卷：保存文件，不再改动
// =====================================================================
