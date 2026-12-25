# Minecraft Mod Creation

一个纯前端的 Minecraft Java 版 Fabric 模组工程生成器：在网页里配置物品、方块、配方、生物、容器、红石方块、作物、多方块祭坛、Mixin 预设与自定义模型，上传自己的 PNG 贴图，然后在浏览器本地实时生成完整工程并导出为带 Gradle Wrapper 的 ZIP。无需后端、无需注册、不上传任何文件。

当前仅面向并锁定 **Minecraft Java 26.4 + Fabric** 工具链，所有 Java 模板均已用 Loom 对 26.4 实际编译验证。

- 在线体验（GitHub Pages）：<https://nahidayeah.github.io/Minecraft-Mod-Creation/>
- 本地使用：下载仓库后直接双击打开根目录的 [`index.html`](index.html)（单文件，离线可用）。

> 本项目与 Mojang Studios / Microsoft 无关；Minecraft 是 Mojang Studios 的商标。

## 工具链版本

| 组件 | 版本 |
| --- | --- |
| Minecraft Java | 26.4 |
| Fabric Loader | 0.20.1 |
| Fabric API | 0.169.4+26.4 |
| Fabric Loom | 1.20.2 |
| Gradle | 9.9.4（导出的工程内嵌官方 Wrapper） |
| Java | 25 |

站点里“游戏版本”和“模组加载器”选择器保留了其他版本的展示项，但当前仅开放并启用上述经过编译验证的组合。

## 功能总览

进入网站首先看到「新建模组」首页：填写模组 ID、名称、版本、包名等基本信息后点击“创建模组 · 进入编辑器”（也可点击“载入示例模组”直接体验全部功能）。创建成功后进入编辑器，左侧导航把模组信息与 01–10 各内容拆分为独立页面，一次只显示一个页面，点击导航即可切换；顶部状态条、文件预览与导出 ZIP 由所有页面共用。

编辑器右侧（宽屏为常驻面板，窄屏为抽屉）实时显示工程统计、文件树、文件内容与校验结果。

### 01 自定义模组信息

首页「新建模组」与编辑器内的「01 模组信息」页面共用同一份表单，两边修改保持同步：

- 模组 ID、名称、版本号、Java 包名、作者（英文逗号分隔）、简介、开源协议（默认 `MIT`，可自定义）均可编辑。
- 可上传 PNG 作为模组图标（写入 `assets/<ns>/icon.png`，并在 `fabric.mod.json` 中引用）。
- 修改模组 ID 时会自动迁移全部资源命名空间；包名默认自动跟随，手动修改后不再自动覆盖。
- 上述信息写入 `fabric.mod.json`：`id`、`name`、`version`、`description`、`authors`、`license`、`icon`、`entrypoints`、`depends` 等。

### 02 游戏版本与加载器

- 显示 Minecraft 版本、Fabric Loader、Fabric API、Fabric Loom、Gradle、Java 六项锁定版本。
- 生成的工程默认配置标准仓库（Fabric Maven、Maven Central、Gradle Plugin Portal）与 Gradle 9.9.4 Wrapper。

### 03 物品

支持四类物品，均可设置最大堆叠（1–64）、稀有度（common / uncommon / rare / epic）与防火：

- **基础物品**：普通材料/道具。
- **食物**：饱食度 0–20、饱和度、食用时间 0.1–10 秒、是否始终可食、状态效果列表（每种效果可单独设置持续时间、等级 0–4 与触发概率 0–1；内置 20 种原版效果，如生命恢复、伤害吸收、迅捷、抗性提升、力量、防火、夜视、跳跃提升、发光、生命提升、缓慢、虚弱、中毒、凋零、饥饿、饱和、失明、黑暗、飘浮、挖掘疲劳）。
- **工具 / 武器**：剑、镐、斧、锹、锄；材质等级可选木、石、铜、铁、钻石、金、下界合金；攻击伤害与攻击速度可留空使用按类型的默认值。
- **盔甲**：头盔、胸甲、护腿、靴子；盔甲材质可选皮革、铜、锁链、铁、金、钻石、海龟鳞、下界合金、犰狳鳞。

