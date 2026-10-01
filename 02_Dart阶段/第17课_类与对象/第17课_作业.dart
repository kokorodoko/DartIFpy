// =====================================================================
// 第 17 课 作业：类与对象（咖啡店版）
// =====================================================================
// 【写作业的规矩】
// 1. 只有题目，没有任何代码可抄。每道题都要从空文件开始自己敲，不能复制粘贴例题
// 2. 实在卡住：先翻讲义第 17 课对应小节 → 再看例题 → 还不会就把题目喂给 AI 问思路
// 3. 每写完一道题：先 dart analyze 第17课_作业.dart 看到 No issues found!
//    再 dart run 第17课_作业.dart 跑给它看（每个类定义在 main 外面，main 里使用）
// 4. 每道题用注释写清楚你这一步在干嘛
// 5. 每道题之间用 print('----- 题N -----'); 隔开
// 6. 姓名日期填这里：
// 姓名：____________    日期：____________
//
// 【小提示】
// - 本文件结构：先在外面定义各个类，再在 main 里创建对象、调用（照例题的排版）
// - 一个文件里可以放多个类；类与类之间不需要分隔符
// - 上一课的箭头函数（=>）本课照样能用：getter 一行取值、方法一行返回都行
// =====================================================================

// 类定义写在 main 外面（这一行下面开始写你的类）：

