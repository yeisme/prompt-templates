# Drama Recipe v1 conformance projection

这份对照表把现有 promptrepo.recipe.v0.1 文件投影成 DramaRecipeDescriptor v1 的可审阅视图。它不改写三个既有 Recipe 的 exact ref、step id、binding 或 digest，也不把模板编译当成领域产物。

## 兼容投影规则

| v1 字段 | 投影来源 | 缺失时的结果 |
|---|---|---|
| id、version、maturity、scenario | Recipe 根字段、现有文档和 solution metadata | unknown |
| steps[].ref、role、depends_on、bindings | 既有 Recipe JSON 原样读取 | 结构校验失败 |
| stage_id、artifact_kind | 稳定步骤映射 | 不按目录名推断 |
| input_contract、output_contract | exact ref 对应的 main.en.json 或 role contract | needs_contract |
| owner、gates、handoffs | owner 与格式门禁矩阵 | needs_owner 或 unknown |
| invalidation、recovery | 上游 revision/digest 与 owner 状态规则 | unknown，必须 reconcile |
| side_effect_policy、execution_modes | 本 change 的设计合同 | 未冻结 unattended policy 时只能 preview 或 assisted_batch |

promptrepo.recipe.v0.1 的旧消费者继续读取原有 id、steps、ref、role、depends_on 和 bindings。v1 只读投影不写回 recipe JSON。scripts/check_drama_recipe_contract.py 会对 exact ref、合同文件、DAG、step output 来源和目标 input 名称做 provider-free 检查。

## 三条 proof-slice 对照表

### 漫剧 drama-proof-slice-manga-v1

| step | exact ref | contract | step output | stage / artifact | owner | gate |
|---|---|---|---|---|---|---|
| format | writing/ai-drama-format-strategy@1.0.0?locale=en | contracts/main.en.json | — | format / format_contract | Auctra | format decision；originality decision |
| story | writing/ai-drama-story-architecture@1.0.0?locale=en | contracts/main.en.json | format_contract_json ← format | story / story_context | Auctra | accepted format contract |
| character | writing/ai-drama-character-engine@1.0.0?locale=en | contracts/main.en.json | story_context_json ← story | character / character_engine_projection | Auctra | character context |
| scene | writing/ai-drama-scene-writing@1.0.0?locale=en | contracts/main.en.json | canon_snapshot_json ← character；scene_contract_json ← story | scene / scene_candidate | Auctra | accepted scene projection |
| storyboard | video/ai-drama-storyboard-breakdown@1.0.0?locale=en | contracts/main.en.json | direction ← scene | storyboard / storyboard_semantic_plan | Scaena | panel rhythm；subtitle/SFX；screen direction |
| review | writing/ai-drama-critic-review@1.0.0?locale=en | contracts/main.en.json | candidate_json ← storyboard | review / review_candidate | Auctra | same comparison class；human review |

### 竖屏短剧 drama-proof-slice-vertical-v1

| step | exact ref | contract | step output | stage / artifact | owner | gate |
|---|---|---|---|---|---|---|
| format | writing/ai-drama-format-strategy@1.0.0?locale=en | contracts/main.en.json | — | format / format_contract | Auctra | format decision；originality decision |
| story | writing/ai-drama-story-architecture@1.0.0?locale=en | contracts/main.en.json | format_contract_json ← format | story / story_context | Auctra | accepted format contract |
| character | writing/ai-drama-character-engine@1.0.0?locale=en | contracts/main.en.json | story_context_json ← story | character / character_engine_projection | Auctra | character context |
| dialogue | writing/ai-drama-dialogue-engine@1.0.0?locale=en | contracts/main.en.json | character_engine_json ← character | dialogue / dialogue_constraints | Auctra | character voice；knowledge boundary |
| scene | writing/ai-drama-scene-writing@1.0.0?locale=en | contracts/main.en.json | canon_snapshot_json ← character；scene_contract_json ← story；style_constraints_json ← dialogue | scene / scene_candidate | Auctra | accepted scene projection |
| storyboard | video/ai-drama-storyboard-breakdown@1.0.0?locale=en | contracts/main.en.json | direction ← scene | storyboard / storyboard_semantic_plan | Scaena | 9:16 readability；single-shot primary action；ending hook |
| review | writing/ai-drama-critic-review@1.0.0?locale=en | contracts/main.en.json | candidate_json ← storyboard | review / review_candidate | Auctra | same comparison class；human review |

### 音频剧 drama-proof-slice-audio-v1

| step | exact ref | contract | step output | stage / artifact | owner | gate |
|---|---|---|---|---|---|---|
| format | writing/ai-drama-format-strategy@1.0.0?locale=en | contracts/main.en.json | — | format / format_contract | Auctra | format decision；originality decision |
| story | writing/ai-drama-story-architecture@1.0.0?locale=en | contracts/main.en.json | format_contract_json ← format | story / story_context | Auctra | accepted format contract |
| character | writing/ai-drama-character-engine@1.0.0?locale=en | contracts/main.en.json | story_context_json ← story | character / character_engine_projection | Auctra | character context |
| dialogue | writing/ai-drama-dialogue-engine@1.0.0?locale=en | contracts/main.en.json | character_engine_json ← character | dialogue / dialogue_constraints | Auctra | speaker knowledge boundary |
| audio-episode | audio/ai-drama-audio-episode@1.0.0?locale=en | contracts/main.en.json | character_and_dialogue_json ← dialogue；story_context_json ← story | audio-episode / audio_episode_semantic_plan | Sonora | picture-off comprehension；Dialogue Live Test |
| review | writing/ai-drama-critic-review@1.0.0?locale=en | contracts/main.en.json | candidate_json ← audio-episode | review / review_candidate | Auctra | same comparison class；human review |

当前三个文件都保留 promptrepo.recipe.v0.1，且 Registry validate 可以解析 exact ref 和 DAG。审计脚本会把尚未有完整目标 contract binding 的投影标记为 needs_contract。needs_contract 和 semantic_alignment_only 都不等于 exact，也不等于 Owner acceptance、Provider execution、生产发布或正式成熟度。

## 失效与恢复

- 上游 template、contract、recipe、canon、rights 或 Owner capability 的 revision/digest 改变时，直接下游标记 stale 或 needs_recompute，不静默绑定最新版本。
- UNKNOWN、Owner 不可达和 contract 不足保留 provider-free proposal 与 refs，进入 reconcile、needs_owner 或 planned，不以普通 retry 伪装成功。
- 最小恢复点是最近一个仍有真实 step_output 的前序 step。重新编译 Prompt Bundle 不能补造缺失的领域产物。
- side_effect_policy 分为 compile、owner_write、paid_generation、acceptance、publish。本仓只证明 compile 语义和静态 conformance，Provider、费用、Owner 写入、接受与发布继续由外部 owner 负责。

## 验证

python3 scripts/check_drama_recipe_contract.py 及三条 Registry prompt recipe validate --json 命令只读取模板、合同和 recipe 文件，不调用 Provider，不执行真实生成，不接受领域产物，也不创建 immutable release。
