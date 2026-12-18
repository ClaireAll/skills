# 飞书文档富样式与色彩排版指南

本指南提供两种让飞书文档色彩丰富、层次分明、视觉美观的实现模式。写文档前先根据场景选定模式，再按对应规范输出。

---

## 模式选择

| 模式 | 适用场景 | 实现方式 | 写入体验 |
|---|---|---|---|
| **模式 A：原生飞书富样式（默认）** | 技术方案、PRD、评审文档、会议纪要、Bug 复盘、项目周报等需要多人评论、划线批注、协作编辑的文档 | 飞书 MCP 扩展语法：标题着色、`&lt;text&gt;` 彩色徽章、多色 `&lt;callout&gt;`、`&lt;grid&gt;` 多栏卡片、`&lt;lark-table&gt;` + Archify 配图 | `create-doc` / `update-doc` **全自动直写**，零手动操作 |
| **模式 B：HTML 小组件富交互模式** | 技术分享、专题宣讲、深度报告、年度总结、需要网页级排版/深浅色切换/交互模拟器/多组内联 SVG 图解的展示型文档 | 本地生成单文件自包含 HTML（Tailwind CSS + 内联 SVG + 轻量 JS），嵌入飞书 **HTML 文档小组件**（`blk_6358a421bca0001c190a9805`） | MCP 自动建文档壳与导语；因 `&lt;add-ons&gt;` 为只读块，由用户在飞书内粘贴 HTML 完成嵌入 |

> 选择原则：默认使用 **模式 A**（保证飞书原生协作、搜索与全自动写入）。当用户明确要求“像网页/专题页一样炫酷”“交互式分享文档”“HTML 小组件风格”或给出同类参考文档时，启用 **模式 B**；若拿不准，优先说明两种模式差异或默认按模式 A 输出。

---

## 模式 A：原生飞书富样式（MCP 全自动直写）

### A.1 色彩规范（克制、语义化）

为提示块和行内强调选定 **1 个主色**（默认 `blue` 或 `purple`），其余颜色按语义使用。标题默认沿用飞书样式。

| 语义 | 主色 / 文字色 | 浅色背景（Callout / Text） | 典型用途 |
|---|---|---|---|
| 主视觉 / 信息 | `blue` | `light-blue` | 提示、背景说明、知识卡片 |
| 结论 / 亮点 / 架构 | `purple` | `light-purple` | TL;DR 核心结论、关键标签、P0 优先级、核心架构 |
| 正向 / 推荐 / 收益 | `green` | `light-green` | 推荐方案、收益指标（如 ↓50%）、已完成、验收通过 |
| 警告 / 待确认 / 关注 | `orange` / `yellow` | `light-orange` / `light-yellow` | 注意事项、待确认项、依赖风险、中优先级 |
| 风险 / 痛点 / 反例 | `red` | `light-red` | 高风险、阻塞项、当前痛点、错误示范、禁止事项 |
| 元信息 / 备注 / 弱化 | `gray` | `pale-gray` / `light-gray` | 文档元信息、版本记录、次要说明 |

### A.2 标题着色与对齐

默认使用普通 Markdown 标题。按用户要求或指定模板设置标题颜色和对齐时，可在末尾添加属性。

```markdown
## 1. 背景与痛点

### 关键风险与约束
```

- 可用 `color`：`red` / `orange` / `yellow` / `green` / `blue` / `purple` / `gray`
- 可用 `align`：`left` / `center` / `right`

### A.3 行内彩色徽章与指标高亮（`<text>`）

使用 `<text color="..." background-color="...">` 制作状态徽章、分类标签和关键数据高亮：

```markdown
评审状态为 <text color="orange" background-color="light-orange"> 待评审 </text>。

通过延迟加载与沙箱编排，多工具场景下 Token 消耗可降低 <text color="green" background-color="light-green">**50% ~ 98%**</text>，同时消除 <text color="red" background-color="light-red">**上下文溢出**</text> 风险。
```

- 徽章文字前后各加一个空格，在飞书内视觉更像圆角胶囊标签。
- 克制原则：每段行内高亮不超过 2~3 处，绝不整段着色。

### A.4 多色高亮块（`<callout>`）

使用 `emoji` + `background-color` + `border-color` 组合打造清晰的视觉锚点：

```html
<callout emoji="🎯" background-color="light-purple" border-color="purple">
**核心结论 · TL;DR**

推荐采用 **方案 B（渐进式加载 + 沙箱编排）**。预计研发投入 3 人日，可将平均上下文占用降低 70% 以上。
</callout>
```

常用语义预设：

