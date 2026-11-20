# Eikona Human Realtexture Asset

这是一个 Eikona 真人写实资产的 provider-neutral Prompt solution，版本 `1.0.0-beta.1`，成熟度 `exploratory`，仅用于 preview 与人工审阅。

## Promptrepo exact ref

```text
promptrepo://official/image/eikona-human-realtexture@1.0.0-beta.1?locale=en
```

## 输入要点

- `reference_face`：参考脸与锁脸范围。
- `body_shape`：蜜桃型身形的肩/胸廓/腰/胯/臀/腿/重心拆解。
- `texture_groups`：六组质感片段中的选择。
- `camera`、`foreground`、`scene`、`lighting`：相机、前景、场景与光色参数。
- `run_id`：批次结果索引键。
- `negative_face_identity`、`negative_body_anatomy`、`negative_artificial_texture`、`negative_studio_contamination`：四类坏词黑名单。

## Preview

在模板仓库中执行：

```bash
(cd backend-server/template-registry && go run ./cmd/template-registry prompt inspect --project ../../data/yeisme-prompt-templates --ref 'promptrepo://official/image/eikona-human-realtexture@1.0.0-beta.1?locale=en' --role main --json)
```

`inspect` 可证明 solution/role/template contract 可被 promptrepo 读取；它不执行真实生成。真实出图、结果恢复与资产归档遵循 Eikona owner 的独立门禁。
