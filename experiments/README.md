# 实验记录

[研究问题](../docs/research_question.md)记录团队要验证的假设。每个实验目录保存回答一个问题所需的说明、代码、配置和结论。

| ID | 问题 | 状态 | 结论 |
|---|---|---|---|
| [001](001-reward-reliability/README.md) | 功能奖励能否把正确实现排在已知缺陷版本前面？ | 设计中 | 尚未测量 |

## 协作方式

1. 开始前在表里登记实验，复制 [TEMPLATE.md](TEMPLATE.md) 到新目录的 README。
2. 将专用入口 `run.py` 和参数文件与 README 放在一起。相同问题的不同权重或种子记为多次运行。跨实验共用的实现放到 `src/aiht2027/`，对应测试放到 `tests/`。
3. 从仓库根目录执行，在实验 README 中保留实际命令、代码提交、输入版本、运行 ID 和结果。原始日志、截图、权重放在 Git 忽略的 `outputs/<实验ID>/<运行ID>/` 下。
4. 协作者根据记录复跑关键对照。将结论和局限写回实验 README，在上表更新一句结论。若改变了评分口径，注明变更并重新跑对照。

例如在仓库根目录创建下一个实验，先将目录名改成实际主题。

```bash
experiment=experiments/002-topic
mkdir "$experiment" && cp experiments/TEMPLATE.md "$experiment/README.md"
```

实验入口就绪后，使用 `uv run --locked python "$experiment/run.py"`。数据路径以仓库根目录为基准。提交前运行 `mise run check`。
