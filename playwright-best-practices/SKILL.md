---
name: playwright-best-practices
description: 用于编写、修改、排查或审查 Playwright 测试、测试配置及其 CI 集成。普通业务开发和独立性能分析不触发。
license: MIT
metadata:
  author: currents.dev
  version: "1.2"
---

# Playwright Best Practices

按当前任务查阅 [主题索引](guide.md) 中对应小节，再读取相关参考文档。

页面执行仅在用户明确点名 webapp-testing 时进行。获授权后沿用项目流程，先验证受影响用例。仅在共享配置变更、已知不稳定或项目要求时扩大范围或复跑。报告实际范围、失败与未验证项。
