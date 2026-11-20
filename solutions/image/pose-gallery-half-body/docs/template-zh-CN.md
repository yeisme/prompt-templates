# 半身姿势维度模板族

> 人工审阅译文。编译与 Agent 投递以 ../prompts/main.en.md 为准；本文件不注册为模板、不进入 catalog，也不参与编译。

该模板族对应姿势源数据的结构维度，不包含原图、缩略图、预览图、原图 URL 或原始 JSON。

## 中文骨架

{subject} 使用 {pose_system} 的 {pose_category} 姿势，姿势名称为 {pose_name}，姿势编号为 {pose_code}，从 {angle} 视角观察。

angle 是镜头/视角变体，对应资产模型的视角层。pose_system 与 pose_category 是可筛选的结构轴。

## 审阅边界

只使用维度和命名规则。rights 为 internal，源仓库的图片和 data 原始数据不随模板分发。
