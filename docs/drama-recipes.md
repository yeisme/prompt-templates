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