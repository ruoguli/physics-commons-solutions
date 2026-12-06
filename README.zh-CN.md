# Physics Commons 研究成果库

集中管理 Physics Commons 各题的证明、否定结果和可复现计算，按永久题号分目录。

[English](README.md)

| 题目 | 结果 | 本地验证 | 公开审查 |
| --- | --- | --- | --- |
| [PC-1363](problems/PC-1363/) | 两阶段热化加速的必要充分有限中点判据 | 原始检查器通过：valid=true、L4 | 已提交，待专家决定（[#237](https://github.com/OpenRSI-Foundation/physics-commons/issues/237)） |
| [PC-3070](problems/PC-3070/) | 三节点路径上的通量型代价障碍定理 | 原始检查器通过：valid=true、L4 | 已接收，状态为机器验证（[#236](https://github.com/OpenRSI-Foundation/physics-commons/issues/236)） |
| [PC-6029](problems/PC-6029/) | 无碰撞基频三阶 RPA 响应中的布居极点 | 解析推导，复现 35 组连续模型区间计算 | 待提交，V6 专家评审 |
| [PC-6117](problems/PC-6117/) | 三角晶格平行四边形的四边环翻转连通性，最小整数门槛为 17 个顶点 | 原始检查器在延长本地时限后通过，获 L4 | 线上检查在 900 秒时超时，待延长时限重跑（[#262](https://github.com/OpenRSI-Foundation/physics-commons/issues/262)） |

本地检查器通过表示相应注册形式化定理已获验证。新颖性、物理表述与形式化的一致性以及专家接受状态分别记录；每题说明成果的适用范围。

## 管理方式

- 每个问题使用 `problems/PC-题号/`，保存论文推导、检查器输入、真实验证输出、工作记录与辅助代码。
- 根目录表格与 `problems/index.json` 记录结果、验证和公开审查状态。
- 每题保留独立依赖与复现命令。原始受限任务包由复现者通过授权渠道取得。
- 后续问题按 [贡献说明](CONTRIBUTING.md) 加入。

## 许可与归属

原创代码与 Lean 证明使用 Apache-2.0；原创说明文稿、图表与数据使用 CC BY 4.0。第三方材料保留其原有许可，详见 [LICENSE](LICENSE) 与 [NOTICE.md](NOTICE.md)。

每题记录实际使用的来源和 AI 工具。人员署名依贡献者确认信息填写。本仓库是独立成果库，不代表 OpenRSI Foundation。
