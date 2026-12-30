---
name: svg-diagram-architect
description: 专业级 SVG 说明图示、系统拓扑图、本质图与信息图架构设计技能（借鉴 Claude Opus 空间推理与高星视觉图示规范，适配所有模型包括 DeepSeek 等轻量模型）。当用户要求绘制架构图、系统拓扑图、演进分层图、工作流闭环图、本质图解或高颜值 16:9 信息图时触发。严禁输出“PPT 文字卡片罗列”，强制采用几何隐喻 + 纯 SVG 精确坐标 + 贝塞尔连线 + 渲染视觉验收。
version: 1.0.0
---

# SVG Diagram Architect — 专业级说明图示与拓扑图设计技能

本技能用于解决通用大模型绘图时最常见的“PPT 文字卡片罗列、缺乏几何隐喻、连线生硬、文字溢出”问题，将高阶视觉空间推理拆解为**任何模型（含 DeepSeek Flash 等轻量模型）均可稳定复现的确定性 SVG 工程流程**。

---

## 一、 六条不可妥协的铁律（Anti-PPT-Box Hard Rules）

1. **视觉隐喻先行，严禁纯卡片罗列**：
   - 凡涉及“三层/多阶演进”，**必须**使用梯形金字塔、阶梯塔或同心圆环，严禁并排三个矩形框塞文字；
   - 凡涉及“流程/闭环”，**必须**使用 S 形轨道、环形飞轮或泳道连线，并带明确的 `<marker>` 矢量箭头与回流弧线；
   - 凡涉及“主干与周边咬合”，**必须**使用中轴主干轨道 + 上下/左右贝塞尔曲线精确挂载节点。
2. **纯 SVG 数学坐标系优先（`viewBox="0 0 1600 900"`）**：
   - 主图区必须使用单一 `<svg viewBox="0 0 1600 900">` 绘制所有几何图形（`<polygon>`、`<path>`、`<circle>`、`<rect rx="10">`）、连接线与标注文字，不再依赖 HTML CSS Grid 堆砌矩形卡片。
3. **文字极简纪律（图示是“看懂”，不是“读完”）**：
   - 每个节点只允许 **1 个短标题（4–10 字）+ 最多 2–3 个极短标签/词组（每组 ≤ 10 字）**；
   - 严禁把完整自然段、长句子塞进图形节点！详细解释放在配套文档里，图上只留骨架、关系与关键词。
4. **禁止任何“设计风格自白”**：
   - 图面标题、角标、页脚中**绝对禁止出现**诸如“（16:9 · Notion 极简风）”“（苹果风）”“（AI 绘图）”等内部风格说明文字；画面只呈现业务主题。
5. **坐标预算公式（防文字溢出与线穿过字）**：
   - 中文单字宽度 ≈ `fontSize × 1.05`；英文/数字单字符宽度 ≈ `fontSize × 0.6`；
   - 文本框内预留左右至少 `20px` 安全边距；连线路径必须走节点外缘锚点（上下左右中点），严禁斜穿文字区。
6. **必须视觉自检闭环**：
   - 生成 HTML/SVG 后，若具备命令行与浏览器环境，务必截图导出 PNG 并用视觉读取工具检查是否存在裁切、重叠、文字过小或留白失衡；发现缺陷必须修正后再交付。

---

## 二、 信息结构 → 几何视觉隐喻选型矩阵（强制对照）

动笔前先判断内容本质，直接匹配下方几何隐喻，**禁止跳过此步**：

| 信息本质 / 业务关系 | 强制选用的 SVG 几何隐喻 | 关键 SVG 图元组合 |
|---|---|---|
| **三层/多阶递进、成熟度演进、底座→引擎→护城河** | **三层梯形金字塔 / 阶梯演进塔** + 侧边递进弧线 | `<polygon>`（三层梯形）+ 右侧大弧线 `<path d="M... C...">` + 左侧阶梯标尺 |
| **物理层 → 双核引擎 → 输出层（含安全闸门）** | **三段式架构拓扑图 + 中央耦合双核 + 闸门阀** | 左侧输入群 + 中央双圆/双核耦合区 + 虚线安全闸门 + 右侧输出箭头 |
| **多环节端到端工作流 / 增长闭环（如 6–8 环）** | **S 形蛇形拓扑轨道 / 飞轮闭环 + 上下双泳道** | 顶部泳道（如 A2A）+ 底部泳道（如 HAH）+ S 形主路径 + 回流虚线弧 |
| **核心主链 × 多周边模块时序咬合** | **中轴主干轨道 + 上下放射/挂载拓扑** | 中央横贯主干带 + 上下 4–6 个功能节点 + 精准贝塞尔挂载线接入对应时序点 |
| **中心核心 × 辐射生态 / 能力矩阵** | **同心圆环 / 辐射星环拓扑（Hub & Spoke）** | 中央核心 `<circle>` + 外围环形/放射节点 + 双向脉冲虚线 |
| **二元对比 / 取舍 / 四象限决策** | **双翼对称天平 / 2×2 坐标象限图** | 十字坐标轴 + 象限淡色底 + 气泡大小映射权重 |

