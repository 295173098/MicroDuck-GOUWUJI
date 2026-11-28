# MicroDuck-GOUWUJI

基于 [Pollen Robotics Microduck](https://github.com/pollen-robotics/microduck) 的硬件项目。本仓库收录 GOUWUJI HAT Rev A 的 KiCad 工程、Robot HAT B1 参考设计、板载 IMU 的 3D 模型，以及用于重新导出模型的脚本。机器人运行软件和控制策略见上游项目。

## GOUWUJI HAT Rev A

四个舵机座合并为一个飞特线束用的 **AMP2.0 3P**（CJT A2007WV-3P，2.00 mm 直插），用于 TTL 总线。喇叭和外接模拟麦克风各用一个 **HP1.25 两针直插座**（CJT A1251WV-2P）。板载 BMI088 保留在 U11。

Rev A 采用 MicroDuck Cream 奶油色阻焊和黑色构物纪丝印。整面彩印以奶油色和橙色为底，将实物参考图中的 MicroDuck 放大布置在板面各处。四只保留参考图原色，第五只沿用实物轮廓并换成玉绿珊瑚配色。

[![GOUWUJI HAT Rev A 顶视图，五只不同配色的 MicroDuck 铺满板面](hardware/models/gowuji-hat-rev-a-front.png)](hardware/models/gowuji-hat-rev-a-front.png)

[Rev A 整板 3D](hardware/models/gowuji-hat-rev-a.stl) · [BMI088 斜视预览](hardware/models/gowuji-hat-rev-a.png) · [五色印刷图稿](hardware/hat-rev-a/microduck-color-print.svg) · [KiCad 工程与线束针脚](hardware/hat-rev-a/README.md)

## Robot HAT B1 与 IMU 参考视图

[![Robot HAT B1 三维预览，橙色高亮标出 BMI088（U11）](hardware/models/robot-hat-b1.png)](hardware/models/robot-hat-b1.stl)

| 模型 | 内容 |
| --- | --- |
| [Robot HAT B1 · 整板 3D](hardware/models/robot-hat-b1.stl) | 含 PCB、连接器、板载 BMI088 及其他元件 |
| [BMI088（U11）· 传感器 3D](hardware/models/bmi088-u11.stl) | 从同一整板 CAD 中提取的传感器封装 |

点击上方模型链接进入 GitHub 3D 查看器，拖动旋转，滚轮缩放。也可以下载 STL 用本地 CAD 软件打开。模型来自 [Pollen Robotics 的 Robot HAT B1 发布版](https://github.com/pollen-robotics/elec_RPI_Robot_HAT/releases/tag/B1)，用于查看板卡结构和传感器位置。

## 仓库结构

| 路径 | 内容 |
| --- | --- |
| [hardware/hat-rev-a/](hardware/hat-rev-a/) | Rev A 的 KiCad 工程、连接器与线束说明 |
| [hardware/README.md](hardware/README.md) | 硬件版本、模型来源和重新生成步骤 |
| [hardware/models/](hardware/models/) | B1、Rev A 和 BMI088 的 STL 与预览图 |
| [scripts/export_hat.py](scripts/export_hat.py) | 从上游 STEP 导出模型和预览 |
| [AGENTS.md](AGENTS.md) | 仓库维护、版本溯源与验证说明 |

硬件模型沿用上游 Apache-2.0 许可证。[LICENSE](LICENSE)
