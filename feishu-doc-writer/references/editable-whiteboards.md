# 可编辑飞书白板

新建画板时，用 SVG 精确设计布局，再经飞书官方 CLI 导入画板。预览图用于检查排版，交付以画板内实际可编辑的节点为准。

## 工具与目标

- 确认目标文档、插入位置和画板用途。新建前读取目标章节，更新时复用对应的画板 token。
- 读取官方 [lark-doc](https://github.com/larksuite/cli/blob/main/skills/lark-doc/SKILL.md) 和 [lark-whiteboard](https://github.com/larksuite/cli/blob/main/skills/lark-whiteboard/SKILL.md) 的已安装版本及其相关依赖。用本机 CLI 帮助核对当前版本的参数与格式，检查用户态连接和目标编辑权限。按官方指引使用 `@larksuite/whiteboard-cli` 本地预览和检查。
- 缺少工具、登录或权限时，先完成可以独立完成的 SVG 设计。说明具体缺项，按飞书连接恢复流程处理。安装工具或更改配置前取得用户同意。

## 布局与预览

1. 先确定读图顺序和信息层级。流程图沿同一方向推进，对比图用等宽列，架构图按职责分区。优先对齐边缘、统一卡片内边距和同级元素间距。图太密时拆板，保证在文档预览宽度下能读清中文。
2. 用一个主色和少量有语义的强调色。正文保持足够的前景与背景对比。相关节点靠近，关系线尽量从卡片边缘出发并避开文字。标签简洁，标题、节点名和说明用字号与字重区分。
3. 写入独立 UTF-8 SVG，设置明确的 `viewBox`。卡片用简单的 `rect`，连接用 `line`、`polyline` 或简单路径。中文标签保留为 `text`，用独立文本元素分行并显式指定坐标、字体、字号和颜色。避免把文字转曲或栅格化，避免依赖外部字体、`foreignObject`、滤镜和深层变换。复杂装饰图标可单独保留，其可编辑性以实际转换结果为准。
4. 用官方工具渲染 PNG 并运行当前版本支持的布局检查。打开预览检查裁切、文字溢出、节点碰撞、箭头方向和中文字体。修正后再导入，保留 SVG 与预览。

## 写入与核验

1. 根据 [官方文档画板流程](https://github.com/larksuite/cli/blob/main/skills/lark-doc/references/lark-doc-whiteboard.md)，用 `lark-cli docs +update` 在目标位置插入空白画板。记录写回的画板 token，必要时读回该位置提取。文档 token、块 ID 和画板 token 分别核对。确认写入目标和 SVG 可用后再插入空板。
2. 通过 [SVG 导入](https://github.com/larksuite/cli/blob/main/skills/lark-whiteboard/references/lark-whiteboard-update.md) 以用户态写到对应画板。命令形态如下，以本机帮助为准。

   ```powershell
   lark-cli whiteboard +update --whiteboard-token '<board-token>' --input_format svg --source '@./diagram.svg' --as user
   ```

   首次写入空板无需 `--overwrite`。修改已有画板时，按官方编辑流程核对重建会影响的内容和授权范围。写入结果不明时先读回原位置和原画板，确认状态再决定是否继续，避免重复插板或叠加节点。
3. 读回文档校对画板位置和 token，导出画板预览核对内容和布局，再用当前工具导出或查询原生节点。抽查代表性中文标签是否仍可单独编辑，并核对卡片和连接是否为独立节点。若仅能看预览，报告可编辑性尚未核实。若整图被转换成单一图片或 SVG 块，简化源文件后复查，勿把预览正常当作原生转换成功。
