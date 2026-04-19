# LLM API Gateway Spec

## Why
用户拥有多个大模型供应商 API（含自建模型），需要一个统一的对外 API 以便应用无痛接入。同时需要根据任务复杂度、成本、延迟等策略自动选择模型，并具备失败降级能力，辅以 Web UI 进行配置、监控和排错。

## What Changes
- 实现统一的对外模型调用 API（兼容 OpenAI 接口风格，支持流式和非流式）。
- 实现模型路由器，支持基于规则（输入长度、预算、供应商健康状态等）的自动路由和 fallback 机制。
- 实现 Web 管理后台，提供 Provider、Model、路由策略、API Key、日志与回放、仪表盘等管理功能。
- 实现请求链路观测与统计闭环（traceId 贯穿，记录成本、耗时、状态等）。

## Impact
- Affected specs: 统一 API 代理、智能路由调度、管理后台监控。
- Affected code: 全新项目，包含服务端（API 与路由逻辑）、前端（管理后台 UI）、数据库（存储配置与日志）。

## ADDED Requirements
### Requirement: 统一模型调用 API
系统应提供兼容 OpenAI 风格的聊天补全接口，支持通过 API Key 鉴权。
#### Scenario: 成功路由请求
- **WHEN** 客户端发送带有合法 API Key 的对话补全请求
- **THEN** 系统根据路由策略选择合适的模型，转发请求，并返回兼容 OpenAI 格式的响应（包含流式支持）。

### Requirement: 智能模型路由与降级
系统应根据输入特征和策略自动选择模型，并在主模型失败时自动切换备用模型。
#### Scenario: 自动降级 (Fallback)
- **WHEN** 选定的高级模型调用超时或返回 5xx 错误
- **THEN** 系统自动使用配置的备用模型（如便宜模型）重试，并在日志中记录 fallback 过程。

### Requirement: 可视化管理后台
系统应提供 Web 界面用于配置系统参数和查看日志。
#### Scenario: 配置路由策略
- **WHEN** 管理员在后台添加一条“短输入走便宜模型，长输入走高级模型”的规则
- **THEN** 规则即时生效，后续的 API 请求将根据该规则进行分发。