每件物品都需要上传 PNG 材质（建议 16×16 或 32×32）；支持复制与删除。

### 04 方块

- **形状**：完整立方体（`cube_all`）、十字交错（花/草等 `cross`）、台阶（`slab`）、楼梯（`stairs`），自动生成对应的 blockstate、方块模型、物品模型与方块物品。
- **属性**：硬度、抗爆性、亮度等级（0–15）、放置音效（木/石/沙/金属/玻璃等 14 种）。
- **采集**：可勾选“需要正确工具”，并选择适用工具类型（镐/斧/锹/锄）与最低工具等级（石/铁/钻石）；自动写入 `data/minecraft/tags/block/mineable/<tool>.json` 与 `needs_*_tool.json` 标签。
- **掉落**：掉落自身（可设置数量）、掉落指定物品（原版或本模组物品，数量 1–64）或不掉落；台阶单格掉落设定数量、双格翻倍（默认即单格 1、双格 2）。自动生成 `data/<ns>/loot_table/blocks/<id>.json`。

### 05 配方

- **有序合成**：3×3 可视化网格编辑器，点击格子选中、右键清除，可从材料面板快速选取原版或本模组物品；自动裁剪空白行列并生成 `pattern` 与 `key`，实时预览结果。
- **无序合成**：材料列表逐行编辑。
- **熔炼 / 高炉 / 烟熏**：原料、产物、数量、烹饪时间（刻）与经验值。
- **切石机**：原料、产物与数量。
- 支持可选 `group` 分组；配方写入 `data/<ns>/recipe/<id>.json`；ID 重复会被校验拦截。

### 06 生物

- **模型模板**：人形 `humanoid`（64×64 皮肤）或方块生物 `cube`（单个立方体，尺寸 1–8）。仅需上传实体皮肤 PNG，不提供实体模型文件上传。
- **行为模式**：
  - 敌对 `hostile`：近战攻击玩家，可选日照燃烧；
  - 被动 `passive`：游荡，受伤时逃跑。
- **属性**：最大生命值、移动速度、攻击伤害、跟随/追击距离（方块生物为尺寸）；击杀经验 0–100。
- **掉落**：多行掉落表（物品 ID + 最少/最多数量）。
- **刷怪蛋与自然生成**：可开关刷怪蛋；自然生成可配置权重（1–1000）与每组最少/最多数量（1–32）。
- 不包含驯服、繁殖或特殊 AI，不提供实体模型/动画上传。

### 07 特殊功能方块

可同时启用以下四类特殊方块，每类最多一个：

- **储物容器**：9 格存储方块，右键打开 GUI（基于 Fabric `ExtendedMenuProvider`）；可额外上传 GUI 贴图；破坏时内容物自动掉落（依赖原版 `BlockEntity.preRemoveSideEffects` → `Containers.dropContents` 行为）。不包含漏斗、比较器、命名或升级。
- **红石驱动方块**：根据红石信号切换 powered 状态并显示未激活/激活两张材质。不包含按钮、门或活塞功能。
- **作物**：自动生成种子物品；4 个生长阶段的 PNG 材质；种植于耕地并生长；成熟收获掉落产物与种子。不包含特殊生长条件。
- **多方块祭坛**：3×3 结构核心，校验周围 8 格是否为指定方块（原版或本模组方块均可）；右键成功时播放粒子与音效，并给予玩家短时药水效果。不支持更大结构、可旋转或持久化机器。

### 08 原版 Mixin 预设

仅提供三种固定预设，不支持任意 Mixin 代码；可勾选启用并用预设条目快速添加原版目标 ID：

- **方块破坏速度倍率**：倍率 0.1–100，对选定的原版方块生效。
- **物品最大堆叠上限**：对选定的原版物品设置 1–999 的堆叠上限。
- **原版生物生命上限倍率**：倍率 0.1–100，对选定的原版生物生效。

生成 `<ns>.mixins.json`，`compatibilityLevel` 为 `JAVA_25`，`defaultRequire` 为 1。

### 09 自定义模型覆盖

- 目标路径为 `models/item/<物品ID>` 或 `models/block/<方块ID>`，生成时覆盖同名自动模型。
- 支持直接编辑 JSON（实时语法校验）或上传 `.json` 文件；模型 `textures` 引用的贴图需已存在或已上传。
- 不提供实体模型覆盖。

