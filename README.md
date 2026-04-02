# kk

一个面向新人的最小可用项目骨架，目标是让新同学可以在 30 分钟内完成：

1. 拉取代码
2. 本地运行
3. 运行测试
4. 提交第一个 PR

## 快速开始

### 1) 环境要求
- Python 3.10+

### 2) 本地运行
```bash
bash scripts/dev.sh
```

### 3) 运行测试
```bash
bash scripts/test.sh
```

### 4) 代码检查
```bash
bash scripts/lint.sh
```

## 目录说明
- `src/`：业务代码
- `tests/`：测试代码
- `docs/`：项目文档与设计决策
- `scripts/`：本地开发脚本
- `.github/workflows/`：CI 配置

## 开发流程（建议）
1. 从主分支切出功能分支
2. 小步提交，保持 PR 可审查
3. 提交前执行 `test` 与 `lint`
4. 在 PR 描述中写清动机、方案、风险与验证

更多细节请查看：
- `CONTRIBUTING.md`
- `ARCHITECTURE.md`
- `docs/onboarding.md`
