# 姿势 × 服装 Prompt 编译规则

> 状态：内部编译规范，2026-11-21。
> rights：internal。仅用于内部审阅、结构编译和受控消费，不商用，不整包复制原始 JSON，不搬运原图。
> 依赖：grounded-pose-library、pose-gallery-*、costume-gallery-*。前置模板族由 6cc82dc feat(image): add pose and costume template families 落地。

本文定义一个确定的编译器，把姿势的「体系 × 分类 × 角度」和服装的「分类 × 标签或服装 id」编译成一段可直接交给 Eikona 的英文 image prompt。中文字段用于筛选和人工审阅，模板承载的英文关键词和英文姿势句直接进入 prompt。编译器不重新翻译中文，不凭空补造英文服装词。

## 1. 输入与解析

| 输入 | 来源字段 | 用途 |
| --- | --- | --- |
| pose_system | 姿势「体系」 | 先选姿势族，如 full-body、seated |
| pose_category | 姿势「分类」 | 在体系内筛站、坐、跪、卧等类别 |
| angle | 姿势「角度」 | 选择正面、侧面、俯视、低视角等视角轴 |
| pose_code 或 pose_name | 姿势编号或名称 | 锁定一条姿势记录，优先稳定 id |
| wardrobe_category | 服装「分类」 | 选 seasonal、historical、anime 等族 |
| style_tags 或 costume_id | 中文标签或服装 id | 中文标签用于筛选，id 用于精确回放 |
| prompt_keywords | 服装记录的英文关键词 | 原样成为服装 prompt 片段 |
| style_variant | 服装风格变体 | 只替换服装层，不改主体、姿势和角度 |

解析顺序固定。先用中文体系、分类、角度和服装标签筛选。给出 pose_code 或 costume_id 时，用稳定 id 精确命中并核对标签。姿势记录取 pose_lead、lower_limbs、upper_limbs、torso_head、weight_silhouette，按原文拼接。服装记录取 prompt_keywords，不把中文标签再次翻译。最后追加角度对应的英文 camera/view clause、画幅、主体和安全约束。

缺少 angle 时默认 front，并记录 angle_defaulted=true。缺少姿势或服装英文片段时返回 compile_blocked，不能猜测。

最终 prompt 顺序为：

    [subject], [pose clause], [angle/view clause], [wardrobe clause], [style or scene clause], [quality and safety clause].

pose clause 固定按五段英文片段排列。angle/view clause 只描述机位、相对主体方向和画幅，不改姿势动作。wardrobe clause 使用模板英文关键词，可加连接词但不改关键词本身。

## 2. 角度轴与 MuWeave 相机映射

姿势 angle 是相机/视角层，不是姿势分类，也不是服装风格。它映射到 MuWeave Director Asset World 的 views[] 概念。一个对象保持同一 pose_code 和同一位置绑定，改变 views[] 或 angle 时只替换机位描述。

| 中文角度 | angle 值 | MuWeave views[] / camera clause | 典型画幅 |
| --- | --- | --- | --- |
| 正面 | front | views[front]: straight-on frontal camera at eye level | 3:4 或 2:3 全身 |
| 侧面 | side | views[side]: strict side view, camera perpendicular to the subject | 3:4 |
| 三分之二侧面 | three_quarter | views[three_quarter]: front or rear three-quarter view | 2:3 |
| 俯视 | high_angle | views[high_angle]: camera above the subject, looking downward | 3:4 或 4:3 |
| 低视角 | low_angle | views[low_angle]: camera below eye level, looking upward | 2:3 或 3:4 |
| 背面 | rear | views[rear]: camera behind the subject, rear view | 3:4 |

angle 只改变 camera/view clause。style_variant 的切换等同于 MuWeave 的「切风格保持位置」：保留主体、pose_code、angle、画幅和机位，只换 prompt_keywords 与服装风格句。

不可用角度组合：

