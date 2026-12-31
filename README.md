# 美国本土商业广告导演 · Amazon US Commercial Ad Director Skill

**V1.1.0** · 中文工作流 / 美式英文广告与模型提示词 · 22 个专业模块

面向 Amazon 美国站 SBV、商品详情页、DTC/Shopify、Meta、TikTok 和 YouTube 的商业广告创意与生产 Skill。它使 AI 按真实产品证据、消费者购买任务、平台规则及视觉质量要求组织广告策划、分镜、生成提示词和后期制作，而不是依赖一条通用的“电影感”提示词。

> 核心原则：**以真实产品素材作为视觉依据，以 JSON 管理制作变量，以独立高清关键帧控制图像，以逐镜验收控制质量。**

| 标识 | 值 |
|---|---|
| 仓库 | `amazon-us-commercial-ad-director-skill` |
| Skill 调用名 | `us-commercial-ad-director`（与既有安装兼容） |
| 版本 | `v1.1.0` |
| 安装入口 | [SKILL.md](us-commercial-ad-director/SKILL.md) |
| 独立安装包 | [us-commercial-ad-director-v1.1.0.zip](dist/us-commercial-ad-director-v1.1.0.zip) |

## 为什么需要它

- **同质化产品**：建立购买理由与真实功能证据，而不是凭空发明参数或优势。
- **非标品**：展示材质、设计、搭配及生活方式，使视觉审美与受众任务相关。
- **复杂电子产品**：锁定 SKU、可见结构、接口、按键、印刷、Logo、UI 和实际工作状态。
- **多镜头 AI 生产**：先审批中文分镜，再以可校验的生产 JSON 分离静态构图、动态描述、资产引用和后期制作。
- **美国本土化**：按具体消费者生活、空间、文化与平台语境创作；不以单一人群刻板印象取代研究。
- **商业质量控制**：以真实证据及验收硬闸门为准，不承诺未经独立投放验证的转化率。

## 22 个专业模块

点击模块进入完整知识库。按任务选择模块，不必一次加载全部文档。

| 编号 | 模块 | 用途 |
|---|---|---|
| M01 | [美国消费者洞察](us-commercial-ad-director/references/m01-consumer.md) | 使用任务、购买动机、顾虑 |
| M02 | [产品品类分析](us-commercial-ad-director/references/m02-product.md) | 标品、非标品、差异化 |
| M03 | [竞品广告拆解](us-commercial-ad-director/references/m03-competition.md) | 研究真实广告和视觉机制 |
| M04 | [高转化创意策略](us-commercial-ad-director/references/m04-strategy.md) | Hook、购买理由、创意方向 |
| M05 | [美国本土化场景](us-commercial-ad-director/references/m05-localization.md) | 家庭、空间、行为与语言 |
| M06 | [卖点视觉化](us-commercial-ad-director/references/m06-feature-visual.md) | 声明、证据、镜头映射 |
| M07 | [广告美术指导](us-commercial-ad-director/references/m07-art.md) | 视觉母题、色彩、风格 |
| M08 | [摄影与布光](us-commercial-ad-director/references/m08-cinematography.md) | 材质、景别、运镜及照明 |
| M09 | [产品视觉档案](us-commercial-ad-director/references/m09-product-bible.md) | SKU、多视图、硬锁 |
| M10 | [人物与场景一致性](us-commercial-ad-director/references/m10-continuity.md) | 角色身份、空间和动作连续性 |
| M11 | [精准控图](us-commercial-ad-director/references/m11-control.md) | 参考图、遮罩、结构控制、锁层 |
| M12 | [复杂电子产品还原](us-commercial-ad-director/references/m12-electronics.md) | 端口、机械、UI 和真实操作 |
| M13 | [实拍、3D、CGI 与 AI](us-commercial-ad-director/references/m13-hybrid.md) | 可验证混合制作路线 |
| M14 | [脚本与分镜](us-commercial-ad-director/references/m14-storyboard.md) | 镜头时轴、动作、故事 |
| M15 | [文生图提示词](us-commercial-ad-director/references/m15-image-prompt.md) | 静帧构图和参考分工 |
| M16 | [图生视频提示词](us-commercial-ad-director/references/m16-video-prompt.md) | 起终态、动作、机位、首尾帧 |
| M17 | [后期与声音](us-commercial-ad-director/references/m17-postproduction.md) | 剪辑、调色、字幕、音效、交付 |
| M18 | [广告质量检测](us-commercial-ad-director/references/m18-qc.md) | 产品硬锁、逐镜验收 |
| M19 | [广告合规](us-commercial-ad-director/references/m19-compliance.md) | 真实声明、素材权利、平台规范 |
| M20 | [多平台适配](us-commercial-ad-director/references/m20-platforms.md) | 广告位、比例、时长、安全区 |
| M21 | [测试与迭代](us-commercial-ad-director/references/m21-testing.md) | KPI、变量和复盘 |
| M22 | [JSON 分镜与控图生产](us-commercial-ad-director/references/m22-structured-storyboard.md) | 结构化、预览、独立母帧、校验 |

品类知识库：[技术与电子](us-commercial-ad-director/references/category-technical.md) · [家居与厨房等](us-commercial-ad-director/references/category-home.md) · [服装、美妆、运动与礼品等](us-commercial-ad-director/references/category-lifestyle.md)。

## 从消费者洞察到商业成片

```mermaid
flowchart TD
  A[产品档案与真实证据] --> B[用户洞察与广告策略]
  B --> C[中文分镜与用户确认]
  C --> D[生产 JSON 与资产映射]
  D --> E[关键帧小样及可选预览板]
  E --> F{商品硬锁与风格正确?}
  F -->|否| G[修复或替换为实拍与真实图层]
  G --> E
  F -->|是| H[独立高清母帧与用户确认]
  H --> I[逐镜 I2V 或实拍与 CGI]
  I --> J{产品与广告质量验收}
  J -->|需修复| G
  J -->|通过| K[剪辑合成与渠道适配]
  K --> L[投放实验与迭代]
```

