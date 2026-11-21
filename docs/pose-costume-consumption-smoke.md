# 姿势与服装模板可消费 Smoke

日期：2026-11-21  
范围：solutions/image/pose-gallery-*、solutions/image/costume-gallery-*  
目标：证明模板可以从 catalog 检索、经过仓库 Template Registry CLI 编译、导出可复制 prompt，并记录冲突输入的真实行为。

本次没有调用真实生图 API，也没有提交 Eikona 生成。仓库编译器返回的 provider_calls 是 0，导出状态为 execution_state: not_executed。

## 1. 可复制执行入口

在模板仓库根目录执行：

    cd /home/yeshugen/workplace/yeisme-agent/data/yeisme-prompt-templates
    python3 scripts/pose-costume-smoke.py

脚本使用仓库维护工具的源码入口，不依赖全局二进制：

    TEMPLATE_REGISTRY_ROOT=/home/yeshugen/workplace/yeisme-agent/backend-server/template-registry
    go run ./cmd/template-registry

脚本调用 prompt list、prompt session create、prompt session update、prompt session confirm、prompt compile 和 prompt export。每个 session 都以当前 revision 更新和显式 decision ref 确认，最后把临时导出文件删除，工作树不留下编译产物。

## 2. catalog 检索真实输出

姿势检索命令：

    cd /home/yeshugen/workplace/yeisme-agent/backend-server/template-registry
    go run ./cmd/template-registry prompt list --project /home/yeshugen/workplace/yeisme-agent/data/yeisme-prompt-templates --tag asset:pose --json

本次真实输出的关键字段：

    {
      "status": "success",
      "summary": "1 repositories; 4 solutions; 4 roles; 4 documents matched.",
      "facts": {"documents": 4, "entries": 4, "solutions": 4},
      "first_solution": "image/pose-gallery-full-body",
      "first_ref": "promptrepo://official/image/pose-gallery-full-body@1.0.0?locale=en&kind=template&role=main",
      "first_tags": ["artifact:pose_prompt", "asset:pose", "category:image", "job:compile", "modality:image", "view:angle"]
    }

本次 asset:pose 返回 4 条，第一条是 image/pose-gallery-full-body。完整匹配 ID 为：

    image/pose-gallery-full-body
    image/pose-gallery-group
    image/pose-gallery-half-body
    image/pose-gallery-seated

服装检索命令：

    cd /home/yeshugen/workplace/yeisme-agent/backend-server/template-registry
    go run ./cmd/template-registry prompt list --project /home/yeshugen/workplace/yeisme-agent/data/yeisme-prompt-templates --tag asset:costume --json

本次真实输出的关键字段：

    {
      "status": "success",
      "summary": "1 repositories; 4 solutions; 4 roles; 4 documents matched.",
      "facts": {"documents": 4, "entries": 4, "solutions": 4},
      "first_solution": "image/costume-gallery-anime",
      "first_ref": "promptrepo://official/image/costume-gallery-anime@1.0.0?locale=en&kind=template&role=main",
      "first_tags": ["artifact:costume_prompt", "asset:costume", "category:image", "job:compile", "modality:image", "view:angle"]
    }

本次 asset:costume 返回 4 条，第一条是 image/costume-gallery-anime。指定的 costume-gallery-seasonal 在返回的第 3 条，使用稳定 ref 精确编译。

完整匹配 ID 为：

    image/costume-gallery-anime
    image/costume-gallery-historical
    image/costume-gallery-seasonal
    image/costume-gallery-secondary-style

## 3. 真实编译脚本与结果

脚本路径：scripts/pose-costume-smoke.py。

它对两个指定 ref 真实执行完整流程：创建本地 session 并 pin exact template ref，使用 session update 写入字段，使用 session confirm 提供 decision ref 并确认字段，使用 prompt compile 编译，使用 prompt export --mode prompt 导出并读取最终正文。

姿势模板真实 compile/export 返回：

    status=success
    provider_calls=0
    stale=false
    ready_steps=[main]
    digest=sha256:e69d1a62fe0837a340e06e14c58ad51731e8f2d066eec36a71c5ffd246121b27
    export.mode=prompt
    export.execution_state=not_executed

姿势模板导出的实际正文为：

    # Pose dimension family

    Compile one provider-neutral image prompt fragment from a structured pose record. The source library is represented only by its dimensions and naming pattern. Do not request or reproduce source thumbnails, preview images, original image URLs, or raw source records.

    ## Subject and pose

    adult fictional subject, using the full-body single-person standing pose family. The pose is S-curve standing pose (source pose code P001), viewed from the front camera angle.

    ## Composition

    Keep the selected body-scope family stable, preserve the requested camera/view angle as a separate variable, and leave the subject readable in the frame. Bind English for the surrounding description and keep the supplied pose name unchanged when it is a Chinese source label.

    ## Self-check

    - pose_system, pose_category, angle, pose_name, and pose_code are all bound.
    - The angle is a view/camera variant, not a replacement for the pose category.
    - No source image URL, thumbnail, or raw source row is included.

服装模板真实 compile/export 返回：

    status=success
    provider_calls=0
    stale=false
    ready_steps=[main]
    digest=sha256:8828d16d6c38dd192dd722d1d0026ea90b0f5dd96eaec6ba6b061b4ac37b21a8
    export.mode=prompt
    export.execution_state=not_executed

