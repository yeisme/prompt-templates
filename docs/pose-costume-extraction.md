# 姿势与服装模板提取说明

## 范围与证据

本次提取只保留结构化维度、命名方式、中文筛选标签和英文关键词片段，不分发图片、缩略图、预览图、原图 URL 或源仓库原始 JSON。源数据来自 anhao/ai-pose-gallery-zh 的以下 JSON 文件，提取时间按任务记录为 2026-11-20。

姿势源报告 1439 条。服装源报告 3224 套，拆分为 costume-zh.json 1407 条、costume-shisei-zh.json 57 套且含 227 个视角、costume-gia-anime-zh.json 1320 条。三源的“套数”和“视角数”是不同统计口径，模板不把它们强行相加为新的事实。人像元数据 1499 条仅作为源仓背景，不被复制或注册。

## 提取方法

不 clone 1.1 GB 源仓，也不下载图片。需要复核源结构时，只读取指定 raw JSON，并用 jq 生成维度统计。例如：

    set -eu
    curl -fsSL https://raw.githubusercontent.com/anhao/ai-pose-gallery-zh/main/data/pose-zh.json -o /tmp/pose-zh.json
    curl -fsSL https://raw.githubusercontent.com/anhao/ai-pose-gallery-zh/main/data/costume-zh.json -o /tmp/costume-zh.json
    curl -fsSL https://raw.githubusercontent.com/anhao/ai-pose-gallery-zh/main/data/costume-shisei-zh.json -o /tmp/costume-shisei-zh.json
    curl -fsSL https://raw.githubusercontent.com/anhao/ai-pose-gallery-zh/main/data/costume-gia-anime-zh.json -o /tmp/costume-gia-anime-zh.json
    jq 'length' /tmp/pose-zh.json /tmp/costume-zh.json /tmp/costume-shisei-zh.json /tmp/costume-gia-anime-zh.json
    jq -r '.[ ] | [."体系", ."分类", ."角度"] | @tsv' /tmp/pose-zh.json | sort -u
    jq -r '.[ ] | [."分类", (."标签" // [] | join("|")), (."关键词" // "")] | @tsv' /tmp/costume-zh.json | head

以上命令用于结构审计。模板正文只接收消费方已经筛选出的维度值，不引用源文件路径中的媒体字段。

## 字段映射

| 源字段 | 模板字段 | 用法 |
| --- | --- | --- |
| 姿势 体系 | pose_system | 身体范围或姿势体系的筛选轴 |
| 姿势 分类 | pose_category | 站姿、坐姿等动作分类 |
| 姿势 角度 | angle | 相机/视角变体，保持为独立轴 |
| 姿势 姿势名称 | pose_name | 中文可读动作命名，供审阅和提示片段 |
| 姿势编号 | pose_code | 稳定的结构标识，不携带媒体地址 |
| 服装 分类 | wardrobe_category | 季节穿搭、历代、动漫或二次元大类 |
| 服装 服装名称 | garment_name | 多件服装的结构化名称 |
| 服装 标签 | style_tags | 中文颜色、材质、款式 facets，可组合筛选 |
| 服装 关键词 | prompt_keywords | 英文关键词片段，按源值成对承载，不重新造句 |
| 服装 一级分类 / 分类 | wardrobe_category | 历代与动漫源的上层分类，保留来源语义 |
| 服装 selectedView / views[] | view_angle | 视角层，不与风格变体混合 |
| 源 id | 不直接注册 | 只用于外部映射，模板不复制源行 |
| 缩略图、预览图、原图、来源地址 | 不进入模板 | 版权与分发边界禁止携带 |

## 模板族与数量

本仓新增 8 个 image solution，形成 4 个姿势族和 4 个服装族。每个族都用显式 contract 输入承载上述轴，中文展示 locale 与 docs/template-zh-CN.md 提供审阅入口。

### 姿势族

- pose-gallery-full-body：全身姿势体系。
- pose-gallery-half-body：半身姿势体系。
- pose-gallery-seated：坐姿及接地姿势体系。
- pose-gallery-group：多人或组合姿势体系。

姿势族按“体系 × 分类”组织 solution，angle 作为独立视角变量。一个姿势编号可以绑定多个角度变体，模板不把角度误当成新的姿势编号。

### 服装族

- costume-gallery-seasonal：季节穿搭。
- costume-gallery-historical：中国历代。
- costume-gallery-anime：动漫。
- costume-gallery-secondary-style：二次元风格。

服装族按服装大类组织 solution，style_tags 作为中文 facets，prompt_keywords 作为英文模型提示片段。源数据里的中文标签与英文关键词保持一一对应关系，由消费方在绑定时选择。

## 镜像 muweave 资产模型

参考 /home/yeshugen/workplace/yeisme-agent/client/muweave-frame-studio/openspec/specs/director-asset-world/spec.md 的资产模型，模板采用三层抽象。

1. 对象层：一个姿势族或服装族是一个可寻址模板对象。姿势对象由 pose_system、pose_category、pose_code 标识，服装对象由 wardrobe_category、garment_name、style_tags 标识。
2. 风格变体层：服装的 style_variant 对应整资产对象的 styles。切换风格只替换变体，不重写对象身份。姿势的体系与分类承担类似的结构变体边界，具体源值仍由消费方绑定。
3. 视角层：姿势的 angle 和服装的 view_angle 对应相机/视角层。它们独立于对象和风格，支持正面、俯视、低视角等可追踪变体。

“整资产作为一个对象带 styles 摆放”映射为一个模板对象加 style_variant。“切风格保持位置”映射为绑定变体时不改变主体、对象标识和视角。“揭顶开一楼”是消费侧的场景呈现能力，本仓只保留可传递的视角/层级概念，不把导演台交互写入 prompt。“进屋相机 eye height”说明相机视角应是独立可验证输入，不能藏在服装或姿势名称里。“GLB 按米导入”属于资产执行器的单位合同，本模板仓不声明模型导入或生成能力。

跨库配方由 pose_system + wardrobe_category/style_variant + angle/view_angle 三元组组成。该配方只表达可组合的结构引用，不能替代消费方的素材授权、Provider 资格、计费确认或最终图像验收。

## 版权与使用边界

源仓库 LICENSE 的 MIT 只覆盖源代码。img/、thumbs/ 和 data/ 原始数据的著作权归源作者，且图片与数据不得用于商业用途。本仓模板的 rights 统一为 internal，只接受内部审阅、结构编译和受控消费。不得把原站图片 URL 作为分发资产，不得把原始 JSON 整包复制到 solution 或 catalog，也不得从本仓声明商业授权、图片授权或生成质量。

模板仓只拥有 prompt 结构、维度和审阅说明。实际图片生成、Provider 权限、价格、素材授权与生产验收仍由消费方 owner 负责。
