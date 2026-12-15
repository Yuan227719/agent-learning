# 岗位调研与 AI 产品数据

2026-12-12 · [返回对话目录](README.md)

从上海、杭州的岗位样本讨论多模态数据处理和 Agent 日志建模。[两地岗位对照](../research/BOSS-Agent-SH-HZ-20261212.html) · [结构化样本](../research/BOSS-Agent-SH-HZ-20261212.json)

## 提问 1

搜集一下boss直聘上关于agent，data agent，数据agent岗位要求。以及设置一个定时器每日推送agent harness相关进展，主要是比较重大的进展，以及每日搜集一下github上比较热门的跟agent相关的仓库。

## 提问 2

我之前有分享过给你爬boss直聘的仓库，你现在还能查到吗

### 回答

目前没能确认你之前发的那个仓库。我搜了能检索的对话、文件和已连接的 GitHub 仓库，都没找到匹配项，完整历史列表也没能加载。如果你记得仓库名的一部分、作者或链接，发任意一项就能帮我缩小范围。我会继续用 BOSS 直聘公开页面整理岗位。

## 提问 3

（原对话中的私人分享链接已省略。）

## 提问 4

[eatmoreduck/boss-zhipin-scraper](https://github.com/eatmoreduck/boss-zhipin-scraper)，可以用这个工具爬取boss jd吗

### 回答

可以，而且这个仓库非常适合我们之前的岗位调研需求。

我已经检查了 [boss-zhipin-scraper](https://github.com/eatmoreduck/boss-zhipin-scraper) v2.4 的源码，并用历史岗位样本做过离线解析验证。

##### 1. 能抓取哪些数据？

| 字段 | 支持情况 |
| --- | --- |
| 职位名称、公司、城市 | ✅ |
| 薪资、工作年限、学历 | ✅ |
| 完整 JD 正文 | ✅ |
| 岗位职责、任职要求 | ✅ 包含在 JD 中 |
| 技能标签 | ✅ |
| 招聘者活跃状态 | ✅ |
| 原始招聘链接 | ✅ |
| JSON、CSV 导出 | ✅ |
| 增量抓取、去重 | ✅ |

工具支持 Chrome 和 Edge，需要有效的 BOSS 登录状态。遇到登录限制会停止抓取。 [github.com](https://github.com/eatmoreduck/boss-zhipin-scraper)

##### 2. 建议这次扩大采集范围

结合你之前的数仓开发背景（Spark、Iceberg、SQL、DolphinScheduler），我建议重点覆盖以下方向。

| 方向 | 搜索关键词 |
| --- | --- |
| 数据智能体 | Data Agent、DataAgent、数据智能体 |
| 智能分析 | ChatBI、Text2SQL、智能问数 |
| Agent 工程 | AI Agent、Agent 开发工程师 |
| Agent 基础设施 | Agent Harness、Agent Infra |
| AI 数据工程 | AI 数据工程师、AI Data Engineer |
| 上下文与记忆 | Context Engineering、Agent Memory |

##### 3. 抓取后可以做的分析

- 各项技术栈的真实需求频率及占比。
- 不同工作年限对应的薪资分布。
- 大厂和创业公司的技术要求差异。
- Data Agent 与普通 Agent 岗位的能力差异。
- 你现有技术栈与目标岗位之间的能力缺口。
- 根据真实 JD 反推学习路线和项目优先级。

目前已经确认工具具备 JD 抓取能力，但尚未进行本次在线抓取，当前登录状态也需要验证。实际采集还需遵守平台使用规则。

## 提问 5

（确认继续采集，已隐去登录信息。）

## 提问 6

另外现在向我返回一下今日抓取到的Agent Harness 与 GitHub 热门项目日报

### 回答

我会先把今天的日报发给你，再继续处理招聘数据。定时任务明早才首次运行，今天这份我会现在核对。

> 记录　这次请求中断。后续的招聘调研结果见提问 8，可核实的日报见[历史归档](../daily/)。

## 提问 7

继续

## 提问 8

杭州的也搜下

### 回答

杭州的也搜完了。这次逐条读取了 BOSS 直聘完整职位详情， 共收集 80 条 JD，杭州和上海各 40 条，全部保留了职位原文和招聘直链。

#### 一、完整岗位数据

- [BOSS-Agent-SH-HZ-20261212.html](../research/BOSS-Agent-SH-HZ-20261212.html)　可交互筛选、查看完整 JD、导出 CSV。

- [BOSS-Agent-SH-HZ-20261212.json](../research/BOSS-Agent-SH-HZ-20261212.json)　原始职位描述及结构化分析数据。

| 岗位方向 | 沪杭合计 |
| --- | --- |
| 数据治理 Agent | 7 |
| Data Agent / 智能问数 | 12 |
| 数仓与 AI 数据工程 | 16 |
| Agent Harness 与评测 | 18 |
| Agent 应用开发 | 19 |
| 数据产品与质量管理 | 8 |
| 合计 | 80 |

#### 二、杭州最值得你关注的岗位

结合你目前的 Iceberg、Spark、SQL、DolphinScheduler 技术栈，我建议优先研究以下岗位。

| 公司 | 岗位 | 月薪 | 卡片经验 |
| --- | --- | --- | --- |
| [小红书](https://www.zhipin.com/job_detail/3d556f4ca76465030nFz2Nu5EFJQ.html) | DataAgent 数据治理 | 30–60K·16薪 | 1–3年 |
| [动势科技](https://www.zhipin.com/job_detail/1673e0b8c9aa1a5f0n170t-8EFdQ.html) | AI 数据开发治理架构师 | 20–40K·15薪 | 3–5年 |
| [阿里巴巴](https://www.zhipin.com/job_detail/b0925cc4500a144d0n1_39-1FVJR.html) | 企业 AI 事业部 Agent 研发 | 25–40K·16薪 | 经验不限 |
| [某人工智能公司](https://www.zhipin.com/job_detail/c180e261d675020d0n162tq1EVpY.html) | 数据平台研发 | 35–60K·16薪 | 3–5年 |
| [滴滴](https://www.zhipin.com/job_detail/eca6a8a26f293ec40n163t65GVJV.html) | Data Agent 资深研发 | 25–45K·15薪 | 5–10年 |
| [乐刻运动](https://www.zhipin.com/job_detail/163fc528b6bf84460n1629S5FlVU.html) | LLM 应用工程师（Data Agent） | 35–45K·14薪 | 5–10年 |
| [阿里云](https://www.zhipin.com/job_detail/0c81def2ac4da4150nx42961E1BQ.html) | Hologres Agent | 50–70K·15薪 | 3–5年 |
| [腾讯](https://www.zhipin.com/job_detail/e92f384a6d239faa0nJ409u-GVBQ.html) | Agent Harness 工程师 | 50–80K·15薪 | 3–5年 |

特别注意，阿里企业 AI 岗正文要求至少 2 年相关工程经验，Hologres 岗正文要求至少 5 年相关开发经验。职位卡片与正文存在差异，我已在表格中标注。

#### 三、真实 JD 反映出的技能需求

排除实习、限定应届、两条信息存疑的职位，并合并高度相似的正文后，得到 62 组社招 JD。其中数据治理与智能问数方向共 14 组。

| 技能 | 提及岗位数 | 占比 |
| --- | --- | --- |
| RAG | 13/14 | 93% |
| Python | 11/14 | 79% |
| SQL | 10/14 | 71% |
| 数据治理 | 10/14 | 71% |
| 智能问数 | 9/14 | 64% |
| 工作流与调度编排 | 8/14 | 57% |
| 指标与语义层 | 8/14 | 57% |
| 工具调用与 MCP | 8/14 | 57% |
| 上下文与记忆 | 7/14 | 50% |
| LangGraph | 4/14 | 29% |

统计包含职责、任职要求和加分项，仅代表本次采集样本。

#### 四、对你转型方向的建议

看完这批真实 JD，我建议你按照以下顺序准备。

| 优先级 | 学习方向 | 建议时间占比 |
| --- | --- | --- |
| P0 | Python 工程化、FastAPI、异步编程 | 25% |
| P0 | Data Agent、Text-to-SQL、语义层 | 25% |
| P0 | RAG、Embedding、混合检索与重排 | 20% |
| P1 | Agent Harness、MCP、LangGraph | 15% |
| P1 | Agent 评测、可观测性、异常恢复 | 10% |
| P2 | 模型微调与训练基础 | 5% |

我最推荐你以小红书数据治理方向和阿里企业 AI 事业部的 JD 作为学习目标。前者能够充分复用你现有的数仓经验，后者则代表进一步转向 Data Agent 核心研发所需的能力。

本次采用浏览器逐页采集的方式。80 条职位正文均已成功保存。

[BOSS-Agent-SH-HZ-20261212.html](../research/BOSS-Agent-SH-HZ-20261212.html)

[BOSS-Agent-SH-HZ-20261212.json](../research/BOSS-Agent-SH-HZ-20261212.json)

## 提问 9

对于非结构化数据的要求呢？未来感觉数据开发也会走向多模态的数据开发，ai产品本身也会产生很多数据

### 回答

我认为这个方向非常值得你重点关注。未来数据开发很可能会分化出一条新的职业路线——AI Data Engineering（AI 数据工程），同时负责多模态数据生产、AI 产品数据分析和模型迭代的数据闭环。

尤其对你这种已经有 Iceberg、Spark、SQL、DolphinScheduler 经验的数仓工程师，这条路线和你现有的技术积累衔接得很好。

我重新分析了之前上海、杭州的 80 条 BOSS 直聘 JD，并额外搜索了多模态、非结构化数据、AI 数据工程相关岗位。

#### 一、BOSS 直聘上已经出现了哪些岗位？

之前采集的岗位中，去重后的 62 组社招 JD 里，有 11 组明确提及多模态或全模态，3 组明确提及非结构化数据。部分岗位只涉及模型调用。由于之前主要搜索 Agent 关键词，实际的数据工程岗位覆盖还不够全面。

这次补充搜索后，以下岗位尤其值得你关注。

| 公司 | 城市 | 岗位 | 薪资 | 核心工作 |
| --- | --- | --- | --- | --- |
| 钉钉 | 杭州 | [AI 数据工程](https://m.zhipin.com/job_detail/29d6a9794491c9880nJ_3du8GFVR.html) | 30–50K·16薪 | 多模态清洗、数据合成、数据飞轮、湖仓、Data Agent |
| 阿里云 | 杭州 | [AI Data 工程师](https://m.zhipin.com/job_detail/5b7b975ee4181e960nF82dq7FVZU.html) | 28–55K·16薪 | 文本、图片、音视频、Agent 行为数据、训练数据生产 |
| 源诚科技 | 杭州 | [AI 数据开发](https://m.zhipin.com/job_detail/4ec0cf5929f094620nJy2d--FFdY.html) | 20–30K | PDF、OCR、表格解析、信息抽取、质量评估 |
| B站 | 上海 | [多模态数据研发](https://m.zhipin.com/job_detail/1b75985bb68b36450nJz29y4GVRS.html) | 40–70K·15薪 | 多模态训练数据、Spark/Ray、PyTorch、数据加载优化 |
| 智元机器人 | 上海 | [大数据研发工程师](https://www.zhipin.com/job_detail/69c36f58e04151e30nJz2N-7GVRQ.html) | 25–50K | 机器人多模态湖仓、数据血缘、向量检索、数据去重 |
| 阶跃星辰 | 上海 | [数据平台研发（数仓）](https://www.zhipin.com/job_detail/7610356806ec51c20nx909W1FlZU.html) | 30–60K·16薪 | 数仓、产品数据回流、SFT 数据、评测数据 |
| 滴滴 | 杭州 | [Data Agent 资深研发](https://www.zhipin.com/job_detail/eca6a8a26f293ec40n163t65GVJV.html) | 25–45K·15薪 | Agent Trace、效果评测、自动回归、成本分析 |

前四条是本次新增搜索并核对的岗位，后三条来自之前的采集结果。薪资为招聘页面标注。 [m.zhipin.com](https://m.zhipin.com/zhaopin/f0255efc6d9a00780nV_09i-GQ~~/)

我尤其推荐你仔细看看钉钉、阶跃星辰和智元机器人这三个岗位。它们分别对应了 AI 应用公司、大模型公司和具身智能公司的数据工程需求。

#### 二、未来数据开发的五个方向

结合这些 JD，我会把 AI 时代的数据开发划分为五个方向。

| 方向 | 处理的数据 | 核心能力 | 与你当前经验的匹配度 |
| --- | --- | --- | --- |
| AI 产品数据工程 | 对话、行为、调用、反馈、消费 | 数仓、实时计算、指标体系 | ★★★★★ |
| AI 数据基础设施 | 多模态文件、元数据、数据集 | 湖仓、分布式计算、存储 | ★★★★★ |
| 非结构化数据工程 | PDF、网页、图片、音视频 | 解析、清洗、抽取、检索 | ★★★★ |
| 大模型训练数据工程 | 预训练、SFT、偏好、合成数据 | 数据清洗、去重、标注、质量评估 | ★★★ |
| 具身智能数据工程 | 视频、点云、轨迹、传感器 | 时序对齐、数据检索、训练数据生产 | ★★★ |

匹配度是我基于你目前技术栈的判断，代表转型难度。

#### 三、非结构化数据开发具体要求什么？

这部分是你未来需要重点补充的能力。

##### 1. 不同模态的数据处理

| 数据类型 | 需要掌握的处理能力 | 推荐技术 |
| --- | --- | --- |
| 文本 | 清洗、语言识别、去重、质量评分 | Python、Regex、MinHash |
| PDF、Word | OCR、版面分析、表格提取、阅读顺序 | MinerU、Docling、PaddleOCR |
| 图片 | 分辨率、模糊检测、去重、特征提取 | Pillow、OpenCV、CLIP |
| 视频 | 解码、抽帧、场景切分、视频去重 | FFmpeg、PyAV、OpenCV |
| 音频 | 语音识别、静音检测、音频切分 | Whisper、VAD、FFmpeg |
| 点云 | 空间变换、过滤、采样 | Open3D |
| 机器人数据 | 动作、状态、视频时间戳对齐 | LeRobot、ROS 2 |
| 多模态数据 | 图文匹配、音视频对齐、语义检索 | Embedding、向量数据库 |

##### 2. 数据质量的定义也会发生变化

这可能是传统数仓和 AI 数据工程之间最大的区别之一。

| 传统数据质量 | AI 数据质量 |
| --- | --- |
| 主键是否重复 | 两段视频的语义是否重复 |
| 字段是否为空 | 图片是否模糊、损坏 |
| 数据量是否异常 | 样本分布是否均衡 |
| 数据是否及时 | 数据是否包含足够的新知识 |
| 字段是否符合规则 | 图片和描述是否匹配 |
| 上下游数据是否一致 | 标签是否正确、训练集是否泄漏 |
| SQL 结果是否正确 | 数据对模型效果是否有实际提升 |

例如 NVIDIA 的 NeMo Curator 已经提供了视频切分、过滤、特征提取、去重、描述生成等数据处理流程。 [docs.nvidia.com](https://docs.nvidia.com/nemo/curator/curate-video/process-data)

这本质上仍然是你熟悉的数据生产流程，只是处理对象和质量标准发生了变化。

##### 3. 数据存储方式的变化

未来你可以重点掌握下面这种架构。

> **图意整理**　对象存储保留原始文件，湖仓记录元数据、切片和数据版本。向量索引服务于语义检索，查询时回到原始证据。

例如，一段视频本身保存在对象存储，Iceberg 中保存对应的元数据。

| 字段 | 含义 |
| --- | --- |
| video_id | 视频唯一标识 |
| file_uri | 原始文件地址 |
| duration | 视频时长 |
| resolution | 分辨率 |
| scene_type | 场景分类 |
| caption | AI 生成的视频描述 |
| quality_score | 质量评分 |
| embedding_id | 向量索引标识 |
| duplicate_group | 重复数据分组 |
| dataset_version | 数据集版本 |
| processing_version | 加工流程版本 |

你现在积累的 Iceberg 分区设计、小文件治理、增量处理、数据血缘和任务调度经验，依然有很强的应用价值。

智元机器人的 JD 甚至直接将 Iceberg、Spark、Compaction、增量读写列入了专项能力要求，而且明确只需要具备其中一个方向的完整项目经验。

[BOSS-Agent-SH-HZ-20261212.json](../research/BOSS-Agent-SH-HZ-20261212.json)

#### 四、你提到的另一个方向，我认为同样重要——AI 产品自身产生的数据

这是我觉得你非常值得押注的方向。

假设你进入一家类似 ChatGPT、千问、豆包、Cursor 的 AI 产品公司，每天会产生大量数据。

| 数据类别 | 具体数据 | 可以解决的问题 |
| --- | --- | --- |
| 用户行为数据 | 提问、追问、复制、重新生成 | 用户是否满意 |
| 模型调用数据 | 模型版本、Token、延迟、费用 | 推理成本如何优化 |
| Agent 执行数据 | 工具调用、执行步骤、重试 | Agent 为什么失败 |
| 多模态输入数据 | 图片、文件、音频、视频 | 用户主要使用哪些能力 |
| 检索数据 | 查询、召回文档、排序、引用 | RAG 效果如何 |
| 用户反馈数据 | 点赞、点踩、投诉、人工修改 | 哪些回答需要改进 |
| 评测数据 | 正确率、任务完成率、幻觉率 | 新版本有没有退化 |
| 训练回流数据 | 审核后的优质回答、失败案例、偏好对 | 如何持续优化模型 |

其中既有非结构化数据，也有半结构化的 JSON 事件和高度结构化的指标数据。

##### 一个 AI 产品数仓应该怎么设计？

如果让我设计，我会考虑以下事实表。

| 表名 | 数据内容 |
| --- | --- |
| dwd_user_message | 用户消息明细 |
| dwd_model_inference | 模型推理调用明细 |
| dwd_agent_trace | Agent 任务执行记录 |
| dwd_agent_tool_call | 工具调用明细 |
| dwd_rag_retrieval | 检索召回明细 |
| dwd_multimodal_asset | 多模态资源明细 |
| dwd_user_feedback | 用户反馈明细 |
| dwd_model_evaluation | 模型评测结果 |
| dws_agent_task_quality | Agent 任务质量汇总 |
| dws_model_cost | 模型成本汇总 |
| ads_training_dataset | 经审核的训练数据集 |

这套数仓最终能回答很多传统互联网数仓不会涉及的问题。

- 为什么模型升级后，用户重新生成回答的比例上升了？
- Agent 调用工具成功率达到 99%，为什么任务完成率只有 70%？
- 哪些 PDF 文件最容易导致模型解析错误？
- 每完成一次有效任务需要消耗多少推理成本？
- 哪些失败案例值得进入下一轮模型评测？
- 哪些人工修改记录可以形成高质量训练样本？

这里尤其需要注意用户数据授权、脱敏、访问控制和训练集与评测集隔离。

#### 五、AI 数据工程的核心价值——数据飞轮

这也是钉钉、阿里云、阶跃星辰相关 JD 中非常值得关注的内容。

> **图意整理**　将用户任务、失败和反馈关联起来。复核后的样本进入评测集，改动后对比同题结果，再观察新版本的线上反馈。

例如，一个 Agent 在识别发票时，把金额 1,200 元识别成了 12,000 元。

数据工程师需要能够通过数据链路追溯到：

- 原始文件及对应页码。
- OCR 解析结果。
- 使用的模型及版本。
- Agent 的执行过程和工具调用。
- 用户最终修改的金额。
- 经过审核后的正确答案。

然后将这类错误沉淀为评测案例，后续每次升级模型或解析流程时自动回归测试。

LangSmith 的官方评测体系也支持将线上发现的问题转化为离线评测数据。 [docs.langchain.com](https://docs.langchain.com/langsmith/evaluation-types)

这就把你之前关注的 Agent Harness、数据仓库、多模态数据工程、模型评测串联起来了。

#### 六、结合你的背景，我建议调整学习路线

假如你现在还有之前提到的 10 个月准备时间，我会这样分配。

| 时间 | 学习方向 | 重点内容 | 投入占比 |
| --- | --- | --- | --- |
| 第 1–2 月 | Python 工程能力 | 面向对象、并发、异步、测试、FastAPI、PyArrow | 20% |
| 第 3–4 月 | 非结构化数据处理 | PDF、OCR、图像、音视频、Embedding、去重 | 20% |
| 第 5–6 月 | AI 数据基础设施 | Ray Data、对象存储、Iceberg、Lance、分布式处理 | 20% |
| 第 7 月 | 训练数据工程 | PyTorch Dataset、DataLoader、数据集版本、SFT | 10% |
| 第 8–9 月 | AI 产品数据与评测 | Trace、数据回流、评测集、成本分析、Agent Harness | 20% |
| 第 10 月 | 项目完善与面试 | 性能测试、架构设计、项目复盘 | 10% |

##### 推荐重点研究的开源项目

| 项目 | 学习价值 | 优先级 |
| --- | --- | --- |
| [Ray Data](https://docs.ray.io/en/latest/data/data.html) | 分布式 AI 数据处理 | P0 |
| [Data-Juicer](https://github.com/modelscope/data-juicer) | 大模型训练数据清洗与多模态处理 | P0 |
| [MinerU](https://github.com/opendatalab/MinerU) | PDF 与复杂文档解析 | P0 |
| [Lance](https://github.com/lance-format/lance) | 面向 AI 的多模态数据格式 | P0 |
| [Langfuse](https://github.com/langfuse/langfuse) | LLM 可观测性、Trace、评测 | P0 |
| [NeMo Curator](https://github.com/NVIDIA-NeMo/Curator) | 大规模训练数据生产 | P1 |
| [LeRobot](https://github.com/huggingface/lerobot) | 机器人数据格式与训练 | P1 |
| [OpenTelemetry](https://opentelemetry.io/) | AI 产品链路数据采集 | P1 |
| [PyTorch](https://pytorch.org/tutorials/) | 训练数据加载与模型基础 | P1 |
| [Docling](https://github.com/docling-project/docling) | 非结构化文档转换 | P1 |

#### 七、我建议你做的两个核心项目

##### 项目一：多模态数据湖仓平台

面向机器人、智驾、大模型公司的数据工程岗位。

使用 MinIO + Iceberg + Spark + Ray + Python + LanceDB + DolphinScheduler。

实现以下功能。

- 图片、视频、文档的批量接入。
- 视频抽帧、场景切分、图片质量检测。
- 文件级去重和语义级去重。
- 自动生成描述、标签和向量。
- 多模态元数据湖仓。
- 自然语言检索数据。
- 数据集版本管理及导出。
- PyTorch 训练数据加载。
- 数据处理吞吐量和成本分析。

如果想重点进入机器人行业，可以使用 LeRobot 公开数据集。其数据格式将视频、动作、状态、时间戳和元数据组织起来，非常适合练习多模态数据管理。 [huggingface.co](https://huggingface.co/docs/lerobot/v0.4.4/lerobot-dataset-v3)

##### 项目二：AI 产品数据仓库与 Agent 数据闭环平台

面向钉钉、阶跃星辰、阿里云、字节等 AI 产品公司。

使用 FastAPI + Langfuse + Kafka + Spark + Iceberg + ClickHouse。

实现以下功能。

- Agent 全链路数据采集。
- 多轮对话数仓建模。
- Token 用量与推理成本分析。
- 工具调用成功率分析。
- 任务完成率与业务正确率评测。
- Bad Case 自动发现与分类。
- 人工反馈和修正记录管理。
- 训练集与评测集构建。
- 模型版本间的效果对比。

这两个项目可以进一步打通，形成一套完整的 AI 数据工程作品。

#### 八、以后在 BOSS 上应该搜哪些关键词？

之前只搜索 Agent、Data Agent，会遗漏大量适合你的岗位。建议扩大搜索范围。

| 优先级 | 搜索关键词 |
| --- | --- |
| 第一梯队 | AI数据工程师、AI数据开发、大模型数据工程师、AI数据平台 |
| 第一梯队 | 多模态数据研发、非结构化数据开发、训练数据工程师 |
| 第一梯队 | 数据闭环、数据飞轮、数据回流、大模型数仓 |
| 第二梯队 | 具身智能数据平台、机器人数据引擎、自动驾驶数据闭环 |
| 第二梯队 | AI Infra 数据平台、训练数据平台、数据集管理 |
| 第二梯队 | Agent 评测、LLM Observability、AI数据质量 |
| 第三梯队 | Data Agent、ChatBI、Text2SQL、RAG 数据工程 |

我的职业建议是，将你的目标定位为 AI 数据工程师，主攻多模态数据基础设施和 AI 产品数据闭环，同时具备 Agent 开发能力。

你已经掌握的数据湖仓技术是一个很好的基础。未来十个月最值得补齐的是 Python 工程化、非结构化数据处理、训练数据生产和 Agent 数据评测。

从目前核对的招聘需求来看，这条路线既能保留你过去的数仓经验，也能让你进入大模型、AI 应用、智驾和机器人行业。