| 场景 | 推荐属性 |
|---|---|
| 核心结论 / TL;DR | `emoji="🎯" background-color="light-purple" border-color="purple"` |
| 提示 / 知识卡片 | `emoji="💡" background-color="light-blue" border-color="blue"` |
| 推荐 / 最佳实践 | `emoji="✅" background-color="light-green" border-color="green"` |
| 警告 / 待确认 | `emoji="⚠️" background-color="light-yellow" border-color="yellow"` |
| 高风险 / 禁止事项 | `emoji="🚨" background-color="light-red" border-color="red"` |
| 摘要 / 导航说明 | `emoji="📌" background-color="pale-gray" border-color="light-gray"` |

- **硬限制**：`<callout>` 内仅支持文本、标题、列表、引用；**严禁在 `<callout>` 内放置代码块、表格或图片**。

### A.5 多栏彩色卡片（`<grid>` + `<column>` + `<callout>`）

将 `<callout>` 放进 `<grid>` 分栏中，即可在飞书原生文档里做出极高颜值的**并列对比卡、指标概览卡、多维特性卡**：

**1. 顶部 3 列指标 / 摘要卡**

```html
<grid cols="3">
<column width="33">

<callout emoji="🚀" background-color="light-blue" border-color="blue">
**核心目标**

解决多工具场景上下文膨胀，提升首字响应速度
</callout>

</column>
<column width="33">

<callout emoji="📉" background-color="light-green" border-color="green">
**预期收益**

Token 消耗降低 **50%~98%**，单次调用延迟下降 40%
</callout>

</column>
<column width="34">

<callout emoji="⚠️" background-color="light-orange" border-color="orange">
**待决事项**

二期是否接入企业级网关统一鉴权（待评审确认）
</callout>

</column>
</grid>
```

**2. 左右 2 列痛点 vs 解法（或方案对比）卡**

```html
<grid cols="2">
<column width="50">

<callout emoji="❌" background-color="light-red" border-color="red">
**改造前：全量预加载**

- 50+ 工具 Schema 每次对话全量塞入上下文
- 中间结果 50KB 原始 JSON 反复经过模型
- 有效推理空间被严重挤压
</callout>

</column>
<column width="50">

<callout emoji="✅" background-color="light-green" border-color="green">
**改造后：按需加载 + 沙箱过滤**

- 仅注入极简工具索引（~500 Token）
- 海量原始数据留在本地沙箱清洗过滤
- 仅将高价值摘要送入模型上下文
</callout>

</column>
</grid>
```

- **硬规则**：
  - `cols` 取值 `2`~`5`（2~3 列阅读体验最佳）。
  - 所有 `<column width="...">` 的宽度总和**必须严格等于 100**（如 `33 + 33 + 34 = 100` 或 `50 + 50 = 100`）。
  - `<column>` 标签内的内容前后**必须留空行**。

### A.6 增强表格（`<lark-table>`）

普通简表用标准 Markdown 表格（配合单元格内 `<text>` 徽章即可）；当单元格需要列表、多行结构或代码块时，改用 `<lark-table>`：

```html
<lark-table header-row="true" column-widths="160,280,280">
<lark-tr>
<lark-td>

**维度**

</lark-td>
<lark-td>

**方案 A（直接调用）**

</lark-td>
<lark-td>

**方案 B（沙箱编排）**

</lark-td>
</lark-tr>
<lark-tr>
<lark-td>

<text color="blue" background-color="light-blue"> Token 成本 </text>

</lark-td>
<lark-td>

- 随工具数量线性增长
- 大响应容易爆上下文

</lark-td>
<lark-td>

- 固定极简索引开销
- <text color="green">节省 50%~98%</text>

</lark-td>
</lark-tr>
</lark-table>
```

- **硬规则**：严格遵守 `lark-table` → `lark-tr` → `lark-td` 层级，每行列数一致，每个 `<lark-td>` 内容前后必须留空行，禁止混用 Markdown `|---|` 表格语法。

### A.7 视觉节奏建议

一个高可读性的原生富样式飞书文档，典型视觉节奏如下：
1. **开篇摘要或核心结论卡**。用简短导语或浅紫、浅蓝色 `<callout>` 开篇。按 Skill 入口的规则处理顶部关键词标签。
2. **关键概览**。需要并列呈现指标或方案时，用 2~3 列 `<grid>` 卡片。
3. **正文**。用 `## 章节标题` 组织要点，按需加入表格、Archify PNG 图解或提示块。
4. **结尾行动项**。按需列出待办清单和待确认事项。

---

## 模式 B：HTML 小组件富交互模式（网页级炫酷排版）

### B.1 原理与边界