服装模板导出的实际正文中，输入已经进入 Wardrobe 段：

    adult fictional subject wears a seasonal outfit: lightweight trench coat and tapered trousers. Review facets: 春季, 通勤, 米色, 长风衣. Model-facing prompt fragment: sand beige trench coat, tapered trousers, leather ankle boots.

## 4. 三档可复制配方

下面三档的字段来自本次脚本真实编译。姿势层和服装层从实际导出正文抽取后组合为消费方传给图像模型的最终 prompt。

### (a) 单姿势

输入：

    {
      "pose_code": "P001",
      "pose_category": "standing",
      "pose_system": "full-body single-person",
      "pose_name": "S-curve standing pose",
      "angle": "front",
      "subject": "adult fictional subject"
    }

最终 prompt：

    adult fictional subject, using the full-body single-person standing pose family. The pose is S-curve standing pose (source pose code P001), viewed from the front camera angle.

### (b) 姿势 + 服装

输入：

    {
      "pose_code": "P001",
      "pose_category": "standing",
      "pose_system": "full-body single-person",
      "pose_name": "S-curve standing pose",
      "angle": "front",
      "costume_id": "costume-gallery-seasonal",
      "wardrobe_category": "seasonal",
      "garment_name": "lightweight trench coat and tapered trousers",
      "style_tags": "春季, 通勤, 米色, 长风衣",
      "prompt_keywords": "sand beige trench coat, tapered trousers, leather ankle boots",
      "style_variant": "seasonal-default",
      "subject": "adult fictional subject"
    }

完整 prompt：

    adult fictional subject, using the full-body single-person standing pose family. The pose is S-curve standing pose (source pose code P001), viewed from the front camera angle. adult fictional subject wears a seasonal outfit: lightweight trench coat and tapered trousers. Review facets: 春季, 通勤, 米色, 长风衣. Model-facing prompt fragment: sand beige trench coat, tapered trousers, leather ankle boots.

这就是本任务要求回报的 (b) 完整 prompt，可以直接复制到 Eikona 的 prompt 字段。英文服装关键词来自 costume-gallery-seasonal 的 prompt_keywords，中文标签保留给审阅，不再次翻译。

### (c) 姿势 + 服装 + 风格变体

输入：

    {
      "pose_code": "P001",
      "angle": "front",
      "costume_id": "costume-gallery-seasonal",
      "style_variant": "moonlit ink-wash editorial"
    }

完整 prompt：

    adult fictional subject, using the full-body single-person standing pose family. The pose is S-curve standing pose (source pose code P001), viewed from the front camera angle. adult fictional subject wears a seasonal outfit: lightweight trench coat and tapered trousers. Review facets: 春季, 通勤, 米色, 长风衣. Model-facing prompt fragment: sand beige trench coat, tapered trousers, leather ankle boots. Style variant: moonlit ink-wash editorial.

风格变体只追加风格句。姿势、服装、角度和主体保持不变。

## 5. Eikona 调用形态（只写不调）

下面是 (b) prompt 的 Eikona MCP 调用形态。本次没有执行它：

    eikona.execute(
        action='generate',
        args={
            'prompt': 'adult fictional subject, using the full-body single-person standing pose family. The pose is S-curve standing pose (source pose code P001), viewed from the front camera angle. adult fictional subject wears a seasonal outfit: lightweight trench coat and tapered trousers. Review facets: 春季, 通勤, 米色, 长风衣. Model-facing prompt fragment: sand beige trench coat, tapered trousers, leather ankle boots.',
            'model_ref': 'aistarslab:gpt-image-2.5-sunburst',
            'use_channels': ['aistarslab-low'],
            'aspect': '3:4',
            'size': 'auto',
            'provider_options': {'aistarslab_quality': '1K'},
            'idempotency_key': 'pose-costume-consumption-smoke-20261121-b',
        },
    )

model_ref、use_channels、aspect 都显式写出。s101 直连 api.openai.com 不通，图生图须走 aistarslab-low 或 aistarslab-max。本任务不调用真实生图 API。

## 6. 标签冲突真实行为

冲突输入使用同一个真实 costume-gallery-seasonal 编译器，但把服装类别写成 historical、标签写成“古装, 运动鞋”，英文关键词写成 historical robe, white athletic sneakers。

脚本真实输出：

    status=success
    provider_calls=0
    stale=false
    compiler_behavior=compiled_without_conflict_rejection

冲突模板实际输出的 Wardrobe 段：

    adult fictional subject wears a historical outfit: historical robe with sports shoes. Review facets: 古装, 运动鞋. Model-facing prompt fragment: historical robe, white athletic sneakers.

结论是仓库 Template Registry 编译器只做字段绑定和正文渲染，不自动判断“古装 + 运动鞋”的语义冲突，也不替换或删除任一标签。冲突检查必须由消费方或后续领域编译器执行。这个结论由本轮 scripts/pose-costume-smoke.py 的真实 status=success 与实际输出支撑。

## 7. 验证边界

- 模板可被 catalog 真实检索，两个 tag 各返回 4 条。
- pose-gallery-full-body 与 costume-gallery-seasonal 均经过仓库 CLI 的 session、确认、compile、export 流程。
- 编译返回 provider_calls=0，没有模型调用。
- 只证明 prompt 可消费和可导出，不证明 Eikona Provider 成功、图片质量、费用批准、素材授权或最终构图。
