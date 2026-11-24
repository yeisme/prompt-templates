# drama-recipe-contract Specification

## Purpose
TBD - created by archiving change official-drama-recipe-contract-v1. Update Purpose after archive.
## Requirements
### Requirement: Recipe MUST be a provider-free semantic DAG

每个做剧 Recipe SHALL 表达 exact template ref、step dependency 和 step output binding。Recipe MUST NOT 调用 Provider、接受领域产物、写入 canonical state 或把编译出的 Prompt Bundle 冒充为上游结果。

#### Scenario: 漫剧 proof slice

- **WHEN** 系统解析 `drama-proof-slice-manga-v1`
- **THEN** SHALL 验证 format → story → character → scene → storyboard → review 的 DAG 无环且每个 ref 可解析
- **AND** storyboard MUST 只接收前序真实 scene output，不得接收 scene template 的编译正文作为结果

### Requirement: Every step MUST declare stage and artifact semantics

每个 step SHALL 能确定性解析为 stage、input contract、output artifact、canonical/proposal owner、接受门和下一动作。缺失字段 MUST 返回 `unknown`、`needs_contract` 或 `needs_owner`，不得由目录名称推断。

#### Scenario: 未声明 Owner 的步骤

- **WHEN** Recipe step 存在 exact ref 但没有可验证的 Owner role contract
- **THEN** validator SHALL 返回 `needs_owner`
- **AND** Recipe MUST NOT 被标记为 executable 或 production-ready

### Requirement: Input bindings MUST conform to the target contract

每个 `step_output` binding SHALL 引用已存在的前序 output，并 SHALL 能被目标 Template contract 的 input 接受。contract、role、locale 或 digest 不匹配时 MUST 返回 reason code。

#### Scenario: format 输出进入 story

- **WHEN** format step 的 `format_contract_json` 作为 story step 的输入
- **THEN** validator SHALL 检查 output projection 与 story contract input 的语义和类型兼容
- **AND** 不得要求用户重复填写已经被接受的 format contract

### Requirement: Proof-slice recipes MUST preserve their format-specific gates

竖屏、漫剧和音频 Recipe SHALL 保留各自格式门禁，不得使用一个通用模板结果替换格式特定检查。

#### Scenario: 音频剧 proof slice

- **WHEN** 系统解析 `drama-proof-slice-audio-v1`
- **THEN** SHALL 要求 picture-off comprehension、speaker knowledge boundary 和 Dialogue Live Test 的 review evidence
- **AND** audio template compile MUST NOT 被报告为 Sonora provider execution 或 final mix acceptance

### Requirement: Recipe execution modes MUST be explicit

Recipe SHALL 区分 `preview`、`assisted_batch` 和 `unattended_batch`。默认只能进入 preview 或 assisted_batch；unattended_batch MUST 具有独立的预算、权限、质量阈值和异常策略。

#### Scenario: 用户要求自动跑完整 Recipe

- **WHEN** 当前 Recipe 没有冻结 unattended policy
- **THEN** 系统 SHALL 返回 `needs_decision` 或 `planned`
- **AND** 不得因为用户说“继续”而执行付费生成或 Owner acceptance

### Requirement: Upstream revision changes MUST invalidate dependent steps

Recipe SHALL 声明 template/contract/recipe digest、canon revision、rights revision 和 Owner capability 作为依赖。任一直接依赖变化 MUST 将下游 artifact 标记为 stale 或要求重新解析。

#### Scenario: 角色版本变化

- **WHEN** character output revision 变化
- **THEN** dialogue、scene、storyboard 或 audio 下游候选 SHALL 进入 stale/needs_recompute
- **AND** 系统 MUST NOT 静默绑定“最新版本”继续执行

### Requirement: Recovery MUST be bounded and owner-aware

失败、UNKNOWN 和 stale 必须声明最小回退 step、是否允许 retry、是否需要 reconcile 和目标 Owner。UNKNOWN MUST 走 reconcile，不能被普通 retry 伪装为失败成功。

#### Scenario: Owner 暂不可用

- **WHEN** Scaena 或 Sonora Owner 不可达
- **THEN** Recipe SHALL 保留已生成的 provider-free proposal 和 refs
- **AND** 将后续 step 标为 `unavailable`、`needs_owner` 或 `planned`，不得报告完整链路成功

### Requirement: Recipe maturity MUST remain separate from production readiness

所有现有做剧 Recipe 在未完成内容评审、Owner conformance、人工接受和真实执行验证前 SHALL 保持 `exploratory`。catalog、compile 或 bundle verify 通过不得自动晋升 maturity。

#### Scenario: catalog validate 通过

- **WHEN** Recipe 通过 JSON、catalog 和 provider-free compile 校验
- **THEN** 系统 MAY 报告 semantic conformance
- **AND** MUST NOT 报告生产可用、Provider 接通或已发布

### Requirement: Existing exact refs MUST remain compatible

新合同 SHALL 以 additive projection、validator 或新版本 Recipe 接入。已发布 Recipe 不得原地修改 digest、输入合同、role 或 exact ref；旧消费者遇到未知可选字段时 SHALL 继续读取。

#### Scenario: 旧消费者读取 descriptor 字段

- **WHEN** 旧消费者遇到未知可选 Recipe descriptor 字段
- **THEN** SHALL 保持原有 step/ref/binding 行为
- **AND** 未知必需 capability 必须返回 `needs_contract` 或 incompatible
