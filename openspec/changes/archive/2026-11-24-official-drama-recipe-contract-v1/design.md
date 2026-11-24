# 设计：DramaRecipeDescriptor v1

## 边界

Recipe 是 Template Registry 的语义编排描述。它只保存 exact template ref、contract projection、step dependency 和 handoff intent，不拥有 Auctra screenplay、Scaena ProductionGraph、Eikona artifact、Sonora mix 或任何 Provider 状态。

```mermaid
flowchart LR
  F[format] --> S[story]
  S --> C[character]
  C --> D[dialogue]
  C --> N[scene]
  D --> N
  N --> B[storyboard/audio]
  B --> R[review]
  R --> H[typed owner handoff]
```

## Descriptor 语义

保持现有 `promptrepo.recipe.v0.1` 的兼容读取，新增的 v1 语义由校验器/投影解析：

- `id`、`version`、`maturity`、`scenario`；
- `input_contract`、`output_contract`；
- `steps[]`：`id`、`stage_id`、`ref`、`role`、`owner`、`depends_on`、`bindings`、`output_artifact`；
- `gates[]`：前置条件、阻断码、接受 Owner；
- `handoffs[]`：source revision、target Owner、required acceptance state；
- `invalidation[]`：上游 revision/digest 改变后的直接下游行为；
- `recovery[]`：失败、UNKNOWN、stale 时的最小恢复动作；
- `side_effect_policy`：`compile`、`owner_write`、`paid_generation`、`acceptance`、`publish`；
- `execution_modes`：`preview`、`assisted_batch`、`unattended_batch`。

Descriptor 不要求立即改变现有 Recipe JSON。第一阶段允许从现有 Recipe、Template contract 和 Owner handoff 文档生成只读投影；缺失字段必须为 `unknown`/`needs_owner`，不得推断。

## 三条首批 conformance Recipe

### 漫剧

```text
format
→ story
→ character
→ scene
→ storyboard
→ review
```

前置 gates：format decision、originality decision、character context；storyboard 需要 accepted scene projection；review 只比较同一 format/rubric 类。

### 竖屏短剧

```text
format
→ story
→ character
→ dialogue
→ scene
→ storyboard
→ review
```

除通用 gates 外，必须保留人物声音、9:16 可读性、单镜头主动作和结尾钩子检查。dialogue output 只能作为 scene 的约束投影，不自动成为 canonical voice asset。

### 音频剧

```text
format
→ story
→ character
→ dialogue
→ audio-episode
→ review
```

必须检查 picture-off comprehension、speaker knowledge boundary 和 Dialogue Live Test。audio template compile 不等于 Sonora provider execution、mix 或 acceptance。

## Step contract

每个 step 必须能回答：

- 输入来自哪个 exact ref/step output；
- 输出是 proposal、candidate 还是 handoff projection；
- canonical owner 是谁；
- 哪个 gate 才能进入下一步；
- 哪些 revision/digest 改变会使它 stale；
- 失败后回到哪一个最小 step；
- 是否产生 Provider、费用或持久化副作用。

`step_output` 只能引用前序真实语义产物，不得把编译出的 Prompt Bundle 当作前序结果。

## 校验顺序

1. JSON 结构与 recipe schema；
2. DAG 无环、step id 唯一、depends_on 存在；
3. exact ref 可解析，role 与 locale 合法；
4. 每个 binding 的 source output 存在，且目标 contract input 可接受；
5. role capability 与 consumer Owner allowlist 匹配；
6. gate、handoff、side-effect、invalidation、recovery 完整或显式 unknown；
7. provider-free inspect/validate/plan/compile；
8. 输出 `conformance_level`：`exact`、`semantic_alignment_only`、`needs_contract`、`needs_owner`。

任何一项失败都不能自动降级为可执行；必须保留 reason code。

## 版本与兼容

现有 Recipe 文件和 exact ref 保持不变。新增语义采用 descriptor/projection 或新 Recipe 版本；不得原地改写发布版本的 digest、输入合同或 role。所有 Recipe 继续标记 `exploratory`，直到内容评审、Owner conformance 和明确的生产 acceptance 另外完成。