void main() {
  // ---------- 题1：一杯咖啡的基本盘（对应例题1：类、this 构造、方法） ----------
  // 【业务场景】给咖啡店定义 Coffee 类，每杯有名字、价格、杯型三个字段：
  //   ① class Coffee 三个字段：String name、int price、String size
  //   ② 构造 Coffee(this.name, this.price, this.size)（三字段全 this 简写）
  //   ③ 方法 String describe()：返回 "$size 的$name，$price 元"
  //   ④ main 里建两杯并打印 describe：
  //      大杯的美式 15 元；小杯的拿铁 18 元
  // 【本题要用到的语法】
  //   class、字段贴类型、this. 构造、方法 return、创建对象不用 new
  // 【和例题的不同】例题只有 name、price 两个字段；本题多一个 size 字段，
  //   且方法返回的是"$size 的$name"拼句，顺序变了不能照抄。
  // 【最终应该打印】
  //   大杯的美式，15 元
  //   小杯的拿铁，18 元
  // 你的代码写在下面（类在 main 外写，调用写在这下面）：

  // ---------- 题2：从进货单造咖啡（对应例题2：命名构造 fromMap） ----------
  // 【业务场景】进货单是"键值都是字符串"的 Map，用命名构造 fromMap 造咖啡，
  //   缺的项用 ?? 兜底：
  //   ① class Coffee2（名字随便起，但别和题1重名）：
  //      String name、int sugar、String origin（产地）
  //   ② 普通构造 Coffee2(this.name, this.sugar, this.origin)
  //   ③ 命名构造 Coffee2.fromMap(Map<String, String> data)
  //      初始化列表：name = data['name'] ?? '杂豆'、
  //      sugar = int.parse(data['sugar'] ?? '100')、
  //      origin = data['origin'] ?? '云南'
  //   ④ describe()：返回 "$origin 的$name，糖度 $sugar"
  //   ⑤ main：用 fromMap({'name': '瑰夏', 'sugar': '30', 'origin': '埃塞'})
  //      造一杯打印；再用空 Map {} 造一杯打印
  // 【本题要用到的语法】
  //   命名构造 类名.名字()、初始化列表 : 字段 = 表达式、?? 、int.parse
  // 【和例题的不同】例题只兜底 name 和 sugar 两项；本题三个字段全要兜底，
  //   且输出拼句顺序是"产地 的 名字"。
  // 【最终应该打印】
  //   埃塞 的瑰夏，糖度 30
  //   云南 的杂豆，糖度 100
  // 你的代码写在下面：

  // ---------- 题3：储值卡扣款（对应例题3：getter/setter + 新增校验） ----------
  // 【业务场景】咖啡店储值卡：卡号创建后只读；余额不能为负；消费扣款时
  //   余额不足也要拦下：
  //   ① class VipCard：String _cardId、int _balance
  //   ② getter：String get cardId、int get balance
  //   ③ setter balance：负数直接打印"余额不能为负，已拦下"并 return
  //   ④ 方法 void spend(int money)：
  //      如果 money > _balance，打印"余额不足，当前余额 N 元"并 return；
  //      否则 _balance -= money（注意：方法内部可以直接动 _balance，
  //      不用走 setter）
  //   ⑤ main：建卡 ('SVIP888', 100)，打印卡号、余额；
  //      消费 30 后打印余额；消费 90（余额不足）看拦截；再直接把 balance
  //      赋成 -5 看 setter 拦截，最后打印余额
  // 【本题要用到的语法】
  //   _私有字段、getter/setter、方法里动 _balance、if 拦截 return
  // 【和例题的不同】例题只有 setter 拦负数；本题新增一个 spend 方法做
  //   "扣款余额不足"拦截——这是方法级校验，和 setter 级校验是两道门。
  // 【最终应该打印】
  //   SVIP888
  //   100
  //   余额不足，当前余额 70 元
  //   余额不能为负，已拦下
  //   70
  //  【注意】先消费30 → 70；再消费90 → 不够拦下（此时打印"当前余额 70"）；
  //   再赋值 -5 → 拦下；最终余额 70。
  // 你的代码写在下面：

  // ---------- 题4：开业统计（对应例题4：static） ----------
  // 【业务场景】店级数据：开业至今卖出总杯数（static 计数器）+ 门店名常量：
  //   ① class CoffeeShop：
  //     static int totalSold = 0;
  //     static const String branchName = '豆包咖啡店';
  //     String drinkName; int price;
  //     CoffeeShop(this.drinkName, this.price) { totalSold++; }
  //   ② 静态方法 static String openHours() => '07:30 - 21:00';
  //   ③ main：创建三杯（美式15、拿铁18、冷萃20），逐杯打印 drinkName；
  //      再打印 总杯数 / 门店名 / 营业时间
  // 【本题要用到的语法】
  //   static 字段、static const、static 方法、构造里 totalSold++
  // 【和例题的不同】例题只有 static 字段和 const；本题还要写一个
  //   static 方法 openHours，并且每杯打印自己的名字（用了对象就无警告）。
  // 【最终应该打印】
  //   美式
  //   拿铁
  //   冷萃
  //   开业至今共卖出 3 杯
  //   门店：豆包咖啡店
  //   营业时间：07:30 - 21:00
  // 你的代码写在下面：

  // ---------- 题5：好评平均分与最高分（对应例题5：类 + List + getter 计算） ----------
  // 【业务场景】门店收集顾客打分（1~5），算平均分（空列表防除零），
  //   再找最高分：
  //   ① class ReviewCard：
  //     String drinkName; List<int> ratings;
  //     ReviewCard(this.drinkName, this.ratings);
  //   ② getter int get average：
  //      isEmpty 先给 0；否则 for-in 累加，return total ~/ ratings.length
  //   ③ getter int get best：用第 15 课打擂台找出 ratings 里的最大值；
  //      空列表也返回 0（顺手防一下）
  //   ④ main：'美式' 打分 [4, 5, 3, 5] → 平均 4、最高 5；
  //      '新饮品' 打分 [] → 平均 0、最高 0
  // 【本题要用到的语法】
  //   类字段 List<int>、getter 里算、isEmpty 防除零、for-in 打擂台
  // 【和例题的不同】例题只算平均分；本题还要用第 15 课打擂台套路写
  //   第二个 getter 求最高分，把两课的知识焊在一起。
  // 【最终应该打印】
  //   美式 平均分：4，最高分：5
  //   新饮品 平均分：0，最高分：0
  // 你的代码写在下面：

  // ---------- 题6（选做）：订单流水 + 总营业额（第15课 + 第17课 综合） ----------
  // 【业务场景】把本课 Coffee 类装进第 15 课的 List，一个订单一个对象，
  //   用 static 计数器数总杯数，getter 算总营业额：
  //   ① class OrderCoffee：static int totalOrders = 0；
  //     String name; int price; OrderCoffee(this.name, this.price) { totalOrders++; }
  //   ② List<OrderCoffee> today = []; 把三杯订单 add 进去
  //      （美式15、拿铁18、冷萃20）
  //   ③ for-in 遍历 today，逐杯打印"卖出一杯：xxx"
  //   ④ 打印 OrderCoffee.totalOrders（3）——注意：这是类上的 static，
  //      跟 today 列表长度无关，但它俩都是 3
  //   ⑤ int total = 0; for-in 累加每杯 price，打印"今日营业额：N 元"
  // 【本题要用到的语法】
  //   List<类名>、add、for-in 遍历 List 里的对象、对象.price 取字段、static
  // 【和例题的不同】例题都是"一个对象算自己的数据"；本题把多个对象装进
  //   List 一起管——对象数组 + static 全局计数 + 求和，开店管账的雏形。
  // 【最终应该打印】
  //   卖出一杯：美式
  //   卖出一杯：拿铁
  //   卖出一杯：冷萃
  //   今天共卖出 3 杯
  //   今日营业额：53 元
  // 你的代码写在下面：

}

// =====================================================================
// 【做完检查】
// 1. dart analyze 第17课_作业.dart 必须显示 No issues found!
// 2. dart run 逐题核对（见各题"最终应该打印"）：
//    题1：大杯的美式，15 元 / 小杯的拿铁，18 元
//    题2：埃塞 的瑰夏，糖度 30 / 云南 的杂豆，糖度 100
//    题3：SVIP888 / 100 / 余额不足，当前余额 70 元 / 余额不能为负，已拦下 / 70
//    题4：三杯名 + 3 杯 + 豆包咖啡店 + 07:30 - 21:00
//    题5：平均 4 最高 5 / 平均 0 最高 0
//    题6（选做）：三杯逐杯 + 3 杯 + 53 元
// 3. 全部跑对后说「交付第17课」
// =====================================================================
