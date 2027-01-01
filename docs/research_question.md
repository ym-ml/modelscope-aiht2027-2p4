## 1.1 Does increasing the weight of an unreliable functional reward hurt web generation performance?

提高不可靠的功能奖励权重，是否会损害网站生成性能？

[WebGen-R1-algorithm-figure8](./related_work/2604.20398.pdf)

| 实验 | 视觉奖励 | 功能奖励 | 功能权重 |
|---|---|---|---:|
| E0 | VLM | 无 | 0 |
| E1 | VLM | Binary Error | 0.1 |
| E2 | VLM | Binary Error | 1.0 |
| E3 | VLM | Continuous Error | 1.0 |
| E4 | VLM | Interaction Test | 0.1 |
| E5 | VLM | Interaction Test | 1.0 |

控制模型、数据、训练预算和采样参数，并统一功能奖励的数值范围。最终使用独立的功能测试集进行评估。

分析可靠的交互奖励在提高权重之后是否带来更好的功能表现。
