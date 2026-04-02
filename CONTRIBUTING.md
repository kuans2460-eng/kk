# Contributing Guide

## 分支与提交
- 分支命名建议：`feature/<topic>`、`fix/<topic>`、`chore/<topic>`
- 提交信息建议：`type(scope): summary`
  - 示例：`feat(auth): add token refresh`

## Pull Request 要求
每个 PR 请包含：
1. **变更动机**：为什么要改
2. **实现方案**：怎么改的
3. **影响范围**：哪些模块受影响
4. **验证方式**：本地如何验证

## 本地检查清单
提交前至少执行：
```bash
bash scripts/test.sh
bash scripts/lint.sh
```

## 代码风格
- 优先小函数、低耦合、可测试
- 避免“顺手重构”扩大变更范围
- 复杂逻辑请补充注释与文档
