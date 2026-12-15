# Agent 学习计划与力扣刷题

[Agent 工程日报](daily/) · [项目对话](conversations/) · [八周手册](docs/DataAgent-8周实战手册.md) · [Hot 100 题单](leetcode/Hot100-90min.md)

从两个问数问题开始。支付金额少了 40%，怎么区分真实下降和数据没到齐？工程师换一个会话问“昨天那批现在怎么样了”，应该沿用哪些信息，重新查哪些数？

| 想做的事 | 入口 | 可以核对的结果 |
| --- | --- | --- |
| 跟踪 Agent Harness 和开源项目 | [按月份查看日报](daily/) | 每期保留日期、原始来源、热度口径和一个动手实验 |
| 验证问数结果 | [DataAgent-Lab](labs/DataAgent-Lab/) · [下载 ZIP](labs/DataAgent-Lab.zip) | 重放缺数、补数和迟到事件，找出数值相同但业务日期错误的 Q09 |
| 给 Agent 加跨会话记忆 | [TestLog-Memory](labs/TestLog-Memory/) · [下载 ZIP](labs/TestLog-Memory.zip) | 用 16 组案例区分初测、最近一次有效测试和按次数统计，检查歧义与权限变化 |
| 安排每天 90 分钟练习 | [20 天与 25 天版](leetcode/Hot100-90min.md) · [十二月交互题单](leetcode/Hot100-December.html) | 按已做题目生成新题和复习任务，导出个人进度 |
| 回看动态规划错题 | [279、322、300 的 7 次问答](conversations/06-dynamic-programming.md) | 从状态定义推导数组长度、初始化和返回条件 |
| 比较岗位要求 | [上海与杭州的 80 条岗位记录](research/BOSS-Agent-SH-HZ-20261212.html) · [JSON](research/BOSS-Agent-SH-HZ-20261212.json) · [初版](research/BOSS直聘-Agent岗位要求-20261212.html) | 比对岗位卡片、正文、技能与采集日期。样本采于 2026-12-12 |

## 从一条失败用例开始

在仓库根目录执行以下命令。两套实验只使用 Python 3.9 及以上版本的标准库与 SQLite 3.25 及以上版本，样本均为模拟数据。

```bash
cd labs/DataAgent-Lab
python3 replay.py
python3 evaluate.py
python3 windows.py
python3 -m unittest -v

cd ../TestLog-Memory
python3 demo.py
python3 -m unittest -v
```

第一套实验保留了一道故意答错的追问。两天的金额碰巧相同，检查金额会放过错误，核对日期和快照才能发现它。第二套实验可以从 M02 开始，观察临时切换口径会不会覆盖下次会话的默认设置。模拟评测的分数只描述这批用例。

## 如何阅读

- [学习路线的几次调整](docs/roadmap.md)梳理了从十个月方向探索，到八周问数实验和十一周项目安排的变化。
- [对话目录](conversations/)按主题保留前后判断、具体追问和纠正。先读 [Data Agent 工程实践](conversations/03-data-agent.md)，再读[跨会话记忆](conversations/05-memory-and-review.md)。
- HTML 文件在 GitHub 文件页选择 **Download raw file**，保存后用浏览器打开。刷题记录保存在本机浏览器里，换设备前可导出，个人进度不会随日报上传。
- [日报目录](daily/)按北京时间分月，文件名使用 `YYYY-MM-DD.md`。只有技术日报按日更新，其余材料为阶段性归档。