### 10 生成导出与实时预览

- 每次修改后自动校验配置并在本地重新生成工程；顶部状态条与错误栏会列出所有问题，存在问题时禁用导出。
- 预览面板包含工程统计、可搜索的文件树，以及文本 / PNG（显示尺寸与大小）/ JAR 文件预览。
- 校验内容覆盖：ID 格式与全局唯一性（物品、方块、方块物品、种子、刷怪蛋等共享命名空间）、Java 关键字、必填贴图、配方图案与重复 ID、Mixin 目标、自定义模型 JSON 等。
- 导出为 `<模组ID>-<版本>-fabric-26.4-project.zip`，使用存储方式打包，写入 CRC32、UTF-8 文件名，并保留 `gradlew` 的可执行权限。

### 内置示例

点击首页“载入示例模组”或顶部“载入示例”会载入“红宝石模组”（`rubymod`），覆盖全部功能类型：4 件物品、4 个基础方块、5 个配方、2 个生物、容器/红石/作物/祭坛各 1 个、3 类 Mixin 全部启用，共生成 118 个工程文件；示例贴图由页面内 Canvas 现场绘制，不依赖外部资源。

## 使用方式

1. 打开 `index.html`（本地双击或 GitHub Pages）。
2. 在「新建模组」首页填写模组 ID、名称、版本、包名等信息，点击“创建模组 · 进入编辑器”；之后可在左侧“新建模组”按钮随时返回首页修改并保存基本信息。
3. 通过左侧分页导航依次进入物品、方块、配方、生物、特殊功能方块、Mixin、模型覆盖等独立页面添加内容，并上传 PNG 贴图（建议正方形 16×16 或 32×32）；每次进入“模组信息”页面都会同步显示当前模组信息。
4. 确认顶部状态为“配置有效 · 可导出 ZIP”，留意预览面板中的文件树与错误提示。
5. 点击“导出 ZIP”保存工程，解压后进入工程目录构建。

### 构建导出的模组工程

需要本机安装 **JDK 25**，并首次联网下载 Gradle 9.9.4 与 Fabric 依赖：

```bash
# Windows
gradlew.bat build

# macOS / Linux
./gradlew build
```

产物位于 `build/libs/<模组ID>-<版本>.jar`。将 jar 放入 `.minecraft/mods`，并确保该 Minecraft 实例已安装：

- Minecraft Java 26.4
- Fabric Loader 0.20.1
- Fabric API 0.169.4+26.4

导出工程还会包含 `gradlew`、`gradlew.bat`、`gradle/wrapper/gradle-wrapper.jar` 与 `gradle/wrapper/gradle-wrapper.properties`，无需本机预装 Gradle。若构建时报错，请先确认 `java -version` 为 25，并检查能否访问 `services.gradle.org`、`maven.fabricmc.net` 与 Maven Central。

## 仓库结构

```text
.
├─ index.html                 # 单文件构建产物：内联 CSS、生成器、Wrapper 数据与页面逻辑
├─ site-dev/
│  ├─ gen.js                  # 纯 JS 生成器（UMD）：validateConfig / generateProject / makeZip
│  ├─ app.js                  # 页面状态、交互与实时预览
│  ├─ style.css               # Minecraft 风格视觉样式
│  └─ build.mjs               # 零依赖 Node 打包脚本
└─ tools/wrapgen/             # Gradle 9.9.4 官方 Wrapper 文件（内嵌进导出工程）
   ├─ gradlew
   ├─ gradlew.bat
   └─ gradle/wrapper/gradle-wrapper.jar
```

### 本地重新构建站点

需要 Node.js（已在 Node 24 测试，无 npm 依赖）：

```bash
node site-dev/build.mjs index.html
```

脚本会把 `style.css`、`gen.js`、`app.js` 以及 Gradle Wrapper 文件内联为单个 `index.html`。

`site-dev/gen.js` 同时支持 Node 直接引用：

```js
const ModGen = require('./site-dev/gen.js');
const errors = ModGen.validateConfig(config);
const files = ModGen.generateProject(config, wrapper); // { '相对路径': 字符串或 Uint8Array }
```

