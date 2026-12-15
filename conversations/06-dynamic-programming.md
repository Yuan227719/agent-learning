# 为什么完全平方数要多开一格，最长递增子序列却不用

2026-12-14 至 12-15 · [返回对话目录](README.md)

[279 完全平方数](https://leetcode.cn/problems/perfect-squares/) · [322 零钱兑换](https://leetcode.cn/problems/coin-change/) · [300 最长递增子序列](https://leetcode.cn/problems/longest-increasing-subsequence/)。保留了错误代码与追问，缩进和代码框按对话内容整理。

## 提问 1 · 完全平方数的数组长度与遍历范围

```python
class Solution:
    def numSquares(self, n: int) -> int:
        dp = [float('inf')] * (n)
        dp[1] = 1
        for i in range(2,n,1):
            for j in range(1,int(i ** 0.5)+1):
                dp[i] = min(dp[i-j*j]+1,dp[i])
        return dp[-1]
```

```python
class Solution:
    def numSquares(self, n: int) -> int:
        dp = [float('inf')] * (n + 1)
        dp[0] = 0

        for i in range(1, n + 1):  # 遍历背包
            for j in range(1, int(i ** 0.5) + 1):  # 遍历物品
                # 更新凑成数字 i 所需的最少完全平方数数量
                dp[i] = min(dp[i], dp[i - j * j] + 1)

        return dp[n]
```

第一种写法为什么会错

### 回答

你的状态转移方程完全正确，第一种写法错在 DP 数组的长度、初始化和遍历边界上。

#### 一、两种写法的区别

| 对比项 | 第一种写法 | 第二种写法 |
| --- | --- | --- |
| 数组长度 | n ❌ | n + 1 ✅ |
| 初始化 | dp[1] = 1 ❌ | dp[0] = 0 ✅ |
| 遍历范围 | range(2, n) ❌ | range(1, n + 1) ✅ |
| 返回值 | dp[-1]，实际为 dp[n-1] ❌ | dp[n] ✅ |
| 状态转移 | 正确 | 正确 |

#### 二、为什么必须初始化 dp[0] = 0？

这是你这道题最需要理解的地方。

首先明确 DP 数组的含义。

dp[i] 表示凑成数字 i 所需要的最少完全平方数个数。

那么凑成数字 0，需要几个完全平方数？

显然是 0 个，所以 dp[0] = 0。

假设现在计算 dp[4]，可以选择的完全平方数有 1、4。

```python
dp[4] = min(
    dp[4 - 1] + 1,
    dp[4 - 4] + 1
)
```

代入后：

```python
dp[4] = min(
    dp[3] + 1,
    dp[0] + 1
)
```

看看两种初始化的区别。

| 计算过程 | 第一种写法 | 第二种写法 |
| --- | --- | --- |
| dp[3] + 1 | 4 | 4 |
| dp[0] + 1 | inf | 1 |
| 最终 dp[4] | 4 ❌ | 1 ✅ |

因为你的 dp[0] 一直是无穷大，导致即使遇到完全平方数本身，也无法正确更新为 1。

同理，9、16、25 都会受到影响，后续依赖这些状态的数字也会出错。

#### 三、为什么数组长度要是 n + 1？

假设 n = 12。

你的写法：

```python
dp = [float('inf')] * 12
```

数组下标只有 0 ~ 11。

```text
for i in range(2, 12):
```

也只会计算到 dp[11]。

最终：

```python
return dp[-1]  # 实际返回 dp[11]
```

但题目要求的是 dp[12]，你根本没有计算它。

另外，当 n = 1 时，你的 dp[1] = 1 会直接数组越界。

#### 四、保留你的写法，最小修改

其实你从 2 开始遍历也完全可以，只需要补上正确的初始化和边界。

```python
class Solution:
    def numSquares(self, n: int) -> int:
        dp = [float('inf')] * (n + 1)
        dp[0] = 0
        dp[1] = 1

        for i in range(2, n + 1):
            for j in range(1, int(i ** 0.5) + 1):
                dp[i] = min(dp[i - j * j] + 1, dp[i])

        return dp[-1]
```

这样也是正确的。只是 dp[1] 可以通过 dp[0] 推导出来，所以第二种写法更加简洁。

#### 五、以后做动态规划要养成的习惯

这道题（力扣 279）和力扣 322 零钱兑换本质上是同一类完全背包问题。

对于这类求最少数量的问题，可以记住以下模板。

```python
dp = [float('inf')] * (target + 1)
dp[0] = 0

for i in range(1, target + 1):
    for item in items:
        if i >= item:
            dp[i] = min(dp[i], dp[i - item] + 1)

return dp[target]
```

每次写 DP 之前，先问自己三个问题：

1. dp[i] 代表什么？决定数组的含义和长度。
2. 最基础的状态是什么？决定如何初始化。
3. 最终要求的是哪个状态？决定遍历边界和返回值。

尤其要记住， 只要状态转移方程可能访问 dp[0]，就一定要认真考虑 dp[0] 的实际含义。这是你这次出错的核心。

## 提问 2 · 输入从 1 开始，为什么还需要 dp[0]

截图给出的输入限制是 `1 ≤ n ≤ 10⁴`。

可是题目说n从1开始

### 回答

对，题目确实规定了 1 <= n <= 10⁴，但这里你需要区分两个概念。

- 输入范围：题目传给你的 n 最小是 1。
- DP 状态范围：计算过程中可能用到的状态，由状态转移方程决定。

即使输入的 n 永远不会是 0，计算过程中依然可能产生 0。

##### 举个例子

假设题目输入 n = 9，完全符合题目要求。

你的状态转移方程是：

```python
dp[i] = min(dp[i], dp[i - j*j] + 1)
```

当 i = 9 时：

| j | 选择的平方数 | 剩余数字 | 状态转移 |
| --- | --- | --- | --- |
| 1 | 1 | 8 | dp[8] + 1 |
| 2 | 4 | 5 | dp[5] + 1 |
| 3 | 9 | 0 | dp[0] + 1 |

最后一种情况，选择了 9，剩余 0，意味着已经凑齐了，不需要再选择任何数字。

所以：

```text
dp[0] = 0
dp[9] = dp[0] + 1 = 1
```

##### 那能不能按照你的思路，从 dp[1] 开始？

完全可以！但你需要对完全平方数进行特殊处理。

```python
class Solution:
    def numSquares(self, n: int) -> int:
        dp = [float('inf')] * (n + 1)
        dp[1] = 1

        for i in range(2, n + 1):
            for j in range(1, int(i ** 0.5) + 1):
                if i == j * j:
                    dp[i] = 1
                    break

                dp[i] = min(dp[i], dp[i - j*j] + 1)

        return dp[n]
```

这样就完全不需要使用 dp[0] 了，也能通过这道题。

而初始化 dp[0] = 0 的好处，就是可以省掉这个特殊判断，让所有状态使用同一个转移方程。

##### 以后做动态规划怎么判断？

建议你养成一个习惯， 根据状态转移方程推导初始化条件。

例如本题：

```python
dp[i] = min(dp[i], dp[i - j*j] + 1)
```

思考三个问题：

- i - j*j 最小能取到多少？ → 0
- dp[0] 的实际含义是什么？ → 凑成 0 所需的最少平方数个数。
- 那么 dp[0] 应该等于多少？ → 0

这就是为什么要初始化 dp[0] = 0。

题目的输入下界，不一定等于动态规划的状态下界。这一点在后面的背包问题、零钱兑换、编辑距离中都会遇到。

## 提问 3 · 如何套用完全背包模板

这道题用这个模版怎么做

### 回答

这道 LeetCode 279. 完全平方数可以直接套用之前的完全背包求最小值模板。

#### 1. 回顾模板

```python
dp = [float('inf')] * (target + 1)
dp[0] = 0
for i in range(1, target + 1):  # 遍历背包
    for item in items:         # 遍历物品
        if i >= item:
            dp[i] = min(dp[i], dp[i - item] + 1)
return dp[target]
```

#### 2. 将题目转换为背包问题

假设 n = 13，那么可以选择的完全平方数有 [1, 4, 9]，每个数字可以重复使用。

| 模板中的概念 | 本题对应内容 |
| --- | --- |
| 背包容量 target | n |
| 物品列表 items | [1, 4, 9] |
| 物品重量 item | j * j |
| 物品使用次数 | 无限次（完全背包） |
| dp[i] | 凑成 i 的最少完全平方数个数 |
| 求解目标 | 恰好装满背包的最少物品数量 |

#### 3. 直接套用模板

```python
class Solution:
    def numSquares(self, n: int) -> int:
        # 构造物品列表
        items = [j * j for j in range(1, int(n ** 0.5) + 1)]
        # 初始化
        dp = [float('inf')] * (n + 1)
        dp[0] = 0
        # 遍历背包
        for i in range(1, n + 1):
            # 遍历物品
            for item in items:
                if i >= item:
                    dp[i] = min(dp[i], dp[i - item] + 1)
        return dp[n]
```

你会发现，除了需要自己构造 items，其他部分和模板完全一样。

#### 4. 如何变成你之前的写法？

模板中这部分代码：

```python
for item in items:
    if i >= item:
        dp[i] = min(dp[i], dp[i - item] + 1)
```

因为 `item = j * j`，剩余容量要满足 $j^2 \leq i$。正整数 $j$ 的上限就是 $\lfloor\sqrt{i}\rfloor$。这样可以直接限制 `j` 的遍历范围，省掉 if 判断和提前构造物品列表的过程。

```python
for j in range(1, int(i ** 0.5) + 1):
    dp[i] = min(dp[i], dp[i - j*j] + 1)
```

最终得到：

```python
class Solution:
    def numSquares(self, n: int) -> int:
        dp = [float('inf')] * (n + 1)
        dp[0] = 0

        for i in range(1, n + 1):
            for j in range(1, int(i ** 0.5) + 1):
                dp[i] = min(dp[i], dp[i - j*j] + 1)

        return dp[n]
```

#### 5. 和零钱兑换放在一起记忆

这两道 Hot100 题目建议你一起复习。

| 对比项 | 279. 完全平方数 | 322. 零钱兑换 |
| --- | --- | --- |
| 背包容量 | n | amount |
| 物品 | 自己生成的平方数 | 题目给出的 coins |
| 初始化 | dp[0] = 0 | dp[0] = 0 |
| 其余状态 | inf | inf |
| 状态转移 | dp[i-j*j] + 1 | dp[i-coin] + 1 |
| 是否允许重复 | 是 | 是 |
| 是否一定有解 | 是，因为有 1 | 否，可能返回 -1 |

建议你现阶段先用最原始的模板写，哪怕多写一行 items 也没关系。等你熟悉了背包问题，再去简化代码。这样以后遇到新题，更容易识别出可以套用的模板。

## 提问 4 · 零钱兑换应该用什么判断无解

```python
class Solution:
    def coinChange(self, coins: list[int], amount: int) -> int:
        dp = [float('inf')]*(amount+1)
        dp[0] = 0

        for i in range(1,amount+1,1):
            for j in range(len(coins)):
                if i - coins[j] >= 0 and dp[i - coins[j]] != float('inf'):
                    dp[i] = min(dp[i-coins[j]]+1,dp[i])
        return dp[amount] if dp[amount] == amount else -1
```

这样写为什么会有问题

### 回答

你的动态规划部分完全正确，问题出在最后一行的返回条件。

#### 1. 为什么返回条件错了？

你写的是：

```python
return dp[amount] if dp[amount] == amount else -1
```

这里要区分两个变量的含义。

- dp[amount]：凑成目标金额所需的最少硬币数量。
- amount：目标金额。

举个例子：

```python
coins = [1, 2, 5]
amount = 11
```

最优方案是：

```text
11 = 5 + 5 + 1
```

此时：

```python
dp[11] = 3
amount = 11
```

按照你的返回逻辑：

```python
return 3 if 3 == 11 else -1
```

最终返回了 -1，但正确答案应该是 3。

#### 2. 应该如何判断有没有解？

回到你的初始化：

```python
dp = [float('inf')] * (amount + 1)
dp[0] = 0
```

你初始化为无穷大，就意味着：

- 如果能够凑成这个金额， dp[i] 就会被更新为具体的硬币数量。
- 如果无法凑成这个金额， dp[i] 就会一直保持无穷大。

所以应该写成：

```python
return dp[amount] if dp[amount] != float('inf') else -1
```

#### 3. 你的代码还有一个可以简化的地方

你写的是：

```text
if i - coins[j] >= 0 and dp[i - coins[j]] != float('inf'):
```

其实第二个条件可以省略，因为在 Python 中：

```python
float('inf') + 1 == float('inf')  # True

min(3, float('inf'))  # 3
min(float('inf'), float('inf'))  # inf
```

无穷大不会影响取最小值的结果。

#### 4. 最终代码

保留你的写法：

```python
class Solution:
    def coinChange(self, coins: list[int], amount: int) -> int:
        dp = [float('inf')] * (amount + 1)
        dp[0] = 0

        for i in range(1, amount + 1):
            for j in range(len(coins)):
                if i >= coins[j]:
                    dp[i] = min(dp[i - coins[j]] + 1, dp[i])

        return dp[amount] if dp[amount] != float('inf') else -1
```

更推荐直接遍历硬币：

```python
class Solution:
    def coinChange(self, coins: list[int], amount: int) -> int:
        dp = [float('inf')] * (amount + 1)
        dp[0] = 0

        for i in range(1, amount + 1):
            for coin in coins:
                if i >= coin:
                    dp[i] = min(dp[i], dp[i - coin] + 1)

        return dp[amount] if dp[amount] != float('inf') else -1
```

#### 5. 总结一下你最近两道题的问题

| 题目 | 你的错误 | 核心原因 |
| --- | --- | --- |
| 279. 完全平方数 | 没有初始化 dp[0] | 对初始状态含义理解不够 |
| 322. 零钱兑换 | 判断 dp[amount] == amount | 对最终状态含义理解不够 |

其实你现在已经掌握了完全背包的状态转移方程，接下来需要加强的是 DP 数组的语义理解。

以后写动态规划之前，先明确三个问题：

1. dp[i] 代表什么？
2. 为什么要这样初始化？
3. 如何通过最终状态判断是否有解？

这三个问题想清楚，很多边界错误就能避免。

## 提问 5 · 最长递增子序列的状态转移

```python
class Solution:
    def lengthOfLIS(self, nums: List[int]) -> int:
        if len(nums) <= 1:
            return len(nums)
        dp = [1] * len(nums)
        result = 1
        for i in range(1, len(nums)):
            for j in range(0, i):
                if nums[i] > nums[j]:
                    dp[i] = max(dp[i], dp[j] + 1)
            result = max(result, dp[i]) #取长的子序列
        return result
```

解释一下这个代码，状态方程为什么是dp[i] = max(dp[i], dp[j] + 1)

### 回答

这道题是 LeetCode 300. 最长递增子序列（LIS），属于经典的线性动态规划。这道题最重要的地方是理解 dp[i] 的定义。一旦理解了定义，状态转移方程就很好推导了。

#### 一、确定 dp 数组的含义

dp[i] 表示以 nums[i] 结尾的最长严格递增子序列的长度。

注意，必须以 nums[i] 结尾！假设：

```python
nums = [1, 3, 5, 2, 4]
```

| 下标 i | nums[i] | 以 nums[i] 结尾的最长递增子序列（举例） | dp[i] |
| --- | --- | --- | --- |
| 0 | 1 | [1] | 1 |
| 1 | 3 | [1, 3] | 2 |
| 2 | 5 | [1, 3, 5] | 3 |
| 3 | 2 | [1, 2] | 2 |
| 4 | 4 | [1, 3, 4] | 3 |

最终：

```python
dp = [1, 2, 3, 2, 3]
```

这里重点看 dp[3]，虽然前面已经存在长度为 3 的递增子序列 [1, 3, 5]，但是它无法接上数字 2，所以 dp[3] = 2。

#### 二、为什么状态转移方程是这样？

```python
dp[i] = max(dp[i], dp[j] + 1)
```

我们拆开来看。假设：

```python
nums = [1, 3, 5, 2, 4, 6]
dp   = [1, 2, 3, 2, 3, 1]
```

现在要计算 dp[5]，也就是以数字 6 结尾的最长递增子序列。

##### 第一步：找到可以接在前面的数字

因为要求严格递增，所以需要满足：

```python
nums[i] > nums[j]
```

只要前面的数字比 6 小，就可以把 6 接到以这个数字结尾的递增子序列后面。

##### 第二步：为什么是 dp[j] + 1？

例如：

```python
j = 2
nums[j] = 5
dp[j] = 3
```

此时以 5 结尾的最长递增子序列是：

```python
[1, 3, 5]
```

由于 6 > 5，可以直接把 6 接在后面：

```python
[1, 3, 5, 6]
```

长度自然就变成了：

```text
dp[j] + 1 = 3 + 1 = 4
```

这里的 +1 就是把当前元素 nums[i] 加入子序列。

##### 第三步：为什么还要和 dp[i] 取 max？

因为前面可能有很多个数字都满足条件，我们需要找到其中最长的一个。完整模拟 i = 5 的内层循环：

| j | nums[j] | 满足 6 > nums[j] | dp[j] + 1 | 更新 dp[5] |
| --- | --- | --- | --- | --- |
| 初始 | — | — | — | 1 |
| 0 | 1 | ✅ | 1 + 1 = 2 | max(1, 2) = 2 |
| 1 | 3 | ✅ | 2 + 1 = 3 | max(2, 3) = 3 |
| 2 | 5 | ✅ | 3 + 1 = 4 | max(3, 4) = 4 |
| 3 | 2 | ✅ | 2 + 1 = 3 | max(4, 3) = 4 |
| 4 | 4 | ✅ | 3 + 1 = 4 | max(4, 4) = 4 |

最终：

```python
dp[5] = 4
```

注意看 j = 3 的时候，如果不取 max，直接写：

```python
dp[i] = dp[j] + 1
```

那么之前找到的长度 4 就会被长度 3 覆盖。所以：

```python
dp[i] = max(dp[i], dp[j] + 1)
```

可以理解为：

```text
当前最优解 = max(之前找到的最优解, 当前找到的新方案)
```

将所有可选前驱合并，得到下面的状态转移方程。

$$dp[i] = \max\bigl(\{1\}\cup\{dp[j]+1\mid 0\leq j<i,\; nums[j]<nums[i]\}\bigr)$$

#### 三、为什么初始化全部为 1？

```python
dp = [1] * len(nums)
```

因为每一个数字本身都可以构成一个长度为 1 的递增子序列。例如：

```python
nums = [5, 4, 3, 2, 1]
```

没有任何两个数字能按照原有顺序组成递增序列。但是每个数字都可以单独存在。

```python
dp = [1, 1, 1, 1, 1]
```

答案为 1。这也和你昨天做的零钱兑换初始化有所区别。

| 题目 | 初始化 | 原因 |
| --- | --- | --- |
| 279. 完全平方数 | inf， dp[0] = 0 | 求最小数量 |
| 322. 零钱兑换 | inf， dp[0] = 0 | 求最小数量，可能无解 |
| 300. 最长递增子序列 | 全部为 1 | 每个元素至少能构成长度为 1 的子序列 |

#### 四、为什么最后不能直接返回 dp[-1]？

这也是这道题非常容易出错的地方。例如：

```python
nums = [1, 2, 3, 4, 0]
dp   = [1, 2, 3, 4, 1]
```

最长递增子序列为：

```python
[1, 2, 3, 4]
```

长度为 4。但是：

```python
dp[-1] = 1
```

因为 dp[-1] 表示以数字 0 结尾的最长递增子序列长度。

最长递增子序列可以在任意位置结束。

所以需要：

```python
result = max(result, dp[i])
```

或者直接在最后返回：

```python
return max(dp)
```

#### 五、完整代码逐行注释

```python
class Solution:
    def lengthOfLIS(self, nums: List[int]) -> int:
        if len(nums) <= 1:
            return len(nums)

        # dp[i] 表示以 nums[i] 结尾的最长递增子序列长度
        # 每个元素本身至少可以构成长度为 1 的子序列
        dp = [1] * len(nums)

        # 遍历当前元素
        for i in range(1, len(nums)):

            # 遍历当前元素之前的所有元素
            for j in range(i):

                # 当前元素可以接到 nums[j] 后面
                if nums[i] > nums[j]:

                    # 在所有可以接上的子序列中，选择最长的
                    dp[i] = max(dp[i], dp[j] + 1)

        return max(dp)
```

- 时间复杂度为 $O(n^2)$。
- 空间复杂度为 $O(n)$。

> 整理说明　原回复的注释版代码末尾缺少返回值。这里按前文补上 `return max(dp)`。单独运行带有 `List[int]` 类型注解的示例时，可先写 `from typing import List`。

#### 六、和你之前学的完全背包做对比

其实这两类题目的状态转移逻辑非常相似。

零钱兑换

```python
for i in range(1, amount + 1):
    for coin in coins:
        if i >= coin:
            dp[i] = min(dp[i], dp[i - coin] + 1)
```

最长递增子序列

```python
for i in range(1, len(nums)):
    for j in range(i):
        if nums[i] > nums[j]:
            dp[i] = max(dp[i], dp[j] + 1)
```

| 对比项 | 零钱兑换 | 最长递增子序列 |
| --- | --- | --- |
| 外层循环 | 当前金额 | 当前结尾位置 |
| 内层循环 | 枚举可选择的硬币 | 枚举可连接的前驱位置 |
| 转移条件 | i >= coin | nums[i] > nums[j] |
| 上一个状态 | dp[i-coin] | dp[j] |
| +1 的含义 | 多使用一枚硬币 | 多加入一个元素 |
| 优化方向 | min | max |
| 返回结果 | dp[amount]，无解返回 -1 | max(dp) |

你可以把这类动态规划的思考过程归纳成一句话：

当前状态可以从哪些历史状态转移过来？转移的代价或收益是多少？在所有合法方案中取最优值。

以后遇到新的动态规划题，先尝试回答这三个问题，再去写状态转移方程。

## 提问 6 · 子序列需要连续吗

选中的序列是 `[1, 3, 4]`。

不需要连续吗？

### 回答

不需要连续，但必须保持原有的相对顺序。

这是力扣中「子序列」和「子数组」的核心区别。假设：

```python
nums = [1, 3, 5, 2, 4]
```

| 选取结果 | 是否是递增子序列 | 是否是连续递增子数组 |
| --- | --- | --- |
| [1, 3, 5] | ✅ | ✅ |
| [1, 3, 4] | ✅ | ❌ |
| [1, 2, 4] | ✅ | ❌ |
| [1, 4, 5] | ❌ 顺序改变 | ❌ |

[1, 3, 4] 可以通过跳过 5 和 2 得到，所以是合法的递增子序列。

##### 这也解释了为什么需要两层循环

300. 最长递增子序列（允许不连续）

需要遍历前面所有可能的位置。

```python
for i in range(1, len(nums)):
    for j in range(i):
        if nums[i] > nums[j]:
            dp[i] = max(dp[i], dp[j] + 1)
```

674. 最长连续递增序列（必须连续）

只需要比较前一个位置。

```python
for i in range(1, len(nums)):
    if nums[i] > nums[i - 1]:
        dp[i] = dp[i - 1] + 1
```

##### 记住这个区别

| 名词 | 是否要求连续 | 是否保持原有顺序 |
| --- | --- | --- |
| 子序列（Subsequence） | 否 | 是 |
| 子数组（Subarray） | 是 | 是 |
| 子串（Substring） | 是 | 是 |

以后审题时看到子序列这三个字，就要想到可以跳过中间的元素。

## 提问 7 · 多开一格什么时候会出问题

`dp = [1]*(len(nums)+1)` 这样为什么会是错的

### 回答

其实 dp = [1] * (len(nums) + 1)

在这道题中不一定会错，只是多开了一个没有使用的空间。

关键在于你的 dp[i] 是如何定义的。

#### 1. 两种初始化方式的区别

假设：

```python
nums = [1, 3, 5, 2, 4]
```

使用第一种：

```python
dp = [1] * len(nums)
```

使用第二种：

```python
dp = [1] * (len(nums) + 1)
```

执行完状态转移后：

| 下标 | 0 | 1 | 2 | 3 | 4 | 5 |
| --- | --- | --- | --- | --- | --- | --- |
| nums | 1 | 3 | 5 | 2 | 4 | — |
| 第一种 dp | 1 | 2 | 3 | 2 | 3 | — |
| 第二种 dp | 1 | 2 | 3 | 2 | 3 | 1 |

如果你最后使用：

```python
return max(dp)
```

对于这个非空输入，两种写法都能得到正确答案 3。但是如果你的循环写成：

```text
for i in range(1, len(nums) + 1):
```

那么访问 nums[i] 时就会数组越界，因为 nums[5] 不存在。

#### 2. 为什么之前的完全平方数和零钱兑换需要 +1？

这里是你目前需要重点区分的地方。

##### 279. 完全平方数

```python
dp = [float('inf')] * (n + 1)
```

dp[i] 表示凑成数字 i 的最少完全平方数数量。假设 n = 5，需要计算：

```python
dp[0], dp[1], dp[2], dp[3], dp[4], dp[5]
```

一共 6 个状态，所以需要 n + 1。

##### 322. 零钱兑换

```python
dp = [float('inf')] * (amount + 1)
```

dp[i] 表示凑成金额 i 的最少硬币数量。同样需要包含金额 0 到 amount，所以需要 amount + 1。

##### 300. 最长递增子序列

```python
dp = [1] * len(nums)
```

dp[i] 表示以 nums[i] 结尾的最长递增子序列长度。每个元素对应一个状态。

```python
nums = [1, 3, 5, 2, 4]
dp   = [1, 2, 3, 2, 3]
```

一共 5 个元素，所以只需要 5 个状态。

#### 3. 以后怎么判断要不要 +1？

| 题目 | dp[i] 的含义 | 下标范围 | 数组长度 |
| --- | --- | --- | --- |
| 完全平方数 | 凑成数字 i | 0 ~ n | n + 1 |
| 零钱兑换 | 凑成金额 i | 0 ~ amount | amount + 1 |
| 爬楼梯 | 到达第 i 阶 | 0 ~ n | n + 1 |
| 最长递增子序列 | 以 nums[i] 结尾 | 0 ~ n-1 | n |
| 最大子数组和 | 以 nums[i] 结尾 | 0 ~ n-1 | n |

记住一个判断方法：先确定 `dp[i]` 的含义，再确定最大需要访问的下标。

- 如果 i 代表目标数值，通常需要 n + 1。
- 如果 i 代表原数组下标，通常需要 n。
- 如果 i 代表前 i 个元素，包含空序列，通常需要 n + 1。

不要机械地记忆动态规划初始化要不要 +1，根据状态定义推导即可。
