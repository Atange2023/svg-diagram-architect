# svg-diagram-architect

专业级 SVG 说明图示、系统拓扑图、本质图与 16:9 信息图架构设计 Agent Skill。借鉴前沿大模型空间推理与高星视觉图示规范，将高质量绘图能力拆解为**任何模型（包括 DeepSeek 4.1 Flash 等轻量快速模型）均可稳定复现的确定性 SVG 工程流程**。

## 核心解决什么问题

通用大模型直接画架构图或说明图示时，最容易陷入“CSS 矩形文字卡片罗列（浓重 PPT 味）、缺乏几何隐喻、连线穿字、文字溢出”的陷阱。本 Skill 通过以下机制彻底解决：

1. **六条反 PPT 卡片铁律**：严禁并排文字框充数、严禁图面出现“风格自白”标签、严格控制节点字数与留白；
2. **信息结构 → SVG 几何隐喻选型矩阵**：针对“三层递进、双核协同与安全闸门、8 环 S 形增长飞轮、中轴主干 × 周边时序挂载、星环辐射、四象限决策”等 6 类常见结构，强制映射对应 SVG 几何形态（梯形金字塔、耦合双圆环、S 形轨道、中轴放射等）；
3. **纯 SVG 数学坐标系（`viewBox="0 0 1600 900"`）**：内置中文单字宽度预算公式、克制日间画廊语义色板与即拿即用的 `<defs>` 矢量箭头/阴影/点阵骨架；
4. **视觉自检闭环**：生成后导出 `1920×1080` PNG 实图验收，拦截溢出与重叠。

## 仓库结构

```text
svg-diagram-architect/
├── SKILL.md                                     # Agent Skill 核心指令与确定性 SVG 模板
├── README.md                                    # 项目说明与安装指引
├── LICENSE                                      # MIT License
└── examples/
    └── enterprise-ai-topology-showcase.html     # 4 张 16:9 纯 SVG 系统拓扑图实测成品（梯形金字塔 / 双核耦合 / S 形飞轮 / 中轴咬合）
```

## 快速安装与使用

将本仓库克隆或软链接至您所使用 Agent 的全局 Skills 目录（例如 `~/.agents/skills/svg-diagram-architect`、`~/.claude/skills/` 或 WorkBuddy 技能目录）：

```bash
git clone https://github.com/Atange2023/svg-diagram-architect.git
```

唤起示例：
> “使用 `svg-diagram-architect` 技能，为我绘制一张 16:9 的三层演进架构拓扑图，采用梯形分层与贝塞尔连线，并导出高清 PNG 视觉验收。”

## License

MIT License — 详见 [LICENSE](./LICENSE)。
