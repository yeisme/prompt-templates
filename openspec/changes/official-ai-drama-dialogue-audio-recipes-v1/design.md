# 设计

## 共享角色矩阵

对白模板承接 `character-engine` 与场景合同；音频模板承接 format/story/character/dialogue projection。二者只返回 semantic proposal，Auctra、Scaena、Sonora 负责 canonical、执行和接受。

## 语义边界

对白模板不得输出 canonical ref、voice asset、provider、credential、accepted 或 hidden reasoning。音频模板必须检查 picture-off comprehension 与 speaker knowledge boundary，并将未评估项保留为 finding/uncertainty。

## Recipe DAG

```mermaid
flowchart LR
  F[format] --> S[story]
  S --> C[character]
  C --> D[dialogue]
  D --> E[scene/audio]
  E --> V[storyboard/shot/audio]
  V --> R[review or restructure]
```

Recipe 使用 exact `locale=en` ref 和 `step_output`，不得把编译提示词当作前序实际结果。每条路径的 owner handoff、review gate 和成熟度在 `docs/drama-recipes.md` 说明。

## 回滚

删除或停用新 recipe 不影响已有 solution；新 solution 以 exact ref 独立版本存在，旧做剧模板继续可用。