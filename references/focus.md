# 从原问题出发，回到原问题验收

## 生成前，保留最小上下文
先根据用户请求写下主问题、读者、要保护的人或利益、具体伤害、决策者能改变的一个条件、证据边界和输出规格。跨轮修正保留原问题，记录用户指出的偏移。把旧成图、已否定的类比与正例分开。没有要求跨领域时优先看同领域证据，按需读专项案例。不要从已画好的图倒推验收条件。

## 抽象后，必须回到原领域
先写一个脱离案例仍成立的命题，再用原领域的主体和行为讲一遍。逐项连接“谁决定 → 对谁做什么 → 谁承担后果 → 什么条件下应拦截”。区别用途正当性、权限实际执行与多个结果组合后的残余风险。不能从其中一项推出其他项。
类比可用于产生假说。除非用户要求类比，否则移除类比后，标题、主视觉、结论和控制手段仍要能独立回答原问。若最醒目的数字属于另一行业，丢弃构图重选，不用页脚补救。

## 分开生成、审查和修订
1. 草图先验。只看标题和最大几何关系，写下陌生读者会认为这张图在解决的问题。对比原问题，若对象、风险或干预手段被替换，退回建模。
2. 反例验收。在原情境内找一例“已授权仍危险”和一例“风险低仍无权”。其他领域选择能区分其核心概念的反例。至少给出一项能观测的失败条件，说明假设和局限。
3. 成图复审。遮住页脚，再遮住公司名。应分别能读出控制原则和具体的危害路径。若只剩空泛口号，修图而非加长图注。审查时不要依赖作者解释。
4. 需要重复测试时，基于原问预写一份临时 JSON，结构参考 examples/safety-focus.json。用 python3 scripts/check_focus.py <spec.json> <diagram.svg> 排查显著词项漂移。结果仅用于召回复核，不能证明语义、视觉主次或事实可靠。不要把词硬塞进图中来过检。修订后复查语义、证据和渲染；无法完成则指出剩余缺陷。

## 安全案例回归
运行 python3 -B examples/test_focus.py。预算图对采购问题有用，对本次隐私问题属于主题偏移。棱镜图呈现了分流，但没有说明组合泄露。safety.svg 是本例正样本。测试只覆盖这三个已知文件及以下数学条件，不能代表跨模型泛化。

已知同一问题的十人组和少一人的九人组、成员差异明确、精确等权均值且不加噪。若均值分别为 7 和 7，第十人得分为 70−63=7。单份结果均容许该人取 0 至 10 的每个整数，两份合并只余一个值。发布前检查同一接收方可汇集的历史结果，必要时拒绝第二份。模糊统计、成员未知等条件会改变确定性。此例为推演，不能归因于特定厂商。

依据：[Google](https://github.com/google-antigravity/antigravity-cli/issues/2476#issuecomment-7629585354) · [OpenAI 事件报道](https://www.axios.com/2027/01/01/anthropics-data-tracking-scandal-claude) · [Anthropic](https://support.claude.com/en/articles/19350237-chat-titles-and-location-data-erroneously-shared-with-our-fraud-prevention-provider)。
方法参考：[上下文工程](https://www.anthropic.com/research/effective-context-engineering-for-ai-agents) · [智能体执行与验证](https://www.anthropic.com/engineering/effective-harnesses-for-long-running-agents)。
