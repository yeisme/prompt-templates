# AI 做剧对白引擎

把人物引擎、场景/分集合约与知识边界整理为可审阅的对白语义提案：声音规则、轮次策略、潜台词、信息释放和 Dialogue Live Test。模板只输出规划语义，不写最终台词、不写 canonical 状态，也不执行 Provider。

## 适用范围

- **方案**：`writing/ai-drama-dialogue-engine@1.0.0`
- **角色**：`main`
- **编译 locale**：`en`
- **中文文件**：`template-zh-CN.md`，仅供人工审阅
- **成熟度**：`exploratory`
- **消费者**：写作/对白审阅流程；实际剧本写入和接受由消费方 owner 负责

## 输入

| 字段 | 类型 | 用途 |
| --- | --- | --- |
| `character_engine_json` | JSON 文本 | 人物声音、动机和压力反应投影 |
| `scene_or_episode_contract_json` | JSON 文本 | 场景或分集目标、节拍和出口 |
| `knowledge_boundary_json` | JSON 文本 | 每个说话者已知、未知和不可知内容 |
| `voice_constraints_json` | JSON 文本 | 节奏、词汇、禁用表达等声音约束 |
| `dialogue_language` | BCP 47 字符串 | 对白使用的语言 |
| `task_delta_json` | JSON 文本 | 本轮范围、保留项和需解决的问题 |
| `output_schema_version` | 固定 enum | `ai-drama-dialogue-engine-semantic-output-v1` |

所有 JSON 输入都是字符串形式。示例使用虚构的旧车站来说明字段形状；真实资料由上游 owner 提供并由人确认。

## 输出

只允许以下字段：`voice_rules`、`turn_strategy`、`subtext_map`、`information_release_order`、`knowledge_boundary_checks`、`dialogue_live_test`、`unresolved_voice_questions`、`findings`、`bounded_next_actions`、`uncertainty`。

输出是语义提案，不是最终对白。不得出现 canonical refs、digests、accepted/provider/credential/tool/chain-of-thought 字段。Dialogue Live Test 若失败或未执行，必须如实保留 `failed` 或 `unknown`。

## 人工审阅清单

1. 每个轮次都有说话者目标和压力变化，而不是向观众解释背景。
2. 每个说话者只使用知识边界允许的信息。
3. 表层功能和潜台词分开，潜台词没有被台词直接说破。
4. 声音规则能支持关闭画面朗读检查，且不复制指定创作者风格。
5. 信息释放顺序有具体节拍或反应依据。
6. findings、bounded_next_actions 和 uncertainty 诚实反映失败或缺失证据。

本方案 provider-free；编译、合同检查和 fixture 检查不等于剧本接受、配音或发布。