## GitHub Pages

仓库已包含根目录 `index.html` 与 `.nojekyll`，并已通过 **Settings → Pages → Deploy from a branch（`main` / `/ (root)`）** 启用 GitHub Pages：

- 访问地址：<https://nahidayeah.github.io/Minecraft-Mod-Creation/>
- 若需自行重新配置：打开仓库 **Settings → Pages**，**Source** 选择 **Deploy from a branch**，**Branch** 选择 `main` 与 `/ (root)` 后点击 **Save**，等待约 1–2 分钟即可。

## 验证情况与已知边界

已完成：

- **模板编译验证**：使用 JDK 25、Gradle 9.9.4、Fabric Loom 1.20.2、Minecraft 26.4、Fabric Loader 0.20.1、Fabric API 0.169.4+26.4，对“全功能工程”（156 个文件，包含全部物品/方块/配方/生物/容器/红石/作物/祭坛/Mixin/模型覆盖）以及 7 个子集（仅物品、仅方块、仅容器、仅生物、仅特殊方块、仅 Mixin、最小工程）分别生成并执行 `build`，结果均为 `BUILD SUCCESSFUL`。
- **浏览器交互验证**：在 Chromium 内核的页面环境中验证了初始进入「新建模组」首页（编辑器与各内容板块均隐藏）、非法模组 ID 被首页校验拦截、合法创建后仅显示物品页面并立即显示“配置有效”、左侧导航逐个切换 10 个独立内容页面时仅当前页面可见且切换后自动回到顶部并关闭预览抽屉、返回首页修改信息后继续编辑、添加物品触发校验错误并禁用导出（跨页面切换仍保留错误栏）、删除后恢复可导出、载入示例（118 个工程文件、配置有效）、预览面板开关、文件树搜索（118 → 103 条匹配）、文本文件与 PNG 贴图预览（16×16 / 307 B）等流程，控制台无错误。
- **ZIP 结构验证**：通过 Python `zipfile` 检查了导出的 ZIP（CRC 正确、UTF-8 文件名、存储方式、`gradlew` 可执行位）。
- **容器掉落**：已通过 `javap` 确认 Minecraft 26.4 的 `BlockEntity.preRemoveSideEffects` 会对实现 `Container` 的方块实体自动执行 `Containers.dropContents`。

尚未覆盖 / 需要注意：

- 编译验证与页面交互验证不等同于游戏内运行测试。当前环境未启动 Minecraft 客户端或服务端，因此实体渲染、容器 GUI 渲染、作物生长、祭坛触发、Mixin 运行时注入等游戏内表现需要进入游戏进一步确认。
- 离线编译验证时，测试脚本将依赖替换为本机缓存的 Fabric Loader / Fabric API jar，并改用本地测试用 `settings.gradle`；仓库中生成器输出的工程模板仍使用标准的在线仓库与 Wrapper 配置。
- 当前仅支持 Minecraft 26.4 + Fabric 工具链；其他版本选项仅作展示并锁定。
- 功能范围为“中等及以下”：每个工程最多 1 个容器、1 个红石方块、1 个作物、1 个祭坛；不提供实体模型上传、任意 Mixin 代码、驯服/繁殖/复杂 AI、漏斗/比较器、可旋转或持久化多方块机器等。
- 贴图仅接受 PNG（通过文件签名与图片解码校验），非正方形、非 16/32/64 尺寸或大于 1 MB 时会有提示，但仍建议使用正方形像素贴图。
- 页面完全在浏览器内运行，不会保存草稿到服务器或本地存储；刷新页面后未导出的配置会丢失，请及时导出 ZIP。

## 说明

- 生成器输出的是标准 Fabric 工程：Java 源码分置于 `src/main/java` 与 `src/client/java`（`splitEnvironmentSourceSets`），资源位于 `src/main/resources/assets/<ns>` 与 `data/<ns>`；需要时自动生成 Access Widener（`accessWidener v2 official`）。
- 生成模组的开源协议由使用者在页面“模组信息”中自行选择，站点本身未附带额外许可协议。
- 问题反馈或改进建议欢迎在仓库中提交 Issue。
