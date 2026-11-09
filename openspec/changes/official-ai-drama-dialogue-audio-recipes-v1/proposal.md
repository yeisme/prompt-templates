# 做剧对白、音频剧模板与 Recipe

## Why

现有做剧矩阵已经有形态、故事、人物、分集、场景和镜头角色，但对白 Live Test 与音频剧 episode-level 声音叙事仍缺少独立可编译模板；不同做剧场景也缺少可复用 recipe 入口。

## What Changes

- 新增 `writing/ai-drama-dialogue-engine@1.0.0`，输出人物声音、轮次、潜台词、知识边界和 Dialogue Live Test 语义提案。
- 新增 `audio/ai-drama-audio-episode@1.0.0`，输出关画理解、场景声音图、静默/节奏、声音角色和混音意图提案。
- 新增竖屏、漫剧、电影化场景、音频剧、品牌微短剧五条 recipe。
- 所有新增内容保持 `rights=internal`、`maturity=exploratory`，不执行 Provider、不写 canonical owner 状态。

## Non-goals

不生成声音或视频、不选择 Provider/voice asset、不接受剧本或资产、不提升 production readiness。