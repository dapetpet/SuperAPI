# Tasks

- [x] Task 1: 初始化项目基础架构
  - [x] SubTask 1.1: 搭建服务端基础框架（如使用 Node.js/Express 或 FastAPI/Python），配置数据库连接（SQLite 用于 MVP）。
  - [x] SubTask 1.2: 搭建前端 Web UI 框架（如 React/Vue，使用 Tailwind CSS 或 UI 组件库）。
  - [x] SubTask 1.3: 配置项目的本地一键启动脚本（如 docker-compose 或启动脚本）。

- [x] Task 2: 实现核心业务实体管理 (CRUD)
  - [x] SubTask 2.1: 实现 Provider（供应商）与 Model（模型）的数据库模型及增删改查 API。
  - [x] SubTask 2.2: 实现 Project（项目）与 API Key 的管理 API。
  - [x] SubTask 2.3: 实现 Routing Policy（路由策略）的管理 API。

- [x] Task 3: 实现统一调用 API 与模型路由器
  - [x] SubTask 3.1: 开发兼容 OpenAI 格式的 `/v1/chat/completions` 接口。
  - [x] SubTask 3.2: 实现请求鉴权中间件（校验 API Key）。
  - [x] SubTask 3.3: 实现基于规则的路由器（根据输入长度等选择模型）。
  - [x] SubTask 3.4: 实现对不同 Provider 的 API 请求转发及响应处理（包括流式 SSE 支持）。
  - [x] SubTask 3.5: 实现 Fallback 机制，主模型失败时自动重试备选模型。

- [x] Task 4: 实现观测、日志与统计功能
  - [x] SubTask 4.1: 在请求链路中生成并传递 traceId，记录完整请求响应日志（可脱敏处理）。
  - [x] SubTask 4.2: 估算并记录 Token 消耗、成本及请求耗时。
  - [x] SubTask 4.3: 实现统计数据聚合接口（调用量、成功率、P95 延迟、成本等），供 Dashboard 使用。

- [x] Task 5: 开发 Web 管理后台 UI
  - [x] SubTask 5.1: 实现简单的管理员登录鉴权页面。
  - [x] SubTask 5.2: 开发 Provider 与 Model 管理页面。
  - [x] SubTask 5.3: 开发路由策略配置与 API Key 管理页面。
  - [x] SubTask 5.4: 开发日志查看、检索与回放详情页面。
  - [x] SubTask 5.5: 开发 Dashboard 仪表盘页面。

# Task Dependencies
- [Task 2] depends on [Task 1]
- [Task 3] depends on [Task 2]
- [Task 4] depends on [Task 3]
- [Task 5] depends on [Task 2, Task 4]
