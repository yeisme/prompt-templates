# 季节穿搭服装维度模板族

> 人工审阅译文。编译与 Agent 投递以 ../prompts/main.en.md 为准；本文件不注册为模板、不进入 catalog，也不参与编译。

该模板族对应服装源数据的分类、服装名称、中文标签和英文关键词结构，不包含原图、缩略图、预览图、原图 URL 或原始 JSON。

## 中文骨架

{subject} 穿着 {wardrobe_category} 的 {garment_name}。中文审阅标签为 {style_tags}，英文关键词片段为 {prompt_keywords}。风格变体为 {style_variant}，视角为 {view_angle}。

## 审阅边界

中文标签用于筛选和人工审阅，英文关键词用于模型提示片段。rights 为 internal，源仓库的图片和 data 原始数据不随模板分发。
