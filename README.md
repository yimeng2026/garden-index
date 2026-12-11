# garden-index · 千界花园全花园目录（自动生成）

[L index / INDEX.md](INDEX.md) 由 `tools/build_index.py` 每周自动重建：
抓取全部 garden 仓 → 按系列（G/H/I/J/K/生态）分组 → 编号/定位/CI/最近推送/专利判定。

## 为什么存在

千界花园的模板与工具是无私公开的；**能被发现才有用**。本仓是唯一的入口目录。

## 重建

```bash
python tools/build_index.py --owner yimeng2026 --out .
```

CI 每周自动重建并提交（公开数据，无需密钥）。

---

**花园运营层**：[状态登记](https://github.com/yimeng2026/garden-registry) · [证据链](https://github.com/yimeng2026/garden-evidence-chain) · [自我审计](https://github.com/yimeng2026/garden-self-audit) · [总索引](https://github.com/yimeng2026/garden-index)
