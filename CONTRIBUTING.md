# 贡献指南

感谢你对 vision-algo-toolkit 的关注！这份文档说明如何高效地提交 issue 和 PR。

## 提交 Issue

- **缺陷**：使用 [Bug 报告模板](.github/ISSUE_TEMPLATE/bug_report.yml)，附上最小复现代码和环境信息。
- **功能建议**：使用 [功能建议模板](.github/ISSUE_TEMPLATE/feature_request.yml)，说清想解决的问题，而不是只给方案。
- 提交前请先搜索是否已有相同 issue。

## 开发环境

```bash
git clone https://github.com/awfds/vision-algo-toolkit.git
cd vision-algo-toolkit
pip install -e .[dev]
```

## 工作流程

1. 从 `main` 切出功能分支：`git checkout -b feat/xxx`
2. 开发并通过本地检查：
   ```bash
   ruff check src tests examples
   pytest tests -q
   ```
3. 提交 PR，按 [PR 模板](.github/PULL_REQUEST_TEMPLATE.md) 填写，CI 全绿后方可合并。
4. commit message 遵循约定式提交：`feat:` / `fix:` / `docs:` / `test:` / `chore:`

## 代码规范

- 行宽 100，ruff 默认规则集，配置见 `pyproject.toml`。
- 公开 API 必须有 docstring（Google 风格），说明参数、返回值与异常。
- 新功能需要配套单元测试；修 bug 先写能复现的测试再修。

## 发布流程（维护者）

1. 更新 `CHANGELOG.md` 与版本号（`pyproject.toml` + `src/vision_toolkit/__init__.py`）。
2. 打 tag：`git tag vX.Y.Z` 并推送，`release.yml` 会自动构建并创建 GitHub Release。
3. 检查 Release 内容，补充 highlights；重大项目在 Discussion 中公告。