- high_angle + low_angle：同一张图不能同时由相机从上方和下方观察。
- front + strict side：正面与严格侧面互斥，折中时改成 three_quarter。
- rear + direct eye contact：背面视图不能要求主体正面直视镜头。
- high_angle + low_angle + eye_level：三个高度轴同时出现时拒绝。
- angle=side 与“身体正面、镜头正对胸口”同时出现时拒绝。
- front 与 rear 同一单图时拒绝，除非消费方明确支持拆分多视图。

未知角度不静默降级。没有角度时才使用默认 front，并记录默认行为。

## 3. 三档可复制示例

以下示例使用真实模板英文片段，每段 prompt 都是完整英文，可直接复制到 Eikona 的 prompt 字段。

### 3.1 档位一：单一姿势，只锁姿势与角度

输入：pose_code=p09-frontal-wide-knee-kneel，pose_category=frontal-wide-knee-kneel，angle=front，服装为 neutral fitted black practice clothing。

    Adult fictional subject, Grounded pose, frontal kneel with the knees wide open: Both knees open far to each side, the lower legs folded back, the seat settling between the legs. Both arms reach straight down, hands placed together on the ground directly in front of the body. The upper body sits almost upright with the shoulders drawn slightly forward; the head faces straight ahead. A highly symmetric composition: the knees form a wide triangular base and the arms a single central vertical. Straight-on frontal camera at eye level, full-body vertical portrait, neutral seamless background, simple neutral fitted black practice clothing, accurate anatomy, clear hands, no text, no watermark.

原因：只锁定 pose_code 与 front。五段英文直接取姿势记录，没有重新翻译中文名称。中性练习服是无服装模板时的明确占位。

### 3.2 档位二：姿势 + 服装

输入：pose_code=p01-mermaid-side-sit，pose_category=side-sit-rear-support，angle=three_quarter，服装中文筛选为 深靛蓝、汉服、宽袖、腰带，英文 prompt_keywords 为 dark indigo hanfu robe, wide sash, layered flowing sleeves, historical Chinese costume。

    Adult fictional subject, Grounded pose, mermaid side-sit with rear support: Both legs bend and gather to one side of the body, one thigh angling forward while the other leg folds behind, the calves lying close together. Both arms reach behind the body, palms pressing the ground, elbows almost straight. The chest lifts upward and the waist arches slightly back; the head rises and turns toward the upper side. Weight rests mainly on the hips and both hands, the body tracing an S-line from lifted chest through arched waist to legs spreading sideways. Front three-quarter camera view from frame-left at eye level, full-body vertical portrait, the subject remains in the same seated position. The subject wears dark indigo hanfu robe, wide sash, layered flowing sleeves, historical Chinese costume, restrained fabric texture, neutral studio background, accurate anatomy, clear hands, no text, no watermark.

原因：中文标签只用于命中 historical 族中的服装记录，输出逐字使用 prompt_keywords。three_quarter 只补 camera clause，保留人鱼坐的重心和腿部关系。

### 3.3 档位三：姿势 + 服装 + 风格变体

输入：pose_code=p09-frontal-wide-knee-kneel，angle=low_angle，同一组服装关键词，style_variant=moonlit ink-wash editorial。

    Adult fictional subject, Grounded pose, frontal kneel with the knees wide open: Both knees open far to each side, the lower legs folded back, the seat settling between the legs. Both arms reach straight down, hands placed together on the ground directly in front of the body. The upper body sits almost upright with the shoulders drawn slightly forward; the head faces straight ahead. A highly symmetric composition: the knees form a wide triangular base and the arms a single central vertical. Low-angle camera below eye level looking upward, straight-on frontal view, full-body vertical portrait, the subject stays in the same kneeling position and the same camera angle. The subject wears dark indigo hanfu robe, wide sash, layered flowing sleeves, historical Chinese costume, moonlit ink-wash editorial style, restrained blue-black palette, soft paper-like tonal texture, accurate anatomy, clear hands, no text, no watermark.

原因：只增加 style_variant 风格句，保留完全相同的 pose_code、主体位置和角度轴，符合 MuWeave「切风格保持位置」。

