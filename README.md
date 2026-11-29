# pairwise-konghou-pedal

## 领域

游戏、图形与多媒体

## 主题

箜篌转调的采样点切换与双链时钟

## 说明

转调按采样点切换、双链按统一时钟重采样、踏板按边沿加状态机。

初始状态下 `av/konghou.py` 中所有函数抛出 `NotImplementedError`，测试全部失败。
修复实现后运行：

```bash
python -m pytest -q
```

期望全部通过。
