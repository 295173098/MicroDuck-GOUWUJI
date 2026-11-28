# AGENTS.md

## 项目范围

- 根目录 `README.md` 是项目入口。用户可从该文件直接打开 Robot HAT 和 BMI088 的 GitHub 3D 视图。
- `hardware/README.md` 记录 CAD 的上游仓库、版本、源文件和本仓库的导出说明。引用 Microduck 硬件时写明板卡版本及 IMU 的位置或用途。
- 当前模型使用 Pollen Robotics 的 Robot HAT B1，传感器是板载 `U11`（BMI088）。涉及其他硬件版本的资料应标明对应版本。

## 修改与验证

- 修改 CAD 来源或预览时更新 `scripts/export_hat.py` 和 `hardware/README.md`，并从源 STEP 重新生成 `hardware/models/` 下的文件。
- 维持 STL 的毫米坐标和 GitHub 可预览的文件尺寸。确认整板保留 U11 的装配位置，独立封装使用零件局部坐标。
- 生成后打开预览图，确认橙色高亮位于 U11。检查 README 相对链接、STL 可读取性，并运行 `git diff --check`。
- 保留上游许可和归属。仅将发布所需的文档、脚本及生成文件提交到仓库。