## 4. Eikona 对接口径

prompt 使用完整英文段落。model_ref 必须来自 models.list 的精确授权值，本文实测使用 aistarslab:gpt-image-2.5-sunburst。全身竖幅通常用 aspect=3:4 或 2:3。AIStarsLab 用 provider_options.aistarslab_quality 表达 1K/2K/4K，size 可用 auto。无参考图用 image.generate；换装或保持原图构图且已有服务端引用时用 image.edit。

s101 直连 api.openai.com 不作为本链路。图生图必须走 aistarslab-low 或 aistarslab-max，两条通道 operations 都含 image.edit。编辑只接受服务端可访问的 eikona://asset/<id> 或 eikona://artifact/<handle>，不传本地路径。

可直接复制的 MCP dry-run 调用：

    eikona.execute(action='generate', args={
      'prompt': 'Adult fictional subject, Grounded pose, mermaid side-sit with rear support: Both legs bend and gather to one side of the body, one thigh angling forward while the other leg folds behind, the calves lying close together. Both arms reach behind the body, palms pressing the ground, elbows almost straight. The chest lifts upward and the waist arches slightly back; the head rises and turns toward the upper side. Weight rests mainly on the hips and both hands, the body tracing an S-line from lifted chest through arched waist to legs spreading sideways. Front three-quarter camera view from frame-left at eye level, full-body vertical portrait, the subject remains in the same seated position. The subject wears dark indigo hanfu robe, wide sash, layered flowing sleeves, historical Chinese costume, restrained fabric texture, neutral studio background, accurate anatomy, clear hands, no text, no watermark.',
      'model_ref': 'aistarslab:gpt-image-2.5-sunburst',
      'use_channels': ['aistarslab-low'],
      'aspect': '3:4',
      'size': 'auto',
      'provider_options': {'aistarslab_quality': '1K'},
      'idempotency_key': 'pose-costume-compile-20261121-01',
      'execution_mode': 'dry_run'
    })

本次 MCP 实测返回摘要：

    {
      "action": "generate",
      "status": "success",
      "run_id": "run_submit_b06db1bef22a41b31ea48eaecdc32362",
      "status_detail": "dry_run",
      "model_ref": "aistarslab:gpt-image-2.5-sunburst",
      "use_channels": ["aistarslab-low"],
      "effective_aspect": "3:4",
      "effective_size": "1K",
      "estimated_usd": 0.1,
      "allowed_actions": ["wait", "inspect"]
    }

这是成功的本地 dry-run，锁定了 3:4、1K、aistarslab-low，没有提交真实 Provider 生成，不把 dry-run 说成图片产出。

## 5. 冲突、失败与退化边界

| 情况 | 处理 |
| --- | --- |
| 「古装」与「运动鞋」同时出现 | 古装大类先决定结构；运动鞋若为硬性标签则标记 wardrobe_conflict 并停止，不悄悄拼接 |
| angle 缺失 | 默认 front，写入 angle_defaulted=true |
| 中文标签无对应 prompt_keywords | 只能人工筛选，返回 compile_blocked: missing_prompt_keywords |
| 姿势中文名无英文片段 | 不重新翻译，返回 compile_blocked: missing_pose_fragment |
| front 与 rear 同时要求 | 拒绝单图，拆为独立 view prompt 或改成 three_quarter |
| high_angle 与 low_angle 同时要求 | 拒绝并要求选择一个高度轴 |
| 换服装但保持姿势/角度 | 只替换 prompt_keywords 与 style clause，保留 pose_code、camera clause、aspect |
| Eikona UNSUPPORTED_CAPABILITY | 保留原 model/channel/idempotency identity，按原始阻塞信息对账，不自动换通道或比例 |
| MCP 提交结果未知 | 不重发，使用原 run_id 的 wait/inspect 对账 |

编译器只负责结构和提示词，不承诺 Provider 图像质量、素材授权、费用批准或最终构图验收。
