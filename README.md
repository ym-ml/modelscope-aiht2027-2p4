# AIHT2027-2.4

魔搭 AI 公开赛 2027 课题 2.4。

## RoadMap
审阅 [roadmap](roadmap.md)

## 运行

审阅 [mise.toml](./mise.toml)

| 操作 | mise | uv |
|---|---|---|
| 同步依赖 | `mise run setup` | `uv sync --locked` |
| 运行测试 | `mise run test` | `uv run --locked pytest -q` |
| 格式化代码 | `mise run fmt` | `uv run --locked ruff format src scripts tests` |
| 检查格式、lint 和测试 | `mise run check` | - |