| 镜头风险 | 举例 | 推荐路线 |
|---|---|---|
| R0 | 无商品环境空镜 | AI 生成 |
| R1 | 简单已知产品面 | 参考编辑、静帧 QC |
| R2 | 接口、Logo、手部、精确外观 | 真实商品图层或经核验模型，不由 AI 重绘 |
| R3 | 连接、机械、复杂 UI、功能证明 | 实拍、核验 CGI、真实屏录 |

静帧预览可用任意合适宫格，不固定九镜；4K 九宫格无边距时每格仅为 1280×720，不能当成九张 4K 母帧。广告以最终 placement 的实测画幅、分辨率和时长为准。产品、人物或场景错位时应返回源素材，不继续在漂移图上迭代。

## 安装与调用

1. 下载 [独立 Skill ZIP](dist/us-commercial-ad-director-v1.1.0.zip) 并解压，保留 `us-commercial-ad-director/` 整个目录。
2. 若你的 ChatGPT/Codex 支持 Skill 导入，使用该产品的技能管理页面导入 ZIP 或目录（以当前界面支持的格式为准）。若是本地 Codex 环境，将目录添加到该环境支持的个人或项目技能目录。
3. 在技能选择器选择“美国本土商业广告导演”，或使用 `$us-commercial-ad-director`（宿主也可能使用 @ 选择方式）。上传有权使用的产品参考图与资料。

```text
使用 $us-commercial-ad-director。
针对我上传的产品资料，面向 Amazon 美国站制作 15 秒 SBV。
先给三种创意和中文分镜，列明实际卖点证据、风险级别、真实素材缺口。
待我确认后再出生产 JSON 和独立静帧提示词。
```

模块化调用示例：

```text
调用 M09、M11、M12、M22，对这款电子产品建立视觉档案。
锁定真实参考图、已知角度、结构与接口，选取真实产品合成路线，
输出中文分镜与 JSON 草案，并提供失败时的确定性替代方式。
```

没有模型连接或授权时，Skill 只输出可执行计划及提示词；不会自动产生影像、发起付费生成、访问广告账户或发布广告。

## JSON 分镜与校验器

- [JSON Schema](us-commercial-ad-director/references/storyboard-schema.json) 约束项目、素材引用、硬锁、镜头与发布前状态。
- [示例](us-commercial-ad-director/references/storyboard-example.json) 是虚构草案，非实际产品，不是已审批或可直接投放资产。
- [校验器](us-commercial-ad-director/scripts/storyboard_check.py) 校验语法、时间轴、引用、画幅、风险路线和批准元数据，并可输出每镜静帧与动态 Prompt 草案。

Python 3 + `jsonschema`。从仓库根目录：

```bash
python -m pip install -r requirements.txt
python us-commercial-ad-director/scripts/storyboard_check.py \
  us-commercial-ad-director/references/storyboard-example.json --prompts
```

如需更严格的元数据检查，添加 `--ready`。示例故意处于 pending，因此 ready 检查应失败；实际项目只有经过核验和批准后才可通过。安装包解压后，从其父目录执行同样的脚本命令，若未取得仓库根 requirements.txt，可使用 `python -m pip install "jsonschema>=4.18,<5"`。

校验器不调用模型、不修改源文件、不创建广告，也不能验证真实商品像素或素材权限。JSON 是内部生产格式而非图片模型 API；只有官方支持的字段才可作为工具配置。九宫格与参考图均不能自动保证产品结构准确。实际提交到 Nano Banana、即梦或其他工具时，依可用模型、真实上传图像和正式支持的运行参数转换。

## 项目结构

```text
amazon-us-commercial-ad-director-skill/
├── README.md
├── CHANGELOG.md
├── requirements.txt
├── dist/
│   └── us-commercial-ad-director-v1.1.0.zip
└── us-commercial-ad-director/
    ├── SKILL.md
    ├── agents/openai.yaml
    ├── assets/icon.svg
    ├── references/
    │   ├── m01-consumer.md ... m22-structured-storyboard.md
    │   ├── category-technical.md
    │   ├── category-home.md
    │   ├── category-lifestyle.md
    │   ├── storyboard-schema.json
    │   ├── storyboard-example.json
    │   ├── sources-cases.md
    │   └── templates.md
    └── scripts/storyboard_check.py
```

仓库文档、版本说明和 ZIP 与可安装 Skill 目录分开，后续更新保留 Skill 调用名，版本采用语义化命名。详见 [版本记录](CHANGELOG.md)。

## 资料与边界

- [来源与公开案例索引](us-commercial-ad-director/references/sources-cases.md)：政府及广告平台公开资料、模型官方文档、公开品牌案例。实际广告位规格、平台权限、模型功能与费用应在操作前再次核实。
- 行业教程仅作为方法研究的署名参考；不附付费教程原件、案例专有资产、广告视频、私人账号或产品数据。
- 本项目不是 Amazon、Google、ByteDance 或其他提及品牌的官方项目；工具及品牌名称仅用于描述适用工作流。
- 框架已经做结构校验和模拟策划测试，但**未进行模型生成效果对照实验、真实广告逐帧审计或实际转化效果验证**。不得把模拟示例、商家报道或校验通过当作真实性或 ROAS 保证。
- 公开可见不等同于授予任意再分发/商用许可；本项目尚未选定单独的开源许可证。第三方文档、商标及素材的权利归其权利人。真实商业广告须确保产品、音乐、图像、肖像等素材有合法授权，并遵守适用政策。
