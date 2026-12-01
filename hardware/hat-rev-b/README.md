# GOUWUJI HAT Rev B

Rev B 继承 [GOUWUJI HAT Rev A](../hat-rev-a/README.md) 的 65.0 × 30.9 mm 外形、1.0 mm 标称板厚、四层结构和 40 针主板接头。Pi 的 I²C1 继续供音频编解码器和 J5 外设使用。头部 HAT 继续为主板供电，并把主板 UART 接入 3.3 V 半双工舵机总线。

[KiCad 工程](elec_RPI_Robot_HAT.kicad_pro) · [原理图](elec_RPI_Robot_HAT.kicad_sch) · [PCB](elec_RPI_Robot_HAT.kicad_pcb) · [整板 3D](../models/gowuji-hat-rev-b.stl) · [顶面预览](../models/gowuji-hat-rev-b.png)

## IMU 与接线

Rev A 的 U11（BMI088）是 Pollen Robotics Robot HAT B1 沿用的头部传感器。Rev B 移除了该传感器及其专用供电、地址和中断支路。J4 的 15 脚（GPIO22）在 Rev B 留空，J5–J8 外设接口和 I²C 上拉电路保留。躯干姿态由 [GOUWUJI IMU2DXL Rev A](../imu2dxl-rev-a/README.md) 采集并通过舵机总线回传。使用原先从 HAT 读取 BMI088 的主机配置时，需要对应调整头部 IMU 配置。躯干节点的位置和姿态含义独立于头部传感器。 [Pollen Robotics 头部 IMU 实现](https://github.com/pollen-robotics/microduck/blob/4024f6ee4373d38ac0a60a79157bcfb57642be9c/robotd/src/head_imu.rs)

| 接口 | 板端连接器 | 针序 |
| --- | --- | --- |
| J15 舵机总线 | CJT A2007WV-3P（C225336），AMP2.0，2.00 mm | 1 GND、2 +BATT、3 TTL DATA |
| J1 喇叭 | CJT A1251WV-2P（C225090），HP1.25 | 1 SPK+、2 SPK− |
| J2 外接麦克风 | CJT A1251WV-2P（C225090），HP1.25 | 1 GND、2 MIC+ |

电池通过躯干的 DXL Hub 给 HAT、IMU2DXL 和舵机分配电源。HAT J15 的 2 脚把电池电压引入板载 5 V 降压电路。J15 与 IMU2DXL CN2 使用相同针序，按焊盘编号逐针核对线束。板载麦克风和外接模拟麦克风的音频接法沿用 Rev A。 [Rev A 音频与首次上电说明](../hat-rev-a/README.md#连接器与线束)

## 验证

KiCad 9.0.9 的 ERC 为 0 错误、6 条继承的库告警。DRC 为 0 错误、3 条继承的库告警、0 未连接、0 原理图一致性问题。Rev B 样板和整机联调待验证。Rev A 的五色彩印图稿对应 Rev A 的元件布局。

板卡源自 Pollen Robotics 的 Robot HAT B1，沿用 Apache-2.0。 [来源及模型说明](../README.md) · [许可证](../../LICENSE)
