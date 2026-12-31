# M16 图生视频提示词与运动控制
输入：通过 QC 的首帧（可选 approved end frame，工具支持且合理）、时长、目标动作、相邻镜头、产品风险、模型/版本。优先 I2V 而非重新文生产品。

## 运动设计与模板
- I2V 的图提供构图/主体/光影；提示重在「发生什么、镜头如何动、时间顺序」。Runway 官方 Image-to-Video guide 强调从简单动作描述逐步精炼，具体工具检查负面提示与参考机制。不要重复静帧的一长串审美关键词。
- 一镜一相机意图、1 个核心动作、低幅度（根据需要与风险）。推荐锁机产品、微小光扫/焦点转移、轻微推入/后退、真实人物自然动作；不让产品 360° 旋转暴露未知结构。
- English structure: “A [camera behavior]. [Subject] [one action] from [start state] to [end state] at [pace]. [Secondary motion if needed]. [Product remains in its approved pose/known geometry; what is stationary]. [End composition/hold].”
- 起尾帧需同几何/主体、可达的物理动作、同光向与空间；模型有首尾帧也会插值扭曲，核查中间帧。若 tool 不支持结尾帧则用较短镜头+后期剪切/实际动作；不要把参数「first/last frame strength」硬加。
- 正向指令示例: “Locked camera. The soft window curtain shifts gently in the background while the product stays fixed in the approved front-facing pose. A subtle change of light travels across the desk. Hold the final composition.” 不保证主体像素不变；R2 产品前景固定合成层才可靠。
- R3 动作例：插拔电线、转轴、按键、UI：用真实实拍/verified rig，AI仅生成背景或过场；不要要求模型“按真实电路逻辑执行”。

## 迭代
记录每次输出（模型与设置、引用版本、生成成本、实际素材秒数、拟用区间、错误）；先做一个高风险短测试，完整播放+首/中/尾与峰值动作帧；重复失败改路线：去除同时动作→固定相机→缩短→改背景独立运动→真实素材或3D。不要每次都继续长视频生成。
- 静帧光向/人物身份对应下一镜。用前镜 approved 尾帧作下镜首帧仅在确实连续且产品状态相同，禁止锁定已经变形的尾帧。
- 更换比例时重新构图，不拉伸产品；在1080/720等仅配置实际支持的输出。工具能力、时长、信用额与 API 可用性看官方/工具实时信息。
**模板**：「M16 基于[approved frame+动作]输出英文视频 prompt、可用首尾帧/镜头长度、动作状态、模型支持设置/不支持项、逐帧风险及 fallback。」
**QC**：产品无形变/闪烁、人物身份/道具空间不变、动作因果可信、无速度误导；物理关键帧不可遮掩假动作。

## V1.1 图生视频与生产 JSON
读取 M22 每镜 motion 子对象（camera/action/start_state/end_state/approved first/last frame ID），先确认实际帧文件映射，静帧和动作提示分开编译。预览九宫格不作单镜首帧；逐镜使用已过 QC 的独立母帧，分开的背景动态图+实物/真实UI合成；模型支持多参考/首尾帧才可传实际参数。Seedance/即梦不同接入的模式与时长需查实际界面，不默认同样功能、价格或固定生成秒数。
