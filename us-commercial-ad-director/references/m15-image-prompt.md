# M15 文生图与参考图编辑提示词工程
输入：shot brief、批准关键视觉、真实 Product Bible、人物/场景图、实际模型能力。英文 prompt 用自然明确视觉指令；文字/Logo/UI 后期准确叠加。

## 模板（静帧）
[Shot purpose + shot size/composition]. [Product from P-ID, exact known view and scale; lock actual visible physical attributes]. [Character reference C-ID + age/wardrobe + one specific action/pose + gaze]. [Environment from E-ID + spatial layout + plausible props]. [Frame/aspect + subject location + text safe area]. [Lighting + material behavior + lens equivalent + DOF]. [Realistic brand style, grounded color palette]. [State markers / what must be unchanged].
Reference assignment: P01 = product identity/geometry, C01 = person identity+wardrobe, E01 = room layout, ST01 = color/light only. 明确实际工具输入引用方法，不编造语法。
编辑图：使用 “Keep [approved product layer] unchanged. Replace only [background/area]. Match [camera/scale/light].” 若要求严格像素锁定，直接分层合成不依赖文案。对支持 negative prompt 的模型可加短清单（wrong port count, mirrored markings, altered dimensions, floating object, unreadable text）；不支持时正向表达实际不变项，不硬塞“no...”。
不同模型按官方文档适配。mask 和高 fidelity 仍不保证不变；生成输出与实物复核后方可作为新关键帧，不覆盖 master。

**示例（虚拟、仅已知正视图）**:
“Medium product hero shot in a compact American home office, matching approved product reference P01's straight-on view and actual proportions. The real product plate is centered on an oak desk; soft morning window light enters from camera left, with a subtle contact shadow and neutral background. A notebook sits behind the product at plausible scale. Keep generous space above the product for graphics added in post. Natural matte finish, precise edge separation, eye-level camera, 50mm-equivalent perspective. Match the supplied product geometry and all visible markings.”
备注：若生成工具不能锁主体，生成同角度空桌面，而后以原商品 layer 合成，文字另加，非让模型假造。
## 调参/失败诊断
- 五步：固定镜头任务→固定图/模型/版本→基准帧→只改一个变量→对照结构并记录。拒绝连续对已漂移图进行编辑。
- 风格参考改变 SKU：隔离 style ref、降低相关自由度，换空场景合成。
- 产品畸形：核对角度与透视，使用真实层、实际3D；手错则用实拍或局部遮罩，仅在非硬锁区修。
- 场景文字乱码：不生成可辨铭牌/字幕，后期真实 overlay。多个角色导致身份混淆：先单角色/空景再合成。
**模板**：「M15 输出英文静帧 prompt、具体参考图分工/工具支持条件、硬锁、支持时的 negative、真实合成、失败恢复及 QC。」
**验收**：图像如实体现产品，批准静帧可复制资产版本与提示；不得声称实际“控制参数”已验证除非真的运行。

## V1.1 JSON 编译
使用 M22 将全局色光/风格、P/C/E/ST refs、硬锁、镜头构图、静态主体姿势/空间/照明/可改区域拆字段。每镜编译独立简洁英文提示并绑定**真实上传**的图像，不把虚构的 global_style/lock/weight/resolution 字段当模型参数。对于 background_only 仅输入空环境提示和环境/风格图，产品层后期放入。静帧仅描述取景与姿态，不重复 I2V 运镜；包装实物文字保留，文字叠加后期处理，不以提示关闭工具强制水印。
