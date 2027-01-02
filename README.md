# SVG Diagram Architect 2.1 · 中文图示架构师

将流程、商业案例、技术争议和数据转为可编辑 SVG。支持快速绘图、专业图解与本质图解。2.0 保留原版企业拓扑示例，增加开放问题、机制对照、反例检验与浏览器文字边界检查。

![发送前核验与人工干预对照](examples/inquiry.svg)

[开放问题与方案试验](references/trial.md) · [订单排名反转](examples/orders.svg) · [决策临界点](examples/threshold.svg) · [审批分支](examples/refund.svg) · [原版四页企业拓扑](examples/enterprise-ai-topology-showcase.html)

## 安装与使用

```sh
git clone https://github.com/Atange2023/svg-diagram-architect.git ~/.codex/skills/svg-diagram-architect
```

已用 Git 安装的用户可在干净的仓库内执行 git pull --ff-only。重新打开会话后试用以下提示。

> 用 $svg-diagram-architect 绘制一张 16:9 本质图，比较 AI 人工叫停与发送前核验。呈现员工风险、试点代价、适用边界和可验证的问题。

可独立使用，或先用 [Essence Lens](https://github.com/Atange2023/essence-lens) 分析。两个技能通过对话上下文交接。优先参考 inquiry.svg；accountability.svg、mandate.svg 等保留作不同立场下的回归对照，不能视为真实事故推演结果。

## 验证

在仓库根目录用 Python 3.10+ 运行以下检查。它们覆盖给定案例的文字结构与数学条件，不评价真实产品或跨模型胜率。

```sh
python3 -B examples/test_focus.py
python3 -B examples/test_public.py
python3 -B examples/test_inquiry.py
```

可选预览需要 Node、Playwright 与 Chromium。在具备这些依赖的环境运行 `node scripts/inspect.cjs examples/inquiry.svg preview.png`。仅用于可信静态 SVG。文字矩形检测不能代替连线、语义和视觉复审。

[完整技能指令](SKILL.md) · MIT

2.1 新增[从判断到构图](references/visual-argument.md)与[三方交换示例](examples/exchange.svg)。运行 `python3 -B examples/test_exchange.py` 验证示例设定。

## 经典解读示例 · 七处征心

把逐次问答和贯穿各答的隐含判断分开画。仅当答案重新指向提问所依赖的能力时使用回路，标明回指关系，避免把解释画成时间顺序。参见[七处征心](examples/mind.svg)。

试问「七答之后，阿难为什么又以能推求者为心？」请区别卷一的问答与自己的解读。参阅[憨山德清《楞严经通议》卷一](https://zh.wikisource.org/zh-hant/楞嚴經通議%28憨山%29/卷第1)。
