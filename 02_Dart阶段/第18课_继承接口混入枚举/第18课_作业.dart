// =====================================================================
// 第 18 课 作业：继承、接口、混入、枚举（咖啡店版）
// 姓名：____________    日期：____________
// =====================================================================

// 类 / mixin / enum 定义写在 main 外面：

void main() {
  // ---------- 题1：拿铁与美式（对应例题1：继承 + super + 重写 + 多态） ----------
  // 【业务场景】咖啡店所有咖啡有名字和价格；拿铁多一个"奶量（毫升）"，
  //   美式的介绍词要带"无糖无奶"；收银台把它们装进同一个列表统一介绍：
  //   ① class Coffee：String name、int price；构造 Coffee(this.name, this.price)；
  //      方法 String describe() => '$name，$price 元'
  //   ② class Latte extends Coffee：多 int milk 字段；
  //      构造 Latte(String name, int price, this.milk) : super(name, price)；
  //      重写 describe 返回 '$name，$price 元，加奶 $milk 毫升'
  //   ③ class Americano extends Coffee：构造用 super 转发；
  //      重写 describe 返回 '$name，$price 元（无糖无奶，提神）'
  //   ④ main：建拿铁('拿铁',18,150)、美式('美式',15)，逐个 print describe；
  //      再建 List<Coffee> menu = [拿铁, 美式]，for-in 统一 print describe
  // 【本题要用到的语法】
  //   extends、: super(...)、@override 重写、List<父类> 装子类（多态）
  // 你的代码写在下面（类在 main 外写，调用写在这下面）：

  // ---------- 题2：饮品岗位说明书（对应例题2：abstract 抽象类） ----------
  // 【业务场景】总部规定所有饮品必须能"制作出餐"，但笼统的饮品不实现；
  //   咖啡和茶各自实现，另外总部还提供一句通用欢迎语：
  //   ① abstract class Beverage：String name、int price；构造装好；
  //      抽象方法 String make();（无函数体）
  //      普通方法 void welcome() => print('欢迎光临，点了 $name')
  //   ② class CupCoffee extends Beverage：super 构造；
  //      实现 make 返回 '咖啡机现磨：$name'
  //   ③ class CupTea extends Beverage：super 构造；
  //      实现 make 返回 '热水冲泡：$name'
  //   ④ main：List<Beverage> 装 咖啡('美式',15)、茶('茉莉绿茶',10)，
  //      for-in 里先 welcome() 再 print(make())
  // 【本题要用到的语法】
  //   abstract class、无函数体抽象方法、extends + super、@override 实现
  // 你的代码写在下面：

  // ---------- 题3：能付款也能打印小票的订单（对应例题3：implements 多接口） ----------
  // 【业务场景】定义两份"合同"：可付款、可打印小票；订单类两份都签：
  //   ① class Payable { int pay(int money) => money; }（接口里只写个样子）
  //   ② class Printable { void printTicket() {} }
  //   ③ class Order implements Payable, Printable：
  //      String drinkName; int price; Order(this.drinkName, this.price);
  //      重写 pay：print('收款 $money 元') 并返回找零 money - price
  //      重写 printTicket：print('小票：$drinkName 应付 $price 元')
  //   ④ main：建 Order('拿铁', 18)，先 printTicket()，
  //      再 int change = order.pay(20); print('找零 $change 元')
  // 【本题要用到的语法】
  //   implements 多个接口（逗号）、@override 重写、字段也要自己声明
  // 你的代码写在下面：

  // ---------- 题4：会员折扣与积分技能包（对应例题4：mixin 混入） ----------
  // 【业务场景】把"会员打折"和"积分"做成两个技能包，订单需要哪个混哪个：
  //   ① mixin MemberDiscount {
  //        int get price; // 约定：混入方得有 price
  //        int memberPrice() => price - 5;
  //      }
  //   ② mixin Points {
  //        int get price;
  //        int earnPoints() => price; // 消费 1 元积 1 分
  //      }
  //   ③ class VipOrder with MemberDiscount, Points {
  //        @override int price; String drinkName;
  //        VipOrder(this.drinkName, this.price);
  //      }
  //   ④ main：建 VipOrder('生椰拿铁', 22)，打印
  //      '会员价 ${o.memberPrice()} 元'、'本单积分 ${o.earnPoints()}'
  // 【本题要用到的语法】
  //   mixin 定义、with 多个 mixin、mixin 里抽象 getter 约定字段
  // 你的代码写在下面：

  // ---------- 题5：订单状态枚举（对应例题5：enum + switch + values） ----------
  // 【业务场景】订单状态只有固定四种，用 enum 锁死，按状态打印中文进度：
  //   ① enum OrderStatus { pending, making, done, cancelled }
  //   ② class CoffeeOrder {
  //        String drinkName; OrderStatus status;
  //        CoffeeOrder(this.drinkName, this.status);
  //        void showStatus()：switch(status) 四个 case 分别打印
  //          pending→'$drinkName：待支付'、making→'$drinkName：制作中'、
  //          done→'$drinkName：已完成'、cancelled→'$drinkName：已取消'
  //      }
  //   ③ main：建两单（美式/制作中、拿铁/已完成）调 showStatus；
  //      再 for-in 遍历 OrderStatus.values，打印每个状态的 index 和 name
  // 【本题要用到的语法】
  //   enum、字段类型用枚举、switch 枚举分支、.index/.name/.values
  // 你的代码写在下面：

  // ---------- 题6（选做）：点单流水线综合演练（继承 + 抽象 + 枚举 + 多态） ----------
  // 【业务场景】把本课所有东西串起来：抽象饮品 + 两种子类 + 杯型枚举影响价格，
  //   一张订单列表统一出单：
  //   ① enum Size { middle, large }（中杯/大杯），大杯比中杯贵 3 元
  //   ② abstract class Drink2 {
  //        String name; int basePrice; Size size;
  //        Drink2(this.name, this.basePrice, this.size);
  //        int get price => basePrice + (size == Size.large ? 3 : 0); // 第14课三元
  //        String make(); // 抽象方法
  //      }
  //   ③ class CoffeeDrink extends Drink2 {
  //        CoffeeDrink(String n, int p, Size s) : super(n, p, s);
  //        @override String make() => '咖啡机现磨 $name';
  //      }
  //      class TeaDrink extends Drink2 {
  //        TeaDrink(String n, int p, Size s) : super(n, p, s);
  //        @override String make() => '热水冲泡 $name';
  //      }
  //   ④ List<Drink2> orders 放三杯：美式15中杯、拿铁18大杯、茉莉茶10大杯；
  //      for-in：print(make())，再 print('价格 ${d.price} 元')；
  //      最后累加 price 打印'本批总价 N 元'
  // 【本题要用到的语法】
  //   enum、abstract、extends/super、getter 计算、三元、List<父类> 多态、累加
  // 你的代码写在下面：

}

// =====================================================================
// 【做完检查】
// 1. dart analyze 第18课_作业.dart 必须显示 No issues found!
// 2. dart run 逐题核对（见各题"最终应该打印"）：
//    题1：拿铁加奶150 / 美式无糖无奶，菜单列表同样两行
//    题2：欢迎语 + 咖啡机现磨 / 热水冲泡
//    题3：小票 / 收款20 / 找零2
//    题4：会员价17 / 积分22
//    题5：两单中文状态 + 0 pending ~ 3 cancelled
//    题6（选做）：三杯制作方式与价格 15/21/13，总价 49
// =====================================================================
