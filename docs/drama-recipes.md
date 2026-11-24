# 做剧 Recipe 路径

本目录的做剧 recipe 只表达模板之间的语义依赖，不执行模型、Provider、生成、接受或发布。每个前序步骤必须产生真实的 `step_output`，不能把编译出的提示词冒充为上游结果。

| Recipe | 主要场景 | 关键门禁 | Owner 交接 |
|---|---|---|---|
| `drama-proof-slice-vertical-v1` | 竖屏短剧 proof slice | 人物声音、9:16 可读性、单镜头主动作、结尾钩子 | Auctra → Scaena/Eikona |
| `drama-proof-slice-manga-v1` | 漫剧/动态漫画 | 面板节奏、字幕/SFX、有限运动、屏幕方向 | Auctra → Scaena |
| `drama-scene-package-cinematic-v1` | 电影化场景闭包 | 资产依赖、SceneGEO、连续性、声音意图、失败重构 | Auctra → Scaena/Eikona/Sonora |
| `drama-proof-slice-audio-v1` | 音频剧 proof slice | 关画理解、说话人知识边界、Dialogue Live Test | Auctra → Sonora |
| `drama-brand-microdrama-v1` | 品牌微短剧 | claim evidence、CTA 时点、权益与时长 | Auctra → Scaena/Eikona/Sonora |

所有 recipe 初始保持 exploratory；Registry compile 或 bundle verify 通过，不等于剧本 canonical、资产 production-ready、音频已混音或内容已接受。

## DramaRecipeDescriptor v1 约束

Recipe 仍只表达 provider-free 的语义 DAG，不执行模型、Provider、生成、接受、发布或领域 Owner 写入。后续 Registry projection/validator 可从现有 Recipe、Template contract 和 Owner handoff 解析以下字段：

- `stage_id`、`artifact_kind`、`owner`；
- `input_contract`、`output_contract`、`step_output` binding；
- `gates`、`handoffs`、`invalidation`、`recovery`；
- `side_effect_policy` 和 `preview|assisted_batch|unattended_batch` execution mode。

缺少可验证 Owner、role、contract 或 gate 时，结果必须标记 `needs_owner`、`needs_contract` 或 `semantic_alignment_only`，不得推断为 executable。上游 canon、template/contract/recipe digest、rights 或 Owner capability 变化时，下游候选进入 `stale` 或 `needs_recompute`；UNKNOWN 走 reconcile，不以普通 retry 冒充成功。

三条首批 conformance 链：

```text
manga:   format → story → character → scene → storyboard → review
vertical: format → story → character → dialogue → scene → storyboard → review
audio:   format → story → character → dialogue → audio-episode → review
```

详细的跨项目合同、验收和 Owner handoff 见本仓库 OpenSpec change：`official-drama-recipe-contract-v1`。

## Owner、side-effect、失效与恢复

format、story、character、dialogue、scene 和 review 是 Auctra 内容 owner 的语义步骤；storyboard 交给 Scaena 的 owner contract，audio-episode 交给 Sonora 的 owner contract。这里的 owner 是语义产物的 canonical/proposal 责任边界，不代表本仓已拥有对方的领域状态。

每条 recipe 的 side_effect_policy 需要区分 compile、owner_write、paid_generation、acceptance 和 publish。本仓只提供 provider-free compile 投影和静态 conformance。compile、catalog validate 或 bundle verify 不能被描述为 Provider execution、Owner write、内容接受或生产发布。

上游 template、contract、recipe、canon、rights 或 Owner capability 的 revision/digest 改变时，直接下游候选必须进入 stale 或 needs_recompute。UNKNOWN 或 Owner 不可达时保留已有 provider-free proposal 与 refs，进入 reconcile、needs_owner 或 planned。最小恢复点是最近一个仍有真实 step_output 的前序步骤，不能用重新编译的 Prompt Bundle 冒充领域产物。

默认 execution mode 只能是 preview 或 assisted_batch。unattended_batch 需要独立预算、权限、质量阈值和异常策略，本仓没有替它作决定。

三个 proof-slice 的 exact ref、contract、step output、stage、artifact、owner 和格式门禁对照表见 docs/drama-recipe-conformance.md。静态检查脚本会把缺少可验证目标 contract 的 projection 标为 needs_contract，不会升级为 exact。

详细的跨项目合同、验收和 Owner handoff 见本仓库 OpenSpec change：official-drama-recipe-contract-v1。
