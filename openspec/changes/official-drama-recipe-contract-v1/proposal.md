# 官方做剧 Recipe 合同 v1

## Why

现有五条做剧 Recipe 已能表达 exact template ref、依赖和 `step_output` binding，但尚未统一表达阶段、Owner、门禁、副作用、失效传播和恢复语义。没有这层合同，Recipe 只能证明 DAG 可读，不能证明它能安全交接给 Auctra、Scaena、Eikona 或 Sonora。

## What Changes

- 为三个首批 proof-slice Recipe 定义统一的 `DramaRecipeDescriptor v1` 语义；
- 为每个 step 增加 stage、artifact、owner、gate、side-effect、invalidation 和 recovery 的文档合同；
- 明确 Recipe 只表达语义依赖，不执行 Provider、不接受领域产物、不拥有 canonical state；
- 建立 exact ref、contract、step output 和 role compatibility 的 provider-free conformance 验收；
- 保留现有 `promptrepo.recipe.v0.1` 文件和历史消费路径，先通过投影/验证接入，不原地改写已发布 Recipe。

## Non-goals

- 不在内容仓实现 Registry 服务、Provider adapter 或领域 Owner 状态；
- 不把 JSON metadata 手写成 catalog 真源；
- 不把 exploratory Recipe 提升为生产成熟；
- 不执行真实生成、付费、发布或 race。
