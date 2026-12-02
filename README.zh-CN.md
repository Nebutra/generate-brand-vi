<div align="center">

<img src="resources/brand/processed/hero.png" alt="generate-brand-vi —— 几何部件拼装成品牌系统" width="100%">

<img src="resources/brand/processed/logo.svg" alt="" width="96">

# generate-brand-vi

**部件进，品牌出。**
一句话品牌哲学 → VI 规则 → 生成 DAG → 批准母版 → 产品级文件。

[![Agent Skill](https://img.shields.io/badge/agent%20skill-Claude%20Code%20%7C%20Codex-E4572E?style=flat-square)](#安装)
[![Python](https://img.shields.io/badge/scripts-python%203%2C%20%E4%BB%85%E6%A0%87%E5%87%86%E5%BA%93-274690?style=flat-square)](scripts/)
[![实测案例](https://img.shields.io/badge/%E5%AE%9E%E6%B5%8B%E6%A1%88%E4%BE%8B-2%20%E5%A5%97%E6%9E%81%E7%AB%AF%E5%8F%8D%E5%B7%AE%E5%93%81%E7%89%8C-B8532F?style=flat-square)](#-实测案例同一套-skill两个彻底反差的品牌世界)
[![Dogfooded](https://img.shields.io/badge/%E5%93%81%E7%89%8C-%E7%94%B1%E5%AE%83%E8%87%AA%E5%B7%B1%E7%94%9F%E6%88%90-1A1917?style=flat-square)](#-证明本仓库的品牌就是这个-skill-自己生成的)

[English](README.md) · **简体中文**

</div>

---

## 🎨 实测案例：同一套 Skill，两个彻底反差的品牌世界

真正通用的品牌 VI Skill 绝不会把所有企业套进同一套"极简模板"。下面两套风格完全正交的旗舰级品牌全案，均由**本仓库同一套 Skill**端到端跑出——涵盖一线品类调研、全路径 `<path>` 定制矢量标志与中英文字标、进化式树搜索 Image 2.6 Ref-DAG、16 跨页（`300×200mm`）矢量 PDF 手册、Behance 级案例长图、交互式 HTML Brand Hub、动态 GIF 与 SHA-256 校验 Manifest。

<table>
  <thead>
    <tr>
      <th width="50%">
        <a href="examples/showcase/vernier/README.md"><b>Vernier</b></a><br />
        <sub>范式 A · 瑞士工业精密仪器与机器人硬件<br /><code>#F4F2ED</code> 典藏骨白 · <code>#0B0C0E</code> 哑光碳黑 · <code>3% #B8532F</code> 锻造铜</sub>
      </th>
      <th width="50%">
        <a href="examples/showcase/scarhorse/README.md"><b>结疤马 SCARHORSE</b></a><br />
        <sub>范式 B × E · 动效高饱和海报、实体硬件、工装服饰与音乐现场<br /><code>#E83518</code> 缝合朱红 · <code>#111010</code> 沥青黑 · <code>#E9F23D</code> 酸性硫黄 · <code>#1E3BFF</code> 钴蓝</sub>
      </th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td>
        <a href="examples/showcase/vernier/README.md"><img src="examples/showcase/vernier/01-cover.jpg" alt="Vernier — 50/50 哑光碳黑 x 典藏骨白主封面" width="100%" /></a>
        <br /><sub><b>封面 · 主权级 50/50 对切</b> — 空间棱面标志 + 紧排 Neo-Grotesk 定制字标。</sub>
      </td>
      <td>
        <a href="examples/showcase/scarhorse/README.md"><img src="examples/showcase/scarhorse/01-cover.jpg" alt="结疤马 SCARHORSE — 全出血酸性硫黄 x 62° 裂切封面" width="100%" /></a>
        <br /><sub><b>封面 · 全出血酸性硫黄与 62° 构造裂切</b> — 定制双语 <code>结疤马</code> / <code>SCARHORSE</code> 与奔马标志三向同角。</sub>
      </td>
    </tr>
    <tr>
      <td>
        <a href="examples/showcase/vernier/README.md"><img src="examples/showcase/vernier/02-factory-cmf.jpg" alt="Vernier — El Segundo 自治工厂与锻造铜材质世界" width="100%" /></a>
        <br /><sub><b>材质世界 · 自治工厂与锻造铜 CMF</b> — 阳极氧化铝与机加工铜倒角实物摄影。</sub>
      </td>
      <td>
        <a href="examples/showcase/scarhorse/README.md"><img src="examples/showcase/scarhorse/02-la-panorama.jpg" alt="结疤马 SCARHORSE — 100% 全出血 LA 艺术区 35mm 跨脊全景" width="100%" /></a>
        <br /><sub><b>文化世界 · 100% 跨脊 35mm 纪实全景</b> — 零留白、零卡片边框，洛杉矶艺术区真实录音室瞬间。</sub>
      </td>
    </tr>
    <tr>
      <td>
        <a href="examples/showcase/vernier/README.md"><img src="examples/showcase/vernier/04-fleet-os-ui.jpg" alt="Vernier Fleet OS 哑光碳黑运动学 IDE" width="100%" /></a>
        <br /><sub><b>数字产品 · Vernier Fleet OS 工作台</b> — 高密度哑光碳黑遥测 IDE 与 W3C DTCG Token 联动。</sub>
      </td>
      <td>
        <a href="examples/showcase/scarhorse/README.md"><img src="examples/showcase/scarhorse/06-web-stage.jpg" alt="结疤马 SCARHORSE — 72/28 旗舰官网舞台" width="100%" /></a>
        <br /><sub><b>数字表面 · 72/28 非对称旗舰官网</b> — 海报驱动型编辑舞台与声景交互模块。</sub>
      </td>
    </tr>
    <tr>
      <td>
        <a href="examples/showcase/vernier/README.md"><img src="examples/showcase/vernier/05-hardware-cmf.jpg" alt="Vernier Core 边缘计算硬件 CMF" width="100%" /></a>
        <br /><sub><b>工业硬件 · Vernier Core 边缘计算主机</b> — 延续标志 1:6 锻造铜导热斜面的真实硬件 CMF。</sub>
      </td>
      <td>
        <a href="examples/showcase/scarhorse/README.md"><img src="examples/showcase/scarhorse/08-pulp-unboxing.jpg" alt="结疤马 SCARHORSE — SH-01 口袋采样器与再生纸浆开箱" width="100%" /></a>
        <br /><sub><b>硬件与包装 · SH-01 采样器与纸浆开箱</b> — 再生黑纸浆内托、防静电铝箔袋、封箱胶带与硫黄手册。</sub>
      </td>
    </tr>
    <tr>
      <td>
        <a href="examples/showcase/vernier/README.md"><img src="examples/showcase/vernier/07-el-segundo-colophon.jpg" alt="Vernier — El Segundo 1201 号厂房导视与封底" width="100%" /></a>
        <br /><sub><b>空间终章 · 工业建筑外立面导视</b> — 1201 号厂房标牌与主权碳黑版权页。</sub>
      </td>
      <td>
        <a href="examples/showcase/scarhorse/README.md"><img src="examples/showcase/scarhorse/10-stage-colophon.jpg" alt="结疤马 SCARHORSE — 4 米高现场雕塑舞台图腾与封底" width="100%" /></a>
        <br /><sub><b>空间终章 · 4 米高现场演出舞台图腾</b> — 洛杉矶地下音乐现场灯光装置与缝合朱红版权页。</sub>
      </td>
    </tr>
    <tr>
      <td align="center" bgcolor="#0B0C0E">
        <a href="examples/showcase/vernier/README.md"><img src="examples/showcase/vernier/vernier-prism-kinetic.gif" alt="Vernier 标志棱面动效 GIF" height="96" /></a>
        <br /><sub><b>→ <a href="examples/showcase/vernier/README.md">查看 Vernier 完整展示（7 张精选跨页 + SVG + Tokens）</a></b></sub>
      </td>
      <td align="center" bgcolor="#111010">
        <a href="examples/showcase/scarhorse/README.md"><img src="examples/showcase/scarhorse/scarhorse-shear-kinetic.gif" alt="结疤马 62° 剪切锁定动效 GIF" height="96" /></a>
        <br /><sub><b>→ <a href="examples/showcase/scarhorse/README.md">查看 结疤马 SCARHORSE 完整展示（10 张精选跨页 + SVG + Tokens）</a></b></sub>
      </td>
    </tr>
  </tbody>
</table>

---

## 🧩 证明：本仓库的品牌就是这个 skill 自己生成的

你在上面看到的一切——logo、hero 横幅、社交预览图、配色——都是把这个 skill
**指向它自己的仓库**跑出来的。完整决策链已提交入库：

| 产物 | 文件 |
| --- | --- |
| 视觉识别规则 | [`resources/brand/visual-identity.md`](resources/brand/visual-identity.md) |
| 提示词源规格 | [`resources/brand/brand-image-spec.json`](resources/brand/brand-image-spec.json) |
| 并行探索 DAG | [`resources/brand/brand-vi-exploration-dag.yaml`](resources/brand/brand-vi-exploration-dag.yaml) |
| 批准后生产 DAG | [`resources/brand/brand-vi-production-dag.yaml`](resources/brand/brand-vi-production-dag.yaml) |
| 批准的栅格母版 | [`resources/brand/approved/`](resources/brand/approved/) |
| 已验证的生产 logo | [`resources/brand/processed/logo.svg`](resources/brand/processed/logo.svg) |
| 资产清单与消费映射 | [`resources/brand/brand-vi-inventory.md`](resources/brand/brand-vi-inventory.md) |
| checksum、依赖与 QA | [`resources/brand/brand-asset-manifest.json`](resources/brand/brand-asset-manifest.json) |

这就是全部卖点：不是"生成一个 logo"，而是留下一套**其他 agent 可以接手
并延展的品牌系统**——有记录的决策、可复现的 DAG、干净的批准/废弃隔离。

## 为什么需要它

直接让 agent"给我做个 logo"，得到的是一张一次性图片和一堆烂摊子：

- ❌ 没有形状语法的 prompt 堆砌 logo，每次重新生成都会漂移
- ❌ 产品需要 SVG / ICNS / 自适应图标的地方被塞进栅格图
- ❌ 废弃的探索稿留在资产树里，等着被未来的 agent 误用
- ❌ 只换了可见的 logo，编译产物图标、favicon、文档全都还是旧的

这个 skill 让 agent 像品牌工程师一样工作。它使用可组合的 A1-A6 基础系统、
B1-B13 传统应用与 C1-C14 AI SaaS 交付目录：
场景预设只提供起点，再根据组织真实使用表面增删模块。

1. **先读现有系统** —— 资产目录、图标构建脚本、文档。
2. **盘点每一个资产槽位** —— 产品实际消费哪些文件。
3. **把哲学固化成 VI 规则** —— 形状语法、色板、负面约束。
4. **编译并行探索 DAG** —— 每张图只放一个 symbol 或一个 wordmark。
5. **经过人工关卡** —— 候选未批准前绝不生成后代物料。
6. **从批准母版编译生产 DAG** —— 引用关系而不是形容词维持一致性。
7. **转换并验证生产格式** —— SVG、平台图标、字体、模板。
8. **集成并逐项对账** —— 消费路径、manifest、checksum、遗留扫描。

> 本仓库自己的品牌 IP 从它的业务场景抽象而来：brand kit 的字面意思就是**套件**——
> 标准化部件拼装成跨所有表面一致的统一标识。logo 用一个 mark 讲完这个
> 故事：四种不同的几何部件，最后一块正在咔哒入位。
> 这只是本仓库的自有品牌逻辑，不是客户项目的概念模板；客户品牌必须重新从
> 其买家、业务与产品场景中推导。

## 安装

**Claude Code**（个人 skills 目录）：

```bash
git clone https://github.com/Nebutra/generate-brand-vi.git ~/.claude/skills/generate-brand-vi
```

**Codex**：

```bash
git clone https://github.com/Nebutra/generate-brand-vi.git ~/.codex/skills/generate-brand-vi
```

接口元数据在 [`agents/openai.yaml`](agents/openai.yaml)。

### 通用 `generate-image` 生图后端（清晰职责解耦）

两套技能保持严格的职责解耦：
- **`generate-image`** 只做 **通用规模化生图与 v3 DAG 调度引擎**（`--dag-file`、多父节点 `refs:`、`--stage` 分波执行、`--resume` 内容哈希缓存与级联失效、`grid:` 切片、本地零成本 `kind: render`、`trace_svg`、`kind: stitch` 与检视画廊）。
- **`generate-brand-vi`** 专注 **品牌策略、90+ 自主标志与定制字标打磨、内置行业标杆实战 Know-How（`references/benchmark-portfolio-knowhow.md`）、全书内容设计、平面排版提示词工程、多层交叉 Brand Ref-DAG 关系编排、多模态 `read` 结构化重建与自动化标杆质量门禁（`scripts/audit_benchmark_quality.py`）**，通过 `scripts/run_brand_image_dag.py` 直接调用 `generate-image`（默认 `mox` / `gpt-image-2.6-sunburst`，自动复用全局 `MOX_API_KEY`）。

```bash
git clone https://github.com/TsekaLuk/generate-image.git ~/.claude/skills/generate-image
cd ~/.claude/skills/generate-image && uv sync
```

先免费预览调用数与费用，再按波次带 `--resume` 执行：

```bash
python3 scripts/run_brand_image_dag.py --repo . --dag-file resources/brand/brand-pages-ref-dag.yaml
python3 scripts/run_brand_image_dag.py --repo . --dag-file resources/brand/brand-pages-ref-dag.yaml --stage w1_master_dna --resume --execute
```

## 60 秒上手

在任意需要品牌的仓库里，对你的 agent 说：

```text
使用 generate-brand-vi 为这个项目设计视觉识别。
品牌哲学："<你的一句话品牌理念>"
```

也可以先手动搭好结构：

```bash
# 盘点现有品牌表面（旧品牌迁移场景）
python3 scripts/scan_brand_assets.py . --brand-term 旧名 --brand-term 新名

# profile 只播种 optional 候选，再明确逐项决定
python3 scripts/create_brand_vi_scaffold.py --brand MyProduct \
  --philosophy "整套识别都必须表达的那一句话" \
  --profile ai-saas \
  --require-item a1-01 \
  --require-item b2-05 \
  --require-item c1-04 \
  --external-handoff-item c14-05
```

profile 不会暗中把一个模块的所有子项都设为 required。大规模 scope 可以编辑
`brand-vi-scope.json`，再运行
`python3 scripts/compile_brand_vi_scope.py --repo . --force`，只重建计划层。

agent 会填充模板、用可用的生图工具执行 DAG，并且只把批准的母版
晋升到产品路径。
生产请求以 `brand-vi-production-plan.json` 为准：标志被拒绝只阻塞依赖
标志的条目，基础系统和独立产品系统继续执行。
对于商标法律意见、印刷打样、供应商刀版、空间工程、施工图和原创声音版权，
skill 会生成明确的外部专业交接说明，而不会冒充已经获得专业审批。

## 流水线怎么流

```mermaid
graph TD
    A[一线品类调研 + 范式多态路由<br/>6 大正交设计机构范式] --> B[90+ 候选池自主打磨标志与定制字标<br/>纯 &lt;path&gt; 标准 SVG 母版]
    B --> C[目标画幅 Wave-0 不透明锚点 + 真实人物与世界观锁定]
    C --> D[进化式树搜索 Image 2.6 Ref-DAG<br/>多分支视觉淘汰赛 · Waves 1-4]
    D --> E[多模态 Vision-Read 逐页解析胜出参考页<br/>6+ 种反单调空间版式原型]
    E --> F[结构化矢量重建<br/>300x200mm PDF + 案例长图 + Web Hub + DTCG Tokens + 动效 GIF]
    F --> G[自动化标杆质量审计与 Manifest 对账]
```

一致性是结构性的：探索先多分支竞争淘汰再收敛，下游只引用批准母版；编译报告冻结
prompt hash 与引用列表。

## 仓库里有什么

```
SKILL.md                     # agent 加载的 skill 契约
references/
  workflow.md                # 决策关卡，"水形"解读法
  paradigm-polymorphism-and-spread-choreography.md # 6 大正交品牌范式与 6+ 种反单调跨页空间原型
  benchmark-portfolio-knowhow.md # 旗舰案例库实战 Know-How 与结构化质量标准
  asset-taxonomy.md          # 产品消费的所有槽位及尺寸
  generation-dag.md          # 分支/关卡/anchor/选择性重跑模式
  page-ref-dag-and-reconstruction.md # Image 2.6 树搜索 Ref-DAG、人物世界观跨页连贯性与结构化重建
  aesthetic-art-direction.md # 反跷跷板五轴行业气质校准与版式艺术指导
  logo-craft-and-aesthetics.md # 标志四大原型与 90+ 自主艺术总监循环
  logo-skin-system.md        # 可控的节日/联名标志皮肤规范
  prompt-patterns.md         # prompt 架构 + 反 slop 与禁写第三方品牌名护栏
  validation.md              # QA、集成、遗留清理检查
  production-contract.md     # 逐项完成与 gate 语义
  production-routing.json    # module 默认值 + item override
  vi-deliverables.json       # A1-A6、B1-B13、C1-C14 目录
  brand-asset-manifest.schema.json
  consumer-integration.md    # canonical 包与产品消费
  trends-2026.md             # VI 美学涨落趋势与追踪源
  design-theory.md           # 策略框架、DBA 科学、工艺测试
  inspiration-sources.md     # 按阶段映射的参考库 + brand-as-code 生态
scripts/
  scan_brand_assets.py       # 盘点任意仓库的品牌文件与文本命中
  create_brand_vi_scaffold.py   # 中立的 approved/generated/processed 脚手架
  compile_brand_vi_scope.py     # 安全编译编辑后的逐项 scope
  compile_brand_image_dag.py    # 稳定 prompt 与引用编译器
  run_brand_image_dag.py        # 衔接 generate-image v3 DAG 的分波执行器
  audit_benchmark_quality.py    # 自动化 4 件套标杆质量与泄露审计门禁
  validate_brand_asset_manifest.py
  update_brand_asset_state.py   # 状态、checksum、计划同步、失效传播
  check_skill.py                # 自动化 Skill 契约与回归校验脚本
subskills/extend-wordmark-font/ # 从批准字标扩展 A-Z/a-z
examples/showcase/           # 两套正交反差旗舰案例展示（Vernier 与 结疤马 SCARHORSE）
resources/brand/             # 本仓库自己的 kit —— 活的示例
```

## 内置守则

- 绝不把废弃探索稿留在产品可消费路径里。
- 产品需要真矢量的地方，绝不用一次性栅格图充数。
- 绝不只换可见 logo 而让编译资产过期。
- 绝不擅自把落地页审美带进操作型软件。
- 绝不把 API 成功当成资产批准。
- 绝不把空 manifest 或未终结 plan 当作已交付 VI。

## 晒出你的 kit

用这个 skill 跑过你的项目？开个 issue 贴上你的 `approved/` 母版截图和
一句话品牌哲学——最好的 kit 会被链接到这里作为示例。如果它帮你省了一轮
设计周期，**一颗 ⭐ 能帮其他 agent 背后的人类找到它。**
