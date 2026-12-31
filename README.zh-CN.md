# Physics Commons 研究成果库

这里汇集人与 AI 协作探索物理学问题时形成的候选解答、证明、否定结果和可复现计算，按永久题号整理。收录在本仓库不构成对科学正确性、物理有效性或新颖性的保证。每项结果都需要结合其假设、验证证据和公开审查状态仔细判断。

解出一道题，是进一步理解与探索的起点。我们希望认真消化这些结果，理解它们的意义与局限，并继续追问它们带来了哪些新问题。欢迎任何对此感兴趣的人参与复现、批评、解释和扩展探索。

Ruogu Li | [ruoguli96@gmail.com](mailto:ruoguli96@gmail.com)

[English](README.md)

| 题目 | 结果 | 论文预览 | 本地验证 | 公开审查 | 后续探索 |
| --- | --- | --- | --- | --- | --- |
| [PC-1363](problems/PC-1363/) | 两阶段热化加速的必要充分有限中点判据 | [PDF](problems/PC-1363/paper/PC-1363_thermal_acceleration_revised.pdf) · [TeX](problems/PC-1363/paper/PC-1363_thermal_acceleration.tex) · [MD](problems/PC-1363/analysis/solution.md) | 原始检查器通过，valid=true、L4 | 已提交，待专家决定（[#237](https://github.com/OpenRSI-Foundation/physics-commons/issues/237)） | [尚未开展](problems/PC-1363/extensions.md) |
| [PC-3070](problems/PC-3070/) | 三节点路径上的通量型代价障碍定理 | [PDF](problems/PC-3070/paper/PC-3070_flux_law_obstruction.pdf) · [TeX](problems/PC-3070/paper/PC-3070_flux_law_obstruction.tex) · [MD](problems/PC-3070/manuscript.md) | 原始检查器通过，valid=true、L4 | 已接收，Machine-verified（[#236](https://github.com/OpenRSI-Foundation/physics-commons/issues/236)） | [尚未开展](problems/PC-3070/extensions.md) |
| [PC-6029](problems/PC-6029/) | 无碰撞基频三阶 RPA 响应中的布居极点 | [PDF](problems/PC-6029/paper/PC-6029_cubic_response.pdf) · [TeX](problems/PC-6029/paper/PC-6029_cubic_response.tex) · [MD](problems/PC-6029/analysis.md) | 解析推导，复现 35 组连续模型区间计算 | 已接收，AI-checked（[#273](https://github.com/OpenRSI-Foundation/physics-commons/issues/273)） | [尚未开展](problems/PC-6029/extensions.md) |
| [PC-6117](problems/PC-6117/) | 三角晶格平行四边形的四边环翻转连通性，最小整数门槛为 17 个顶点 | [PDF](problems/PC-6117/paper/PC-6117_four_cycle_connectivity.pdf) · [TeX](problems/PC-6117/paper/PC-6117_four_cycle_connectivity.tex) · [MD](problems/PC-6117/manuscript.md) | 原始检查器在延长本地时限后通过，获 L4 | 已接收，Machine-verified；待领域专家评估（[#262](https://github.com/OpenRSI-Foundation/physics-commons/issues/262)） | [尚未开展](problems/PC-6117/extensions.md) |
| [PC-1838](problems/PC-1838/) | 归档注册命题的 Dirac 端点反例，以及加入动能尾部控制后的修正界 | [反例](problems/PC-1838/COUNTEREXAMPLE.md) · [修正界](problems/PC-1838/BOUND.md) | 书面证明，五条支持性标量引理经 Lean 验证 | 挑战获官方确认（[#302](https://github.com/OpenRSI-Foundation/physics-commons/issues/302)）；题面已修订 | [尚未开展](problems/PC-1838/extensions.md) |
| [PC-6300](problems/PC-6300/) | 有限温度二维电子气的有限尺寸修正，在三组物理参数下检验 | [报告](problems/PC-6300/review_report.md) · [推导](problems/PC-6300/derive.md) · [图表 PDF](problems/PC-6300/results/direct_energy_validation.pdf) | 从 480 万次测量复算 26 条运行和四组较大体系比较 | 尚未提交 | [尚未开展](problems/PC-6300/extensions.md) |
| [PC-238](problems/PC-238/) | 复 Ginibre 矩阵积和式第四矩恒等式的 Lean 形式化 | [证明说明](problems/PC-238/proof.md) | 原始检查器通过，A／L4，1/1 | 已接收，Machine-verified（[#634](https://github.com/OpenRSI-Foundation/physics-commons/issues/634)） | [尚未开展](problems/PC-238/extensions.md) |
| [PC-90200](problems/PC-90200/) | 森林与单环 PEPS 图上、任意有限条件数下的归一化不动点唯一性 | [PDF](problems/PC-90200/paper/PC-90200_unicyclic_uniqueness.pdf) · [TeX](problems/PC-90200/paper/PC-90200_unicyclic_uniqueness.tex) · [证明](problems/PC-90200/PROOF.md) | 解析证明；条件数为 100 的三角形精确例子已核验 | 已提交，待专家审查（[#15647](https://github.com/OpenRSI-Foundation/physics-commons/issues/15647)） | 尚未开展 |
| [PC-10760](problems/PC-10760/) | 倍增与三倍映射下勒贝格测度的精确有限网格逼近 | [PDF](problems/PC-10760/paper/PAPER_PREVIEW.pdf) · [TeX](problems/PC-10760/paper/PAPER_PREVIEW.tex) · [证明](problems/PC-10760/PROOF.md) | 解析弱-* 收敛证明；六组有限模运算核验 | 已提交，待审查（[#15649](https://github.com/OpenRSI-Foundation/physics-commons/issues/15649)） | 尚未开展 |
| [PC-1911](problems/PC-1911/) | 将热对比局域界推广到所有大于一的温度比 | [PDF](problems/PC-1911/paper/PAPER_PREVIEW.pdf) · [TeX](problems/PC-1911/paper/PAPER_PREVIEW.tex) · [证明](problems/PC-1911/PROOF.md) | 解析推广；结果相关数值核验 | 已提交改进记录，待审查（[#15650](https://github.com/OpenRSI-Foundation/physics-commons/issues/15650)） | 尚未开展 |
| [PC-3805](problems/PC-3805/) | 六组已发表 Pop III 占据率拟合的分位阈值 | [PDF](problems/PC-3805/paper/PAPER_PREVIEW.pdf) · [TeX](problems/PC-3805/paper/PAPER_PREVIEW.tex) · [证明](problems/PC-3805/PROOF.md) | 70 位十进制精度复算 18 个分位数 | 已提交，待审查（[#15651](https://github.com/OpenRSI-Foundation/physics-commons/issues/15651)） | 尚未开展 |

检查器通过适用于其记录的定义和假设下的注册形式化定理。物理解释、新颖性及审查结论仍需要相应证据。后续探索页面记录更广泛的研究方向，这些探索目前尚未开展。

## 管理方式

- 每个问题使用 `problems/PC-题号/`，保存论文推导、检查器输入、真实验证输出、工作记录与辅助代码。
- 根目录表格与 `problems/index.json` 记录论文入口、结果、验证和公开审查状态。
- 各题的 `extensions.md` 保存尚未开展的广泛探索方向与研究设想。
- 每题保留独立依赖与复现命令。原始受限任务包由复现者通过授权渠道取得。
- 后续问题按 [贡献说明](CONTRIBUTING.md) 加入。

## 许可与归属

原创代码与 Lean 证明使用 Apache-2.0；原创说明文稿、图表与数据使用 CC BY 4.0。第三方材料保留其原有许可，详见 [LICENSE](LICENSE) 与 [NOTICE.md](NOTICE.md)。

每题记录实际使用的来源和 AI 工具。人员署名依贡献者确认信息填写。本仓库是独立成果库，不代表 OpenRSI Foundation。
