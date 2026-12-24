# Agent Benchmark Harness 项目任务清单

## 项目目标

做一个可演示、可复现的 **迷你配置变更风险分析 Agent + Benchmark Harness**，验证“确定性规则 + LLM 辅助分析 + 证据验证 + 硬规则兜底”的可行性。

## 总体步骤

- [x] **Step 1：项目骨架、任务 Schema、一条端到端任务**
- [x] **Step 2：规则引擎 R2/R3**
- [ ] **Step 3：Agent Runtime 完整能力**
- [ ] **Step 4：评测与报告**
- [ ] **Step 5：前端展示**
- [ ] **Step 6：README、demo、简历项目描述**

---

## Step 1：项目骨架、任务 Schema、一条端到端任务

### 任务描述

1. 创建项目目录结构。
2. 定义任务 Schema。
3. 实现一条端到端任务：
   - 加载任务
   - 构建 ChangeContext
   - 调用 Mock 工具
   - 输出风险结论
   - 生成 trace 和报告

### 验收标准

- 一条命令可以跑通一条任务。
- 输出包含：
  - 风险等级
  - 证据
  - 工具调用记录
  - 评测结果

### 状态

- [x] 目录结构
- [x] 任务 Schema
- [x] Mock 工具
- [x] Agent Runtime 最小闭环
- [x] Benchmark Harness 最小闭环
- [x] 端到端 demo

### 验证记录

运行命令：

```bash
cd agent-benchmark-harness
python3 scripts/run_demo.py
```

验证结果：

- 任务 `route_unreachable_001` 跑通
- Agent 调用了 `query_config` 和 `check_route`
- 输出风险等级 `high`
- 证据包含 `route not found`
- 评测结果 `passed: true`

### 遗留问题

- 当前 LLM 为 Mock，后续替换为真实模型。
- 当前只有一条任务，后续扩到 30-50 条。
- 当前证据验证为简化版，后续补文件/行号校验。
- 当前没有前端，Step 5 再补。
- 当前没有真实模型 API Key，Step 3 再决定是否接入。

### 下一步

- 进入 Step 2：实现 R2/R3 规则引擎。

---

## Step 2：规则引擎 R2/R3

### 任务描述

实现第一层确定性规则：

- R2：资源存活性
- R3：格式合法性

支持 PASS / WARN / BLOCK。

### 验收标准

- 规则可以独立执行。
- 规则结果可以合并。
- 规则命中后能输出证据。

### 状态

- [x] R2 资源存活性
- [x] R3 格式合法性
- [x] PASS / WARN / BLOCK
- [x] 规则结果合并
- [x] 规则证据输出
- [x] 单元测试

### 验证记录

运行命令：

```bash
cd agent-benchmark-harness
python3 -m unittest discover -s tests -v
```

验证结果：

- 8 个规则单测全部通过
- R2 支持 BLOCK / WARN / PASS
- R3 支持空值、JSON、数值范围校验
- 规则合并优先级为 BLOCK > WARN > PASS

端到端验证：

```bash
python3 scripts/run_demo.py
```

结果：

- R2 PASS
- R3 PASS
- Agent 继续执行
- 最终风险等级 high
- 评测 passed: true

### 遗留问题

- R2 当前用 `check_dependency.risk_level` 简化判定，后续可补真实资源存活性探测。
- R3 当前只覆盖空值、JSON、数值范围，后续可补正则、枚举、Schema 校验。
- 规则目前是硬编码，后续可改成配置化规则表。

### 下一步

- 进入 Step 3：补齐 Agent Runtime 完整能力。

---

## Step 3：Agent Runtime 完整能力

### 任务描述

补齐：

- Tool Router
- Tool Orchestrator
- maxToolCalls
- maxDepth
- timeout
- allowedRepos
- trace 采集

### 验收标准

- Agent 可以自主多步调用工具。
- 工具调用受 policy 约束。
- 每条任务都有完整 trace。

---

## Step 4：评测与报告

### 任务描述

实现：

- 任务集加载
- 证据验证
- 完成性校验
- 硬规则兜底
- pass@k / precision / recall

### 验收标准

- 30-50 条任务可复跑。
- 输出结构化评测报告。
- 失败案例可归因。

---

## Step 5：前端展示

### 任务描述

用 React 或 Vue + Ant Design 做简单页面，展示：

- 任务输入
- Agent 执行步骤
- 工具调用记录
- 风险结论
- 证据链

### 验收标准

- 页面可以展示一条任务的完整执行过程。
- 前端测试可以断言关键信息。

---

## Step 6：README、demo、简历项目描述

### 任务描述

- 写 README
- 录 demo
- 写简历项目描述
- 整理面试讲解稿

### 验收标准

- 别人可以按 README 跑起来。
- 面试时可以 5 分钟讲清项目。