飞书文档中类似现代技术博客/专题页的超丰富视觉文档（含渐变标题、深浅色切换、吸顶导航、阅读进度条、彩色胶囊标签、多组精致内联 SVG 架构图、交互式滑块模拟器、一键复制代码模板等），本质上是通过飞书的 **HTML 文档小组件**（读取态为 `<add-ons component-type-id="blk_6358a421bca0001c190a9805" record='{"html":"<!DOCTYPE html>..."}'/>`）实现的。

- **MCP 能力边界**：`feishu-docs` MCP 的 `create-doc` / `update-doc` 中 `<add-ons>` 属于**只读块类型**，无法通过 MCP 直接写入。
- **正确交付策略**：
  1. 在本地输出目录（默认 `D:\Claire\gemini\<项目名>\<文件名>.html`）生成**单文件自包含 HTML**，确保本地浏览器打开即完美呈现。
  2. 如用户给了目标 `wiki_node` 或要求同步建飞书文档，用 `create-doc` 创建飞书文档壳（写入开篇导语、关联文档 `<mention-doc>`、文末总结，并在嵌入位置放一个 `<callout emoji="🧩" background-color="light-purple">` 占位提示）。
  3. 在最终回复中给出本地 HTML 路径和 3 步粘贴指引：在飞书文档占位处输入 `/HTML`（插入 HTML 小组件）→ 粘贴 HTML 全文 → 点击预览/保存。

### B.2 单文件 HTML 设计体系规范

生成面向飞书 HTML 小组件的页面时，遵循以下视觉与工程标准：

1. **技术栈与自包含约束**
   - 单一 `.html` 文件，样式使用 Tailwind CSS CDN（`https://cdn.tailwindcss.com`），字体优先配置 `Inter`、`Noto Sans SC`、`JetBrains Mono` 并带系统回退字体栈。
   - 所有交互脚本、SVG 图标与图表全部内联，不依赖本地相对路径图片或外部私有 API，保证在飞书小组件 iframe 沙箱中开箱即用。
   - 支持浅色 / 暗色模式切换（`darkMode: 'class'`），默认浅色清爽底色（`bg-slate-50 text-slate-900`），暗色为深邃炭灰（`dark:bg-zinc-950 dark:text-zinc-100`）。

2. **主题色板与层次**
   - 默认科技专题色板：主色 Indigo (`#6366F1`)、辅色 Cyan (`#06B6D4`)、暖色强调 Amber (`#F59E0B`)、正向 Emerald (`#10B981`)、警示 Rose (`#F43F5E`)。可根据内容主题微调，但全页保持 1 主色 + 2~3 语义色。
   - 卡片规范：`rounded-2xl bg-white dark:bg-zinc-900 border border-slate-200 dark:border-zinc-800 shadow-sm`，悬停轻高亮边框。

3. **标准页面骨架（按需裁剪）**
   - **吸顶顶栏 + 阅读进度条**：左侧 Brand 标识、中间章节锚点导航、右侧深浅色切换按钮，底部 2px 渐变阅读进度条。
   - **Hero 首屏区**（点阵微背景 `.bg-grid-pattern`）：
     - 左侧：3~4 个彩色胶囊标签（pill badges）+ 渐变关键词大标题 + 精炼导语 + **核心结论 TL;DR 高亮卡**（带图标与关键数据徽章）+ 快速跳转按钮。
     - 右侧：一张核心概念 **内联 SVG 架构/关系图**（带清晰圆角卡片、渐变色块、箭头标注）。
   - **章节模块（每章结构清晰）**：
     - 英文小眉标（如 `Part 01 · Architecture Evolution`）+ 中文大标题 + 2~3 句核心概述。
     - **可视化主体**（按内容选用，交替排版）：
       - 内联 SVG 架构对比图 / 流程图 / 环形占比图（`viewBox` 响应式自适应，中文字体清晰不重叠，配深浅色 `fill-*` 类名）。
       - 2~4 列彩色图标特性卡片网格（`grid sm:grid-cols-2 lg:grid-cols-4 gap-5`）。
       - 左右红绿对比卡（痛点 vs 解法 / Before vs After）。
       - 轻量交互组件（如参数滑块对比模拟器、Tab 切换视图、可筛选选型矩阵）。
       - 带语言标识与**一键复制 + Toast 提示**的实战代码模板区。
   - **全局反馈**：内置无侵入 Toast 提示（禁止使用 `alert()`），自定义细滚动条。

4. **质量检查**
   - 不编造真实数据：示例/模拟数据必须明确标注为“估算/示例”。
   - 所有 SVG 必须检查文字坐标与容器宽度，防止中文截断或重叠。
   - 确保所有按钮、锚点跳转、主题切换、复制按钮与交互滑块逻辑完整无报错。
