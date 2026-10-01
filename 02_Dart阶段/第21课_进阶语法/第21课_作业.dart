// =====================================================================
// 第 21 课 作业：进阶语法（咖啡店版）
// =====================================================================
// 【写作业的规矩】
// 1. 只有题目，没有任何代码可抄。每道题都要从空文件开始自己敲，不能复制粘贴例题
// 2. 实在卡住：先翻讲义第 21 课对应小节 → 再看例题 → 还不会就把题目喂给 AI 问思路
// 3. 每写完一道题：先 dart analyze 第21课_作业.dart 看到 No issues found!
//    再 dart run 第21课_作业.dart 跑给它看
// 4. 每道题用注释写清楚你这一步在干嘛
// 5. 每道题之间用 print('----- 题N -----'); 隔开
// 6. 姓名日期填这里：
// 姓名：____________    日期：____________
//
// 【小提示】
// - 类、泛型类、扩展方法都写在 main 外面
// - 重写 == 的同时必须重写 hashCode（Object.hash(字段1, 字段2, ...)）
// - 泛型占位符习惯上写 T，尖括号跟在函数名/类名后面
// =====================================================================

// 类 / 泛型 / extension 写在 main 外面：

void main() {
  // ---------- 题1：出餐托盘什么都能放（对应例题1：泛型函数 + 泛型类） ----------
  // 【业务场景】出餐托盘有时放咖啡名（字符串）、有时放价格（小数），
  //   再写一个取"最后一个物品"的泛型函数：
  //   ① T lastItem<T>(List<T> items)：返回 items.last，main 里分别对
  //      ['美式','拿铁','卡布奇诺'] 和 [15.0, 18.5, 20.0] 调用并打印
  //   ② class CupTray<T> { T? item; void put(T x) {...} T? take() {...} }
  //      main 里：CupTray<String> 放 '拿铁' 并取出打印；
  //      CupTray<double> 放 18.5 并取出打印
  // 【本题要用到的语法】
  //   泛型函数 <T>、泛型类 class X<T>、可空字段 T?
  // 【和例题的不同】例题是取第一个 firstItem + 储物柜 Locker；本题取最后一个
  //   lastItem，类名换成 CupTray，且要实例化 String 和 double 两种托盘。
  // 【最终应该打印】
  //   最后一杯：卡布奇诺
  //   最后价格：20.0
  //   托盘里：拿铁
  //   托盘里：18.5
  // 你的代码写在下面（函数和类写 main 外，调用写这下面）：

  // ---------- 题2：咖啡师认咖啡（对应例题2：is / as / 级联 ..） ----------
  // 【业务场景】吧台只认统一的 Drink，咖啡师要先认出是美式还是拿铁，
  //   美式加热水、拿铁加奶；最后用级联一口气完成一杯拿铁：
  //   ① class Drink { String name; Drink(this.name); void serve() => print('出杯：$name'); }
  //      class Americano extends Drink { Americano(String n): super(n);
  //        void addWater() => print('$name 加热水'); }
  //      class Latte extends Drink { Latte(String n): super(n);
  //        void addMilk() => print('$name 加牛奶'); }
  //   ② void barista(Object item)：用 is 判断，Americano 调 addWater，
  //      Latte 调 addMilk，都不是就 print('不是咖啡')
  //   ③ main：barista(Americano('冰美式')); barista(Latte('燕麦拿铁'));
  //      再写 Drink d = Latte('Dirty'); print(d is Latte); 用 (d as Latte).addMilk();
  //   ④ 用级联 .. 对 Latte('香草拿铁') 连续：serve()、addMilk()、改 name='大杯香草拿铁'，
  //      最后 print('完成：${对象.name}')
  // 【本题要用到的语法】
  //   继承、is 类型判断与自动提升、as 强制转换、.. 级联
  // 【和例题的不同】例题是茶/咖啡两个子类、加珍珠/加浓缩；本题是美式/拿铁、
  //   加热水/加牛奶，且级联里包含一次给字段重新赋值。
  // 【最终应该打印】
  //   冰美式 加热水
  //   燕麦拿铁 加牛奶
  //   true
  //   Dirty 加牛奶
  //   出杯：香草拿铁
  //   香草拿铁 加牛奶
  //   完成：大杯香草拿铁
  // 你的代码写在下面：

  // ---------- 题3：咖啡小票拼拼乐（对应例题3：collection-if / for / 展开 ...） ----------
  // 【业务场景】会员才送小点心、糖浆口味要逐行列出、会员账单多一行折扣、
  //   饮品和周边两个列表要合并成完整商品清单：
  //   ① bool member = true;
  //      List<String> treats = ['餐巾纸', if (member) '免费小点心']; 打印
  //   ② List<String> syrups = ['香草', '焦糖', '榛果'];
  //      List<String> receipt = ['==== 小票 ====',
  //        for (String s in syrups) '可选糖浆：$s', '================'];
  //      用 for-in 逐行打印 receipt
  //   ③ Map<String,int> bill = {'拿铁': 18, if (member) '会员立减': -3}; 打印
  //   ④ List<String> drinks = ['美式','拿铁']; List<String> goods = ['咖啡豆','马克杯'];
  //      List<String> catalog = ['饮品：', ...drinks, '周边：', ...goods]; 打印
  // 【本题要用到的语法】
  //   collection-if、collection-for、Map 中的 collection-if、展开 ...
  // 【和例题的不同】例题是奶茶小料和冷热饮；本题是糖浆、周边商品和会员立减，
  //   要求同时在 List 和 Map 两种集合里用 collection-if。
  // 【最终应该打印】
  //   随餐：[餐巾纸, 免费小点心]
  //   ==== 小票 ====
  //   可选糖浆：香草
  //   可选糖浆：焦糖
  //   可选糖浆：榛果
  //   ================
  //   账单：{拿铁: 18, 会员立减: -3}
  //   [饮品：, 美式, 拿铁, 周边：, 咖啡豆, 马克杯]
  // 你的代码写在下面：

  // ---------- 题4：给字符串和数字加外挂（对应例题4：extension） ----------
  // 【业务场景】菜单名想一键加"推荐"标签，杯数想一键生成点杯列表：
  //   ① extension Tag on String { String recommend() => '【店长推荐】$this'; }
  //      main 打印 '生椰拿铁'.recommend() 和 '冰美式'.recommend()
  //   ② extension Cups on int {
  //        List<String> cupsOf(String name) => [for (int i=0;i<this;i++) name];
  //      }
  //      main 打印 4.cupsOf('浓缩') 和 2.cupsOf('卡布奇诺')
  // 【本题要用到的语法】
  //   extension on String / on int、this 指代调用者、collection-for
  // 【和例题的不同】例题是价格符号 ¥；本题是"店长推荐"标签，且要给两种类型
  //   各写一个 extension，别漏了 int 那个。
  // 【最终应该打印】
  //   【店长推荐】生椰拿铁
  //   【店长推荐】冰美式
  //   [浓缩, 浓缩, 浓缩, 浓缩]
  //   [卡布奇诺, 卡布奇诺]
  // 你的代码写在下面：

  // ---------- 题5：咖啡订单数据类（对应例题5：factory + final + copyWith + ==） ----------
  // 【业务场景】咖啡订单从收银机以 Map 传来；改份数不能动原订单；
  //   内容相同的两张订单应视为同一单：
  //   ① class CoffeeOrder {
  //        final String name; final int price; final int shots; // 品名/价格/浓缩份数
  //        const CoffeeOrder(this.name, this.price, this.shots);
  //        factory CoffeeOrder.fromMap(Map<String,Object?> data) { ... 三个 as 转换 ... }
  //        CoffeeOrder copyWith({String? name, int? price, int? shots}) {
  //          return CoffeeOrder(name ?? this.name, price ?? this.price, shots ?? this.shots);
  //        }
  //        重写 ==（三个字段全等）、hashCode（Object.hash 三个字段）、
  //        toString（返回 '咖啡订单($name, ¥$price, $shots份浓缩)'）
  //      }
  //   ② main：fromMap 造一单 {'name':'拿铁','price':18,'shots':2} 打印；
  //      copyWith(shots: 3) 造新单打印；再打印原订单证明没变；
  //      造两单内容相同的 CoffeeOrder('美式',15,1)，打印 a==b；
  //      放进 Set 打印长度
  // 【本题要用到的语法】
  //   final 不可变字段、factory 命名工厂构造、as 转换、copyWith、
  //   == / hashCode / toString 成套重写
  // 【和例题的不同】例题是奶茶订单（糖度）；本题是咖啡订单（浓缩份数 shots），
  //   字段名和 toString 文案都不同，照抄奶茶字段名会对不上题面。
  // 【最终应该打印】
  //   咖啡订单(拿铁, ¥18, 2份浓缩)
  //   加浓后：咖啡订单(拿铁, ¥18, 3份浓缩)
  //   原订单：咖啡订单(拿铁, ¥18, 2份浓缩)
  //   同内容是否相等：true
  //   Set 中订单数：1
  // 你的代码写在下面：

  // ---------- 题6（选做）：一批订单的流水线（本课大综合） ----------
  // 【业务场景】收银机导出一批 Map 订单，要转成数据类、提取品名、统一调价、去重统计：
  //   ① 复用题5的 CoffeeOrder 类（确保题5已写好）
  //   ② main 准备 List<Map<String,Object?>> raw = [
  //        {'name':'美式','price':15,'shots':1},
  //        {'name':'拿铁','price':18,'shots':2},
  //        {'name':'美式','price':15,'shots':1},
  //      ];
  //   ③ 用 collection-for 把它们批量 fromMap 成 List<CoffeeOrder> orders
  //   ④ 再用 collection-for 取出所有品名，打印 '今日品名：[...]'
  //   ⑤ 对第一单用 copyWith(price: 12) 生成优惠单，打印 '优惠单：...'
  //   ⑥ 把 orders 直接放进 Set<CoffeeOrder>，打印 '去重后订单数：N'
  //      （两条美式内容相同，应只剩 2 个）
  // 【本题要用到的语法】
  //   factory 批量造对象、collection-for 加工集合、copyWith、==/hashCode 去重、泛型 List
  // 【和例题的不同】例题都是单个对象操作；本题第一次处理"一批数据"，
  //   把 factory、集合语法、copyWith、值比较串成真实收银台的导出流程。
  // 【最终应该打印】
  //   今日品名：[美式, 拿铁, 美式]
  //   优惠单：咖啡订单(美式, ¥12, 1份浓缩)
  //   去重后订单数：2
  // 你的代码写在下面：

}

// =====================================================================
// 【做完检查】
// 1. dart analyze 第21课_作业.dart 必须显示 No issues found!
// 2. dart run 逐题核对：
//    题1：卡布奇诺 / 20.0 / 拿铁 / 18.5
//    题2：热水、牛奶各一行 + true + Dirty 加牛奶 + 级联三行
//    题3：随餐、小票 4 行、账单、商品目录
//    题4：两个推荐标签 + 4 杯浓缩 + 2 杯卡布奇诺
//    题5：拿铁订单、加浓 3 份、原订单 2 份、true、Set 长度 1
//    题6（选做）：品名列表、12 元优惠单、去重后 2
// 3. 全部跑对后说「交付第21课」
// =====================================================================
