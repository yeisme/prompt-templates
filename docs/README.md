# 文档导航

## 开始使用

- [安装与模板概览](../README.md)
- [使用许可](../RIGHTS.md)：先确认模板允许的使用范围。
- [视觉探索入门指南（beta）](visual-exploration/quickstart.md)：准备资料、导出提示包并检查复用结果。
- [视觉探索支持范围](visual-exploration/operations.md)
- [分类与标签](taxonomy.md)：十三类导航（含 beta 试点 3d）、namespace tags 和稳定 ID。
- [Agent 编译用基础模板（beta）](agent-consumption-beta.md)：结构化总结、会议纪要、证据研究简报三个 beta 方案与消费方式。
- [AI 做剧分镜预设](../solutions/video/ai-drama-storyboard-breakdown/docs/preset-matrix.zh-CN.md)：竖屏短剧、对白密集、漫剧和产品微短剧的分镜合同。
- [AI 做剧视觉资产预设（角色，模块化正式版）](../solutions/video/ai-drama-character-assets/docs/preset-matrix.zh-CN.md)：头/身核心、表面层、单件穿戴、预览的槽位矩阵与稳定失败码（2026-09-05 v2 晋升正式 1.0.0）。
- [AI 做剧视觉资产预设 v2（环境）](../solutions/video/ai-drama-background-assets-v2/docs/preset-matrix.zh-CN.md)：语义物件、空场景壳、环境预览的槽位矩阵与稳定失败码。

## 贡献与维护

以下文档面向模板作者和维护者，首次使用无需执行其中的维护命令。

- [内容编写](authoring.md)：solution 最小结构、Prompt 变量与质量门。
- [Locale 政策](locale-policy.md)：单语言模板、任意语言设计、locale 移除流程与视频家族 en+zh 双层约定。
- [添加图像提示词](adding-image-prompts.md)：shot spec / 风格层 / 系列变体 / 矩阵取值 / 新包的决策树与食谱。
- [添加视频提示词](adding-video-prompts.md)：实例 / Provider 兼容 / 加变量 / 新 solution 的决策树、视频生成家族表与验证闭环。
- [添加 3D 模型提示词（beta）](adding-3d-prompts.md)：3d 类别 5 个 beta solution 的决策树、taxonomy 约定、CLI 食谱与转正条件。
- [国际化](i18n.md)：`en` Agent 模板、中文人工审阅译文和旧引用兼容性。
- [发布与验证](release.md)：catalog build、validate、版本与回滚。
- [做剧 Recipe 路径](drama-recipes.md)：竖屏、漫剧、电影化场景、音频剧和品牌微短剧的语义依赖与门禁。
- [AI 做剧模块化视觉资产模板 v2](modular-visual-assets-v2.md)：共享词汇、版本/locale/rights/maturity 规则与已实现状态（provider-free 验证通过）。
- [模块化、分级 CI/CD](delivery/ci-cd.md)：quick、full、integration、release 的触发场景、真实命令和权限边界。

## 历史验证记录

以下记录仅描述标题所示日期的验证情况，不代表当前版本、发布状态或可用模型。客户使用以具体模板指南与许可为准。

- [AI 做剧官方模板测试与今日状态（2026-08-31）](ai-drama-templates-test-guide-2026-08-31.md)：离线验收、实际 preview/inspect、今日证据与已知缺口。
- [AI 做剧官方模板测试与今日状态（2026-09-02）](ai-drama-templates-test-guide-2026-09-02.md)：模块化视觉资产 v2 全量实现的 provider-free 证据与成熟度边界。

- [全库逐角色完整教程](tutorials.md)：需求提示词、字段说明、CLI/MCP 实例与失败恢复。

- [全库教程验证](tutorial-verification.md)

- [第二轮有效案例与指南验证](scenario-verification.md)