---

## 三、 高质感克制配色系统（默认日间专业画廊版）

除非用户明确要求暗黑科技风，否则商业咨询/企业架构/汇报图示默认采用**日间高清晰极简画廊色板**（投影与打印均极清晰）：

- **画布底色**：`#FFFFFF`（极细点阵背景 `#E6E5E0`，间距 `28px`）
- **主墨色 / 次墨色 / 辅灰**：`#1F2329` / `#5A606B` / `#8C939E`
- **细边框 / 连线灰**：`#D8DCE2` / `#9AA3B2`
- **语义功能色（每张图最多用 3–4 种，严禁高饱和霓虹色）**：
  - 稳健底座 / 蓝：`#2374E1`（浅填充 `#EDF4FD`，描边 `#9BC2F5`）
  - 增长转化 / 绿：`#0F7B6C`（浅填充 `#EAF6F4`，描边 `#8AD0C6`）
  - 核心引擎 / 琥珀橙：`#D9730D`（浅填充 `#FDF3E8`，描边 `#F3C08C`）
  - 风险红线 / 砖红：`#D9383A`（浅填充 `#FCEEEE`，描边 `#F2A5A6`）
  - 组织治理 / 紫：`#6940A5`（浅填充 `#F3EEF9`，描边 `#C5B0E4`）

---

## 四、 确定性 SVG 工程骨架模板（供所有模型直接复用）

```html
<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>[业务主题标题，不含风格自白]</title>
<style>
  * { box-sizing: border-box; margin: 0; padding: 0; }
  body {
    background: #F4F5F7;
    font-family: -apple-system, BlinkMacSystemFont, "PingFang SC", "Microsoft YaHei", "Segoe UI", sans-serif;
    display: flex; justify-content: center; align-items: center; min-height: 100vh; padding: 20px;
  }
  .frame {
    width: 100%; max-width: 1440px; aspect-ratio: 16 / 9;
    background: #FFFFFF; border-radius: 12px; box-shadow: 0 12px 36px rgba(15,23,42,.08);
    overflow: hidden;
  }
  svg { width: 100%; height: 100%; display: block; }
  /* 导出纯图模式 */
  html.export body { background: #FFFFFF; padding: 0; }
  html.export .frame { max-width: none; width: 1920px; height: 1080px; border-radius: 0; box-shadow: none; }
</style>
</head>
<body>
<div class="frame">
  <svg viewBox="0 0 1600 900" xmlns="http://www.w3.org/2000/svg">
    <defs>
      <pattern id="dots" width="28" height="28" patternUnits="userSpaceOnUse">
        <circle cx="2" cy="2" r="1.1" fill="#E3E6EC"/>
      </pattern>
      <filter id="softShadow" x="-10%" y="-10%" width="120%" height="125%">
        <feDropShadow dx="0" dy="4" stdDeviation="6" flood-color="#0F172A" flood-opacity="0.06"/>
      </filter>
      <marker id="arr-gray" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">
        <path d="M 1 1.5 L 9 5 L 1 8.5 z" fill="#8C939E"/>
      </marker>
      <marker id="arr-blue" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">
        <path d="M 1 1.5 L 9 5 L 1 8.5 z" fill="#2374E1"/>
      </marker>
      <marker id="arr-green" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">
        <path d="M 1 1.5 L 9 5 L 1 8.5 z" fill="#0F7B6C"/>
      </marker>
      <marker id="arr-orange" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">
        <path d="M 1 1.5 L 9 5 L 1 8.5 z" fill="#D9730D"/>
      </marker>
    </defs>

    <!-- 背景 -->
    <rect width="1600" height="900" fill="#FFFFFF"/>
    <rect width="1600" height="900" fill="url(#dots)"/>

    <!-- 顶栏标题区 (y: 0..108) -->
    <!-- 主几何隐喻图形区 (y: 120..810) -->
    <!-- 底部治理底座/注脚区 (y: 825..880) -->
  </svg>
</div>
</body>
</html>
```

---

## 五、 四步标准执行流程

1. **信息压缩**：先将输入材料提炼为“1 句核心标题 + 3–8 个极简节点词 + 节点间逻辑流向”，主动删掉所有修饰性废话。
2. **几何隐喻定型**：对照第二节矩阵选定唯一最贴切的几何形态（梯形金字塔 / 双核耦合 / S 形飞轮 / 中轴放射等），在脑中或草稿中划定 `1600×900` 坐标系分区（顶栏、左中右或上中下主图、底部底座）。
3. **精算 SVG 编码**：使用矢量图元 + 贝塞尔曲线 + 语义配色 + 轻量图标绘制，严禁出现任何风格自白文字。
4. **截图验收**：导出 `1920×1080` PNG 并视觉检查——确认无裁切、无重叠、几何图形一眼看懂逻辑关系、文字疏密得当。
