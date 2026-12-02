# 通用技巧精选

文档复核于 2026-12-02（Asia/Shanghai）。来源事实和项目执行建议分列。

## 当前最优解法 (Do)

- **商品参考包按 SKU 验收**。来源事实为阿里云电商视频生成基础版以完整商品图为外观基准，卖点取自图像可见信息。执行建议为一款一包，先放无遮挡整图，再补同款细节及真实使用图。逐镜核对配色、结构、印字与用法。 [12-02 原子稿](../../../inbox/2026-12-02/general-sku-reference.md) · [原始来源](https://help.aliyun.com/zh/aidge/e-commerce-video-generation-basic-edition)
- **竖屏样片验输出尺寸与安全区**。来源事实为百炼万相 2.2 首尾帧 API 会按首帧比例选择接近的合法像素尺寸。执行建议为先跑代表镜头，按交付画布检查实际像素、主体与动作落点，需要时统一裁剪或补边。 [12-01 原子稿](../../../inbox/2026-12-01/general-wan-keyframe-export-ratio.md) · [原始来源](https://help.aliyun.com/zh/model-studio/legacy-image-to-video-by-first-and-last-frame-api-reference)
- **局部补镜按目标选掩码**。来源事实为百炼万相视频编辑 2.1 的图像掩码支持跟踪或固定区域。执行建议为保留原片，移动道具先试跟踪，固定位置先试固定。逐帧检查遮挡、边缘及回填接缝。 [11-30 原子稿](../../../inbox/2026-11-30/general-wan-mask-repair.md) · [原始来源](https://help.aliyun.com/zh/model-studio/wan-vace-guide)

## 已知困境与避坑边界 (Don't / Bottlenecks)

- **商品参考包按 SKU 验收**。商品标题无法证明功效，商品规格仍需业务侧核对。
- **竖屏样片验输出尺寸与安全区**。分辨率档位无法保证精确画幅。裁切后重验边缘商品、字幕与动作。
- **局部补镜按目标选掩码**。扩大掩码会扩大编辑区，交付规格高于局部编辑输出时须单独验收接缝。
