# 力扣 Hot 100 每天 90 分钟的 Python 刷题计划

每天 90 分钟，先按 **20 天版** 练三天。每天下笔写两道，再用三道变式练习识别思路。需要更多独立编码时间，就切换到 **25 天版**。两版都覆盖[力扣热题 100](https://leetcode.cn/studyplan/top-100-liked/)的全部题目，任选一版。

**首轮标准**　手写题从空白编辑器开始写 Python，运行样例并尝试提交。变式题至少写下关键循环或递推式，手推一个例子。单独记录仍需提示的题号。只看懂题解的题留在待重写清单。

| 环节 | 20 天版 | 25 天版 | 做法 |
| --- | --- | --- | --- |
| 回忆 | 10 分钟 | 10 分钟 | 重写昨天最卡的一题。第一天练字典、集合和排序 |
| 手写 | 2 × 22 分钟 | 2 × 25 分钟 | 先想 5 分钟，卡住就看一句提示。仍不懂再看一份题解，合上重写 |
| 变式 | 3 × 10 分钟 | 2 × 12 分钟 | 说出和基础题的区别，写关键步骤，手推边界用例 |
| 复述 | 6 分钟 | 6 分钟 | 关掉题解，讲思路与复杂度，选出明天要重写的一题 |

**如何调整**　如果连续两天都无法独立重写昨天任一道手写题，改用 25 天版，从第一道没练过的题开始，跳过已独立通过的题。表中题目都可点击，提示集中放在最后，按题号升序查找。

# 20 天快速过题

## 第 1 到 5 天

| 天数与专题 | 手写两题 | 练习变式 |
|---|---|---|
| 1 · 哈希表与集合 | [1 两数之和](https://leetcode.cn/problems/two-sum/)、[49 字母异位词分组](https://leetcode.cn/problems/group-anagrams/) | [169 多数元素](https://leetcode.cn/problems/majority-element/)、[128 最长连续序列](https://leetcode.cn/problems/longest-consecutive-sequence/)、[136 只出现一次的数字](https://leetcode.cn/problems/single-number/) |
| 2 · 双指针与分区 | [11 盛最多水的容器](https://leetcode.cn/problems/container-with-most-water/)、[15 三数之和](https://leetcode.cn/problems/3sum/description/) | [283 移动零](https://leetcode.cn/problems/move-zeroes/)、[75 颜色分类](https://leetcode.cn/problems/sort-colors/)、[42 接雨水](https://leetcode.cn/problems/trapping-rain-water/) |
| 3 · 滑动窗口 | [3 无重复字符的最长子串](https://leetcode.cn/problems/longest-substring-without-repeating-characters/description/)、[438 找到字符串中所有字母异位词](https://leetcode.cn/problems/find-all-anagrams-in-a-string/) | [76 最小覆盖子串](https://leetcode.cn/problems/minimum-window-substring/)、[763 划分字母区间](https://leetcode.cn/problems/partition-labels/)、[239 滑动窗口最大值](https://leetcode.cn/problems/sliding-window-maximum/) |
| 4 · 前缀与子数组 | [560 和为 K 的子数组](https://leetcode.cn/problems/subarray-sum-equals-k/)、[238 除了自身以外数组的乘积](https://leetcode.cn/problems/product-of-array-except-self/) | [41 缺失的第一个正数](https://leetcode.cn/problems/first-missing-positive/)、[53 最大子数组和](https://leetcode.cn/problems/maximum-subarray/)、[152 乘积最大子数组](https://leetcode.cn/problems/maximum-product-subarray/) |
| 5 · 贪心与区间 | [56 合并区间](https://leetcode.cn/problems/merge-intervals/)、[55 跳跃游戏](https://leetcode.cn/problems/jump-game/) | [45 跳跃游戏 II](https://leetcode.cn/problems/jump-game-ii/)、[121 买卖股票的最佳时机](https://leetcode.cn/problems/best-time-to-buy-and-sell-stock/)、[189 轮转数组](https://leetcode.cn/problems/rotate-array/) |

## 第 6 到 10 天

| 天数与专题 | 手写两题 | 练习变式 |
|---|---|---|
| 6 · 矩阵 | [54 螺旋矩阵](https://leetcode.cn/problems/spiral-matrix/)、[48 旋转图像](https://leetcode.cn/problems/rotate-image/) | [73 矩阵置零](https://leetcode.cn/problems/set-matrix-zeroes/)、[240 搜索二维矩阵 II](https://leetcode.cn/problems/search-a-2d-matrix-ii/)、[74 搜索二维矩阵](https://leetcode.cn/problems/search-a-2d-matrix/) |
| 7 · 链表基础 | [206 反转链表](https://leetcode.cn/problems/reverse-linked-list/)、[21 合并两个有序链表](https://leetcode.cn/problems/merge-two-sorted-lists/) | [160 相交链表](https://leetcode.cn/problems/intersection-of-two-linked-lists/)、[234 回文链表](https://leetcode.cn/problems/palindrome-linked-list/)、[2 两数相加](https://leetcode.cn/problems/add-two-numbers/) |
| 8 · 快慢指针 | [19 删除链表的倒数第 N 个结点](https://leetcode.cn/problems/remove-nth-node-from-end-of-list/)、[142 环形链表 II](https://leetcode.cn/problems/linked-list-cycle-ii/) | [141 环形链表](https://leetcode.cn/problems/linked-list-cycle/)、[287 寻找重复数](https://leetcode.cn/problems/find-the-duplicate-number/)、[24 两两交换链表中的节点](https://leetcode.cn/problems/swap-nodes-in-pairs/) |
| 9 · 复杂链表与缓存 | [138 随机链表的复制](https://leetcode.cn/problems/copy-list-with-random-pointer/)、[146 LRU 缓存](https://leetcode.cn/problems/lru-cache/) | [25 K 个一组翻转链表](https://leetcode.cn/problems/reverse-nodes-in-k-group/)、[148 排序链表](https://leetcode.cn/problems/sort-list/)、[23 合并 K 个升序链表](https://leetcode.cn/problems/merge-k-sorted-lists/) |
| 10 · 树的递归 | [94 二叉树的中序遍历](https://leetcode.cn/problems/binary-tree-inorder-traversal/)、[104 二叉树的最大深度](https://leetcode.cn/problems/maximum-depth-of-binary-tree/) | [226 翻转二叉树](https://leetcode.cn/problems/invert-binary-tree/)、[101 对称二叉树](https://leetcode.cn/problems/symmetric-tree/)、[114 二叉树展开为链表](https://leetcode.cn/problems/flatten-binary-tree-to-linked-list/) |

## 第 11 到 15 天

| 天数与专题 | 手写两题 | 练习变式 |
|---|---|---|
| 11 · 层序与图遍历 | [102 二叉树的层序遍历](https://leetcode.cn/problems/binary-tree-level-order-traversal/description/)、[200 岛屿数量](https://leetcode.cn/problems/number-of-islands/) | [199 二叉树的右视图](https://leetcode.cn/problems/binary-tree-right-side-view/)、[994 腐烂的橘子](https://leetcode.cn/problems/rotting-oranges/)、[207 课程表](https://leetcode.cn/problems/course-schedule/) |
| 12 · 搜索树与构造 | [98 验证二叉搜索树](https://leetcode.cn/problems/validate-binary-search-tree/)、[105 从前序与中序遍历序列构造二叉树](https://leetcode.cn/problems/construct-binary-tree-from-preorder-and-inorder-traversal/) | [230 二叉搜索树中第 K 小的元素](https://leetcode.cn/problems/kth-smallest-element-in-a-bst/)、[108 将有序数组转换为二叉搜索树](https://leetcode.cn/problems/convert-sorted-array-to-binary-search-tree/)、[208 实现 Trie (前缀树)](https://leetcode.cn/problems/implement-trie-prefix-tree/) |
| 13 · 树上路径与搜索 | [543 二叉树的直径](https://leetcode.cn/problems/diameter-of-binary-tree/)、[236 二叉树的最近公共祖先](https://leetcode.cn/problems/lowest-common-ancestor-of-a-binary-tree/) | [437 路径总和 III](https://leetcode.cn/problems/path-sum-iii/)、[124 二叉树中的最大路径和](https://leetcode.cn/problems/binary-tree-maximum-path-sum/)、[79 单词搜索](https://leetcode.cn/problems/word-search/) |
| 14 · 回溯 | [78 子集](https://leetcode.cn/problems/subsets/)、[46 全排列](https://leetcode.cn/problems/permutations/) | [17 电话号码的字母组合](https://leetcode.cn/problems/letter-combinations-of-a-phone-number/)、[22 括号生成](https://leetcode.cn/problems/generate-parentheses/)、[39 组合总和](https://leetcode.cn/problems/combination-sum/) |
| 15 · 二分查找 | [35 搜索插入位置](https://leetcode.cn/problems/search-insert-position/)、[34 在排序数组中查找元素的第一个和最后一个位置](https://leetcode.cn/problems/find-first-and-last-position-of-element-in-sorted-array/) | [33 搜索旋转排序数组](https://leetcode.cn/problems/search-in-rotated-sorted-array/)、[153 寻找旋转排序数组中的最小值](https://leetcode.cn/problems/find-minimum-in-rotated-sorted-array/)、[4 寻找两个正序数组的中位数](https://leetcode.cn/problems/median-of-two-sorted-arrays/) |

## 第 16 到 20 天

| 天数与专题 | 手写两题 | 练习变式 |
|---|---|---|
| 16 · 栈与单调栈 | [20 有效的括号](https://leetcode.cn/problems/valid-parentheses/description/)、[739 每日温度](https://leetcode.cn/problems/daily-temperatures/) | [394 字符串解码](https://leetcode.cn/problems/decode-string/)、[155 最小栈](https://leetcode.cn/problems/min-stack/)、[84 柱状图中最大的矩形](https://leetcode.cn/problems/largest-rectangle-in-histogram/) |
| 17 · 堆与排列 | [215 数组中的第K个最大元素](https://leetcode.cn/problems/kth-largest-element-in-an-array/)、[347 前 K 个高频元素](https://leetcode.cn/problems/top-k-frequent-elements/) | [295 数据流的中位数](https://leetcode.cn/problems/find-median-from-data-stream/)、[31 下一个排列](https://leetcode.cn/problems/next-permutation/)、[51 N 皇后](https://leetcode.cn/problems/n-queens/) |
| 18 · 一维动态规划 | [70 爬楼梯](https://leetcode.cn/problems/climbing-stairs/)、[198 打家劫舍](https://leetcode.cn/problems/house-robber/) | [118 杨辉三角](https://leetcode.cn/problems/pascals-triangle/)、[32 最长有效括号](https://leetcode.cn/problems/longest-valid-parentheses/)、[300 最长递增子序列](https://leetcode.cn/problems/longest-increasing-subsequence/) |
| 19 · 背包与拆分 | [322 零钱兑换](https://leetcode.cn/problems/coin-change/)、[416 分割等和子集](https://leetcode.cn/problems/partition-equal-subset-sum/) | [279 完全平方数](https://leetcode.cn/problems/perfect-squares/)、[139 单词拆分](https://leetcode.cn/problems/word-break/)、[131 分割回文串](https://leetcode.cn/problems/palindrome-partitioning/) |
| 20 · 二维动态规划 | [62 不同路径](https://leetcode.cn/problems/unique-paths/)、[1143 最长公共子序列](https://leetcode.cn/problems/longest-common-subsequence/) | [64 最小路径和](https://leetcode.cn/problems/minimum-path-sum/)、[72 编辑距离](https://leetcode.cn/problems/edit-distance/)、[5 最长回文子串](https://leetcode.cn/problems/longest-palindromic-substring/) |

# 25 天多练手写

## 第 1 到 5 天

| 天数与专题 | 手写两题 | 练习变式 |
|---|---|---|
| 1 · 哈希表与集合 | [1 两数之和](https://leetcode.cn/problems/two-sum/)、[49 字母异位词分组](https://leetcode.cn/problems/group-anagrams/) | [169 多数元素](https://leetcode.cn/problems/majority-element/)、[128 最长连续序列](https://leetcode.cn/problems/longest-consecutive-sequence/) |
| 2 · 双指针与分区 | [11 盛最多水的容器](https://leetcode.cn/problems/container-with-most-water/)、[15 三数之和](https://leetcode.cn/problems/3sum/description/) | [283 移动零](https://leetcode.cn/problems/move-zeroes/)、[75 颜色分类](https://leetcode.cn/problems/sort-colors/) |
| 3 · 滑动窗口 | [3 无重复字符的最长子串](https://leetcode.cn/problems/longest-substring-without-repeating-characters/description/)、[438 找到字符串中所有字母异位词](https://leetcode.cn/problems/find-all-anagrams-in-a-string/) | [76 最小覆盖子串](https://leetcode.cn/problems/minimum-window-substring/)、[763 划分字母区间](https://leetcode.cn/problems/partition-labels/) |
| 4 · 前缀与数组技巧 | [560 和为 K 的子数组](https://leetcode.cn/problems/subarray-sum-equals-k/)、[238 除了自身以外数组的乘积](https://leetcode.cn/problems/product-of-array-except-self/) | [41 缺失的第一个正数](https://leetcode.cn/problems/first-missing-positive/)、[136 只出现一次的数字](https://leetcode.cn/problems/single-number/) |
| 5 · 区间与贪心 | [56 合并区间](https://leetcode.cn/problems/merge-intervals/)、[55 跳跃游戏](https://leetcode.cn/problems/jump-game/) | [45 跳跃游戏 II](https://leetcode.cn/problems/jump-game-ii/)、[121 买卖股票的最佳时机](https://leetcode.cn/problems/best-time-to-buy-and-sell-stock/) |

## 第 6 到 10 天

| 天数与专题 | 手写两题 | 练习变式 |
|---|---|---|
| 6 · 矩阵操作 | [54 螺旋矩阵](https://leetcode.cn/problems/spiral-matrix/)、[48 旋转图像](https://leetcode.cn/problems/rotate-image/) | [73 矩阵置零](https://leetcode.cn/problems/set-matrix-zeroes/)、[240 搜索二维矩阵 II](https://leetcode.cn/problems/search-a-2d-matrix-ii/) |
| 7 · 链表基础 | [206 反转链表](https://leetcode.cn/problems/reverse-linked-list/)、[21 合并两个有序链表](https://leetcode.cn/problems/merge-two-sorted-lists/) | [160 相交链表](https://leetcode.cn/problems/intersection-of-two-linked-lists/)、[234 回文链表](https://leetcode.cn/problems/palindrome-linked-list/) |
| 8 · 快慢指针 | [19 删除链表的倒数第 N 个结点](https://leetcode.cn/problems/remove-nth-node-from-end-of-list/)、[142 环形链表 II](https://leetcode.cn/problems/linked-list-cycle-ii/) | [141 环形链表](https://leetcode.cn/problems/linked-list-cycle/)、[287 寻找重复数](https://leetcode.cn/problems/find-the-duplicate-number/) |
| 9 · 链表重连 | [2 两数相加](https://leetcode.cn/problems/add-two-numbers/)、[24 两两交换链表中的节点](https://leetcode.cn/problems/swap-nodes-in-pairs/) | [25 K 个一组翻转链表](https://leetcode.cn/problems/reverse-nodes-in-k-group/)、[148 排序链表](https://leetcode.cn/problems/sort-list/) |
| 10 · 数据结构设计 | [138 随机链表的复制](https://leetcode.cn/problems/copy-list-with-random-pointer/)、[146 LRU 缓存](https://leetcode.cn/problems/lru-cache/) | [155 最小栈](https://leetcode.cn/problems/min-stack/)、[208 实现 Trie (前缀树)](https://leetcode.cn/problems/implement-trie-prefix-tree/) |

## 第 11 到 15 天

| 天数与专题 | 手写两题 | 练习变式 |
|---|---|---|
| 11 · 树的递归 | [94 二叉树的中序遍历](https://leetcode.cn/problems/binary-tree-inorder-traversal/)、[104 二叉树的最大深度](https://leetcode.cn/problems/maximum-depth-of-binary-tree/) | [226 翻转二叉树](https://leetcode.cn/problems/invert-binary-tree/)、[101 对称二叉树](https://leetcode.cn/problems/symmetric-tree/) |
| 12 · 广度优先搜索 | [102 二叉树的层序遍历](https://leetcode.cn/problems/binary-tree-level-order-traversal/description/)、[200 岛屿数量](https://leetcode.cn/problems/number-of-islands/) | [199 二叉树的右视图](https://leetcode.cn/problems/binary-tree-right-side-view/)、[994 腐烂的橘子](https://leetcode.cn/problems/rotting-oranges/) |
| 13 · 二叉搜索树与构造 | [98 验证二叉搜索树](https://leetcode.cn/problems/validate-binary-search-tree/)、[105 从前序与中序遍历序列构造二叉树](https://leetcode.cn/problems/construct-binary-tree-from-preorder-and-inorder-traversal/) | [230 二叉搜索树中第 K 小的元素](https://leetcode.cn/problems/kth-smallest-element-in-a-bst/)、[108 将有序数组转换为二叉搜索树](https://leetcode.cn/problems/convert-sorted-array-to-binary-search-tree/) |
| 14 · 树上路径 | [543 二叉树的直径](https://leetcode.cn/problems/diameter-of-binary-tree/)、[236 二叉树的最近公共祖先](https://leetcode.cn/problems/lowest-common-ancestor-of-a-binary-tree/) | [437 路径总和 III](https://leetcode.cn/problems/path-sum-iii/)、[124 二叉树中的最大路径和](https://leetcode.cn/problems/binary-tree-maximum-path-sum/) |
| 15 · 回溯入门 | [78 子集](https://leetcode.cn/problems/subsets/)、[46 全排列](https://leetcode.cn/problems/permutations/) | [17 电话号码的字母组合](https://leetcode.cn/problems/letter-combinations-of-a-phone-number/)、[22 括号生成](https://leetcode.cn/problems/generate-parentheses/) |

## 第 16 到 20 天

| 天数与专题 | 手写两题 | 练习变式 |
|---|---|---|
| 16 · 回溯与剪枝 | [39 组合总和](https://leetcode.cn/problems/combination-sum/)、[79 单词搜索](https://leetcode.cn/problems/word-search/) | [131 分割回文串](https://leetcode.cn/problems/palindrome-partitioning/)、[51 N 皇后](https://leetcode.cn/problems/n-queens/) |
| 17 · 栈与遍历顺序 | [20 有效的括号](https://leetcode.cn/problems/valid-parentheses/description/)、[207 课程表](https://leetcode.cn/problems/course-schedule/) | [394 字符串解码](https://leetcode.cn/problems/decode-string/)、[114 二叉树展开为链表](https://leetcode.cn/problems/flatten-binary-tree-to-linked-list/) |
| 18 · 二分边界 | [35 搜索插入位置](https://leetcode.cn/problems/search-insert-position/)、[34 在排序数组中查找元素的第一个和最后一个位置](https://leetcode.cn/problems/find-first-and-last-position-of-element-in-sorted-array/) | [74 搜索二维矩阵](https://leetcode.cn/problems/search-a-2d-matrix/)、[4 寻找两个正序数组的中位数](https://leetcode.cn/problems/median-of-two-sorted-arrays/) |
| 19 · 旋转与有序区间 | [33 搜索旋转排序数组](https://leetcode.cn/problems/search-in-rotated-sorted-array/)、[153 寻找旋转排序数组中的最小值](https://leetcode.cn/problems/find-minimum-in-rotated-sorted-array/) | [189 轮转数组](https://leetcode.cn/problems/rotate-array/)、[31 下一个排列](https://leetcode.cn/problems/next-permutation/) |
| 20 · 单调栈与队列 | [739 每日温度](https://leetcode.cn/problems/daily-temperatures/)、[239 滑动窗口最大值](https://leetcode.cn/problems/sliding-window-maximum/) | [42 接雨水](https://leetcode.cn/problems/trapping-rain-water/)、[84 柱状图中最大的矩形](https://leetcode.cn/problems/largest-rectangle-in-histogram/) |

## 第 21 到 25 天

| 天数与专题 | 手写两题 | 练习变式 |
|---|---|---|
| 21 · 堆与前 K 项 | [215 数组中的第K个最大元素](https://leetcode.cn/problems/kth-largest-element-in-an-array/)、[347 前 K 个高频元素](https://leetcode.cn/problems/top-k-frequent-elements/) | [23 合并 K 个升序链表](https://leetcode.cn/problems/merge-k-sorted-lists/)、[295 数据流的中位数](https://leetcode.cn/problems/find-median-from-data-stream/) |
| 22 · 一维动态规划 | [70 爬楼梯](https://leetcode.cn/problems/climbing-stairs/)、[198 打家劫舍](https://leetcode.cn/problems/house-robber/) | [118 杨辉三角](https://leetcode.cn/problems/pascals-triangle/)、[32 最长有效括号](https://leetcode.cn/problems/longest-valid-parentheses/) |
| 23 · 序列与子数组 | [53 最大子数组和](https://leetcode.cn/problems/maximum-subarray/)、[300 最长递增子序列](https://leetcode.cn/problems/longest-increasing-subsequence/) | [152 乘积最大子数组](https://leetcode.cn/problems/maximum-product-subarray/)、[5 最长回文子串](https://leetcode.cn/problems/longest-palindromic-substring/) |
| 24 · 背包与拆分 | [322 零钱兑换](https://leetcode.cn/problems/coin-change/)、[416 分割等和子集](https://leetcode.cn/problems/partition-equal-subset-sum/) | [279 完全平方数](https://leetcode.cn/problems/perfect-squares/)、[139 单词拆分](https://leetcode.cn/problems/word-break/) |
| 25 · 二维动态规划 | [62 不同路径](https://leetcode.cn/problems/unique-paths/)、[1143 最长公共子序列](https://leetcode.cn/problems/longest-common-subsequence/) | [64 最小路径和](https://leetcode.cn/problems/minimum-path-sum/)、[72 编辑距离](https://leetcode.cn/problems/edit-distance/) |

# 卡住时再看的 100 条提示

用题号定位。先写出自己卡在哪一步，再读这一句。手写题做完后，用一个会让错误解法失败的例子检查代码。

## 题号 1 到 35

| 题目 | 一句话提示 |
| --- | --- |
| 1 两数之和 | 先找 target - x，再把 x 的下标存进字典。 |
| 2 两数相加 | 低位先加，循环条件要包含最后的进位。 |
| 3 无重复字符的最长子串 | 窗口内保留唯一字符，重复时左端只能向右移。 |
| 4 寻找两个正序数组的中位数 | 在较短数组上二分切分点，保证两侧数量及跨区大小关系。 |
| 5 最长回文子串 | 分别以一个字符和两个字符之间为中心向两边扩展。 |
| 11 盛最多水的容器 | 短板决定面积上限，移动较短的那一端。 |
| 15 三数之和 | 排序并固定一个数，剩下两数左右夹逼，命中后跳过重复值。 |
| 17 电话号码的字母组合 | 递归深度对应数字位置，在该数字映射的字母里选一个。 |
| 19 删除链表的倒数第 N 个结点 | 哨兵前出发，让两指针保持 n 个位置的间距，慢指针停在待删节点之前。 |
| 20 有效的括号 | 左括号入栈，右括号出现时检查栈顶，记得处理空栈。 |
| 21 合并两个有序链表 | 引入哨兵节点，尾指针每次接上较小节点。 |
| 22 括号生成 | 左括号还没用满才可加左括号，右括号数必须小于已有左括号数才能加右括号。 |
| 23 合并 K 个升序链表 | 每条链只放当前头节点进堆，值相等时用序号打破平局。 |
| 24 两两交换链表中的节点 | 先保留一对节点的前驱和后继，再修改连接。 |
| 25 K 个一组翻转链表 | 翻转前探测是否够 k 个节点，记住下一组的开头。 |
| 31 下一个排列 | 从右找第一个能变大的位置，换上刚好更大的数，再反转后缀。 |
| 32 最长有效括号 | 以当前位置为结尾，遇到右括号时跨过前一个有效段寻找配对。 |
| 33 搜索旋转排序数组 | 每次明确哪半边有序，再判断目标是否落在该范围。 |
| 34 在排序数组中查找元素的第一个和最后一个位置 | 分别找首个大于等于目标值和首个严格大于目标值的位置。 |
| 35 搜索插入位置 | 用左闭右开区间寻找第一个大于等于目标值的位置。 |

## 题号 39 到 76

| 题目 | 一句话提示 |
| --- | --- |
| 39 组合总和 | 递归参数包含起点和剩余目标，允许复用时下一层仍从当前下标开始。 |
| 41 缺失的第一个正数 | 把 1 到 n 的数放回下标 x-1，交换前检查重复值。 |
| 42 接雨水 | 维护左右两端的最高挡板，从确定水位的较低一边推进。 |
| 45 跳跃游戏 II | 一跳能覆盖一层，到本层末端才增加跳数。 |
| 46 全排列 | 每层从没有用过的元素中选一个，回退时恢复标记。 |
| 48 旋转图像 | 顺时针旋转可以拆成主对角线转置和每行反转。 |
| 49 字母异位词分组 | 把排序后的字符串作为分组键，值是一组原字符串。 |
| 51 N 皇后 | 每行放一个皇后，用列号、行列差和行列和判冲突。 |
| 53 最大子数组和 | 定义必须以当前位置结束的最大和，决定接上前一段或重新开始。 |
| 54 螺旋矩阵 | 维护上下左右四条边界，沿每条边走完就收缩。 |
| 55 跳跃游戏 | 遍历可达下标，维护从这些位置能跳到的最远点。 |
| 56 合并区间 | 按起点排序，用当前最右端判断是否重叠。 |
| 62 不同路径 | 第一行和第一列只有一种到达方式，其余位置累加上方与左方。 |
| 64 最小路径和 | 从上方和左方两个代价里选较小值，再加当前格子的值。 |
| 70 爬楼梯 | 最后一步有两种来源，先写清走到第一级、第二级的方法数。 |
| 72 编辑距离 | 写出空串边界，末字符不同时比较插入、删除、替换的代价。 |
| 73 矩阵置零 | 第一行和第一列充当标记区，先记下它们原本是否有零。 |
| 74 搜索二维矩阵 | 按一维有序数组二分，整除和取余还原行列。 |
| 75 颜色分类 | 维护 0、1、未处理、2 四段。换入右侧元素后先重新检查。 |
| 76 最小覆盖子串 | 先扩到满足所有字符频次，再缩到刚好失去覆盖。 |

## 题号 78 到 141

| 题目 | 一句话提示 |
| --- | --- |
| 78 子集 | 每到一个节点先保存路径副本，下一次从更大的下标选。 |
| 79 单词搜索 | 沿四个方向找下一字符，返回前恢复访问标记。 |
| 84 柱状图中最大的矩形 | 单调栈弹出一根柱子时，确定以它为高度的左右边界。 |
| 94 二叉树的中序遍历 | 到空节点就返回，考察根节点在左右递归之间的访问时机。 |
| 98 验证二叉搜索树 | 向左右子树传严格的取值上下界，避免只比较父子节点。 |
| 101 对称二叉树 | 用成对节点做递归参数，外侧对外侧、内侧对内侧。 |
| 102 二叉树的层序遍历 | 队列逐层处理，每层开始时固定本层节点数。 |
| 104 二叉树的最大深度 | 空树深度为零，其余取左右深度较大值再加一。 |
| 105 从前序与中序遍历序列构造二叉树 | 前序确定根，中序确定左右范围，用索引表找到分割点。 |
| 108 将有序数组转换为二叉搜索树 | 选择有序区间的中点作根，递归构造左右部分。 |
| 114 二叉树展开为链表 | 按根、左、右收集节点后重连，或用反向先序递归维护下一个节点。 |
| 118 杨辉三角 | 每行两端填一，中间从上一行相邻两个位置相加。 |
| 121 买卖股票的最佳时机 | 遍历时记下历史最低买价，计算今天卖出的利润。 |
| 124 二叉树中的最大路径和 | 向上只能延伸一支，更新全局答案时可接左右两支，注意全负数。 |
| 128 最长连续序列 | 把数组放入集合，只从前一个数不存在的位置向右数。 |
| 131 分割回文串 | 枚举下一刀的切点，只有当前片段为回文才能继续。 |
| 136 只出现一次的数字 | 相同数异或会相消，观察 0 与任意数的异或。 |
| 138 随机链表的复制 | 第一遍建立原节点到副本的映射，第二遍再连两种指针。 |
| 139 单词拆分 | 记录前 i 个字符是否可切分，枚举最后一个合法单词的起点。 |
| 141 环形链表 | 快指针走两步，慢指针走一步，先检查快指针能否继续。 |

## 题号 142 到 236

| 题目 | 一句话提示 |
| --- | --- |
| 142 环形链表 II | 相遇后让一个指针回到头部，两者同速走到入口。 |
| 146 LRU 缓存 | 用字典定位节点，用双向链表维护新旧顺序，练习摘除和插入。 |
| 148 排序链表 | 快慢指针切断链表，递归排序后合并有序链。 |
| 152 乘积最大子数组 | 负数会让最大最小值交换角色，同时维护前一步的两个极值。 |
| 153 寻找旋转排序数组中的最小值 | 比较中点和右端点，最小值所在的半区要保留可能的中点。 |
| 155 最小栈 | 每次入栈时一同存下到当前为止的最小值。 |
| 160 相交链表 | 两指针走完自己的链后换到另一条链，比较节点身份。 |
| 169 多数元素 | 先用 Counter 统计次数，再尝试用一个候选人和票数。 |
| 189 轮转数组 | 先把 k 对长度取余，反转全段后再分别反转两段。 |
| 198 打家劫舍 | 当前房子可以跳过，也可以取它并加上前两间的最优值。 |
| 199 二叉树的右视图 | 从左向右层序遍历，取每层的最后一个节点。 |
| 200 岛屿数量 | 遇到未访问陆地就计数，并标记整个连通区域。 |
| 206 反转链表 | 在反转指针之前保存下一个节点，画三节点链表验证。 |
| 207 课程表 | 从入度为零的课程出发，移除边后检查能否处理完全部节点。 |
| 208 实现 Trie (前缀树) | 每个节点用字典保存下一个字符，额外区分单词结尾。 |
| 215 数组中的第K个最大元素 | 保留大小为 k 的小根堆，堆顶就是所求值。 |
| 226 翻转二叉树 | 交换左右孩子，再分别处理两棵子树。 |
| 230 二叉搜索树中第 K 小的元素 | 中序遍历二叉搜索树，访问到第 k 个节点即可。 |
| 234 回文链表 | 找中点，反转后半段，再从两端同时比较。 |
| 236 二叉树的最近公共祖先 | 左右递归各找到一个目标时，当前节点是分叉点。 |

## 题号 238 到 1143

| 题目 | 一句话提示 |
| --- | --- |
| 238 除了自身以外数组的乘积 | 先写当前位置左边的乘积，再从右往左乘上右侧积。 |
| 239 滑动窗口最大值 | 双端队列存下标，过期的从队首删，更小的从队尾删。 |
| 240 搜索二维矩阵 II | 从右上角出发，每次比较排除一行或一列。 |
| 279 完全平方数 | 把不超过 n 的平方数看作可重复使用的硬币面值。 |
| 283 移动零 | 慢指针指向下一个非零元素应写入的位置。 |
| 287 寻找重复数 | 把下标到数值看成下一跳，将重复值对应到环的入口。 |
| 295 数据流的中位数 | 用两个堆分别维护较小和较大的一半，大小最多差一。 |
| 300 最长递增子序列 | 先写以当前元素结尾的最长长度，再研究二分维护各长度的最小末尾。 |
| 322 零钱兑换 | 设凑成金额 0 需要 0 枚硬币，其余从可达的较小金额转移。 |
| 347 前 K 个高频元素 | 先数频次，再按频次维护大小为 k 的堆。 |
| 394 字符串解码 | 遇到左括号压入已有字符串和倍数，右括号出现时还原上一层。 |
| 416 分割等和子集 | 先检查总和奇偶，再倒序更新容量，避免同一元素重复使用。 |
| 437 路径总和 III | 统计当前根路径的前缀和，离开节点时撤销计数。 |
| 438 找到字符串中所有字母异位词 | 窗口长度固定为目标串长度，维护进出字符的频次。 |
| 543 二叉树的直径 | 向父节点返回单侧高度，同时用左右高度之和更新最长路径。 |
| 560 和为 K 的子数组 | 前缀和为 s 时，累加过去出现过的 s-k 的次数。先放入空前缀。 |
| 739 每日温度 | 栈保存仍在等更高温度的下标，弹出时计算距离。 |
| 763 划分字母区间 | 一路更新当前段内字符最靠右的位置，到边界再切段。 |
| 994 腐烂的橘子 | 把所有初始腐烂的橘子一起放入队列，每扩一层过一分钟。 |
| 1143 最长公共子序列 | 双串前缀末字符相同就延长左上角的答案，否则取上方、左方较大值。 |

# 明天重写什么

记录格式可用「题号、卡点、下一次先写哪行」。例如「1 两数之和，先存后查可能用到自己。明天先写查找补数，再存本轮下标，用 [3, 3] 和目标 6 测试」。

**给 AI 的提示词**　我用 Python 练这题。先别给代码，只问我一个能暴露思路漏洞的问题。如果我写错了，给我一个能复现错误的最小输入，让我自己修改。
