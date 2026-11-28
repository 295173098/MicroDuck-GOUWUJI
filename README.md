# MicroDuck-GOUWUJI

基于 [Pollen Robotics Microduck](https://github.com/pollen-robotics/microduck) 的项目起点。本仓库收录 Robot HAT 硬件参考、板载 IMU 的 3D 模型，以及用于重新导出模型的脚本。机器人运行软件和控制策略见上游项目。

## HAT 与 IMU 3D 视图

[![Robot HAT B1 三维预览，橙色高亮标出 BMI088（U11）](hardware/models/robot-hat-b1.png)](hardware/models/robot-hat-b1.stl)

| 模型 | 内容 |
| --- | --- |
| [Robot HAT B1 · 整板 3D](hardware/models/robot-hat-b1.stl) | 含 PCB、连接器、板载 BMI088 及其他元件 |
| [BMI088（U11）· 传感器 3D](hardware/models/bmi088-u11.stl) | 从同一整板 CAD 中提取的传感器封装 |

点击上方模型链接进入 GitHub 3D 查看器，拖动旋转，滚轮缩放。也可以下载 STL 用本地 CAD 软件打开。模型来自 [Pollen Robotics 的 Robot HAT B1 发布版](https://github.com/pollen-robotics/elec_RPI_Robot_HAT/releases/tag/B1)，用于查看板卡结构和传感器位置。

## 仓库结构

| 路径 | 内容 |
| --- | --- |
| [hardware/README.md](hardware/README.md) | 硬件版本、模型来源和重新生成步骤 |
| [hardware/models/](hardware/models/) | 两个 STL 模型和整板预览图 |
| [scripts/export_hat.py](scripts/export_hat.py) | 从上游 STEP 导出模型和预览 |
| [AGENTS.md](AGENTS.md) | 仓库维护、版本溯源与验证说明 |

硬件模型沿用上游 Apache-2.0 许可证。[LICENSE](LICENSE)
