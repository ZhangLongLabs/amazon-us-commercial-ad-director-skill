# M20 平台适配（先查当前规格）
输入：精确 placement（广告产品、目标、国家、比例、时长、落地页及播放环境）。下表为策略起点，不是固定上传规格。提交前查询官方最新技术规格/审核与素材安全区，不默认支持所有 CTA。

| 渠道 | 用户状态与制作重点 | 建议切法（非规格） | 检查 |
|---|---|---|---|
| Amazon Sponsored Brands Video | 搜索/商品浏览，有购买意图；商品和利益首几秒出现；默认静音，视觉证据可读 | 15–30s 先产品→1–2 主利益→品牌/合规结束；独立制作横版等符合当前 placement | 优先按官方 SBV specs、静音、具体禁止项、文本、实际商品版本 |
| Amazon PDP video / Brand Store | 更深度考虑，需要理解使用/尺寸/配件/说明 | 30–60s 条件化演示，按用户任务分段；明示 included vs optional | 与 SBV 规则分开查，避免误导图 |
| TikTok | 信息流发现，native hook/body/close、人物消费语境、频繁迭代 | 9:16 先抓住注意/任务、真实演示、结尾；音效/字幕兼顾 | UI 安全区/字幕/授权音乐/AI披露依现行政策 |
| Meta Reels/Stories | 滑动信息流；9:16 原生、音频和安全区，真实有代入感 | 9:16 两秒快速 Hook→核心利益→清晰 CTA，Feed 可单独 4:5 重新构图 | 官方 placement specs 和预览 UI，各比例单独检查 |
| YouTube | 按可跳过/短视频/非跳过/目标区别，ABCD: attention/branding/connection/direction | 短片早出现品牌和产品，hero/证据通过镜头建立关联；长度查实际广告类型 | 分版安全区/品牌/CTA、真实广告规格 |
| Shopify/DTC landing | 已点击，购物路径与网站内容衔接 | 高级横版生活方式/产品证据+轻量移动优化，有声与无声可理解 | 网页速度、压缩、字幕、版式、落地页声明一致 |

## SOP
- 先产出 master 构图；若 9:16 常需要重构图而非以中间裁切丢手或产品接口。设置字幕安全框、人物眼线、关键操作区域，不侵占平台 UI。横版/竖版用各自的 product plate 及匹配视角。
- 选择内容版本：premium hero 联合独立原生短片，而非一条电影版硬截所有平台；同批准 Product Bible，保持硬锁，首镜/CTA 可改。
- 查实际投放产品的最大/最小时长、尺寸/比例、编码/帧率、音频/文件大小、文字、AI媒体披露规则、CTA/促销等；记录官方 URL 及实际核验日期，确认 spec 和 placement。
- 按平台不同测试指标；Amazon 搜索意图用产品早出现比泛 lifestyle 更优先；不能直接从 TikTok 表现预测 SBV ROAS。

例（虚拟）：同一台设备做 Amazon 15秒主利益实证版；Reels 9:16 从桌面问题开始且首帧见设备；YouTube 片头早品牌并解释功能；PDP 真实操作更完整。产品画面一致而故事比例、字幕安全区各自重排。
**模板**：「M20 针对[指定 placement]检索现行官方规格，输出分平台版本的 ratio/length/Hook/主体/证据/CTA/安全区/验收。」
**QC/修复**：用最新官方预览检查，不能只改画幅；任何规格尚未核实必须明确。

**已查阅的 SBV 规格快照（2026-12-31；上线前复查）：** 官方页列6–45秒（强烈建议20秒或更短）、16:9、1280×720/1920×1080/3840×2160、MP4/MOV、500MB以内、H.264或H.265、渐进扫描、默认静音且右下角留 mute overlay。其他帧率、音频、语言与精确安全区直接复查官方页（见 sources-cases）。此快照只适用于该官方 SBV 页面，不外推到详情页、竖版或其他广告类型。

**补充竖版例外（已核 2024-02-14 Amazon 官方发布页，使用前重查）：** [SBV vertical creative announcement](https://advertising.amazon.com/resources/whats-new/sponsored-brands-video-introduces-vertical-video-creatives) 列 Store on Amazon 落地页的 Drive page visits 与 Grow brand impression share 目标支持竖版，明确该公告的 Product detail page 落地页不支持竖版；美国站在发布范围中。不要把通用 SBV 16:9 页面理解为所有活动禁止竖版，也不要把文章内 9:16 误当 PDP SBV 通用标准。先核验目标/落地页/广告位，再设置 JSON 画幅、单镜实际图像比例和输出配置。
