# Architecture Overview

## 当前结构

- `src/main.py`：程序入口（示例）
- `tests/test_smoke.py`：最小烟雾测试
- `scripts/*.sh`：开发、测试、检查脚本

## 模块边界（建议）
后续可按职责扩展为：
1. `src/api/`：接口层（输入适配）
2. `src/services/`：业务层（规则与编排）
3. `src/repositories/`：数据访问层
4. `src/models/`：领域模型

## 数据流（建议）
`API -> Service -> Repository -> DB/External`

## 设计原则
- 单一职责：每个模块只做一件事
- 依赖反转：上层依赖抽象，不依赖实现
- 可测试性：业务逻辑尽量无副作用，便于单测
