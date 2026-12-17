# 03 · Capturing the residual stream with hooks

**用钩子记录残差流**

[教材 · Read the chapter](https://ai-interpretability-by-hand.chris02.chatgpt.site/#03) · Python 3.12 · Standard library · 标准库

两位同学都记录「第 0 层最后一个位置」，一个读到 (1.5, 1)，另一个读到 (1.5, 2)。把两行实验记录写完整，就能解释差异。

Two students record “the last position of layer zero.” One sees (1.5, 1) and the other sees (1.5, 2). Add a few words to their lab notes and the discrepancy disappears.

## 练习 · Exercise

打开 `lab.py`，找到 `# TODO post`。把 MLP 写入加回注意力后的残差向量。 将 `todo("post")` 替换为你的表达式。

Find `# TODO post` in `lab.py`. Add the MLP write to the residual after attention. Replace `todo("post")` with your expression.

## 运行 · Run

从本仓库的根目录运行。练习起点会显示 `NotImplementedError`，补全代码后即可计算并测试。

Run inside this repository. The starter raises `NotImplementedError` until you fill in the marked expression.

```bash
uv sync --locked
uv run --locked python lab.py
uv run --locked python -m unittest -v
```

## 改一个条件 · Change one factor

把注意力写入置零，检查 MLP 的门是否开启。

Zero the attention write and inspect the MLP gate.

## 版本 · Revisions

Git 练习仓用 `start` 和 `solution` 两个标签。导入器已建立 `student` 分支。比较时可以留在当前分支。若用 ZIP 解压，请直接比较两个版本里的 `lab.py`。

Git users can inspect the two tags while staying on their current branch. The importer starts you on `student`. For ZIP snapshots, compare `lab.py` in each version.

```bash
git diff start solution -- lab.py
git diff solution -- lab.py
```
