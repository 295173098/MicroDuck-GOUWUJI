# MicroDuck-GOUWUJI

基于 [Pollen Robotics Microduck](https://github.com/pollen-robotics/microduck) 的硬件项目。本仓库收录 GOUWUJI HAT 和独立 IMU2DXL 的 KiCad 工程、接线资料与 3D 模型。机器人运行软件和控制策略见上游项目。

## HAT Rev B 和独立 IMU2DXL Rev A

参考 kissqy/Microduck-kissqy 的 HAT 排布见 [HAT Rev C 布局稿](hardware/hat-rev-c/README.md)。Rev C 保留全部器件和四层叠层，J4 与 C19 在背面，已完成器件摆位，布线待完成。

头部 HAT 负责主板供电、舵机 TTL 总线和音频。躯干的 IMU2DXL 采集身体姿态，通过同一条总线回传数据。两块板通过飞特 AMP2.0 线束分别接到躯干 DXL Hub，针序统一为 1 GND、2 +BATT、3 TTL DATA。电池供电由 BANANA 取电板引入：双香蕉插头插 NP-F550 电池触点，经自锁总电源开关按 GOUWUJI 针序接入 Hub。 [community kit 接线示意](https://github.com/jyg9/microduck-community-kit/tree/3b68c5513d3a2b51f65b05963805c3bd33a84d87#用于microduck复刻的一些pcb补充)

| 板卡 | 用途 | 文件 |
| --- | --- | --- |
| GOUWUJI HAT Rev C 布局稿 | 参考 kissqy HAT 排布的正面布局；背面放 J4 和 C19，布线待完成 | [KiCad 与布局](hardware/hat-rev-c/README.md) · [正面](hardware/models/gowuji-hat-rev-c-layout.png) · [背面](hardware/models/gowuji-hat-rev-c-layout-back.png) |
| GOUWUJI HAT Rev B | 头部主板转接、5 V 电源、舵机总线和音频 | [KiCad 与接线](hardware/hat-rev-b/README.md) · [整板 3D](hardware/models/gowuji-hat-rev-b.stl) · [顶面预览](hardware/models/gowuji-hat-rev-b.png) |
| GOUWUJI IMU2DXL Rev A | 躯干姿态，板载 LSM6DSV16X（U3） | [KiCad、接线与固件](hardware/imu2dxl-rev-a/README.md) · [整板 3D](hardware/models/gowuji-imu2dxl-rev-a.stl) · [顶面预览](hardware/models/gowuji-imu2dxl-rev-a.png) |
| GOUWUJI BANANA Rev A | 香蕉取电板，双香蕉插头取电，带自锁总电源开关和输入电容，板框与触点间距同上游实物板 | [KiCad 与接线](hardware/banana-power-rev-a/README.md) · [整板 3D](hardware/models/gowuji-banana-power-rev-a.stl) · [顶面预览](hardware/models/gowuji-banana-power-rev-a.png) |

## GOUWUJI HAT Rev A（历史版本）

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
| [hardware/models/](hardware/models/) | HAT、IMU2DXL 和参考板的 STL 与预览图 |
| [scripts/export_hat.py](scripts/export_hat.py) | 从上游 STEP 导出模型和预览 |
| [AGENTS.md](AGENTS.md) | 仓库维护、版本溯源与验证说明 |

Pollen Robotics HAT 及其派生模型沿用 [Apache-2.0](LICENSE)。IMU2DXL 硬件及派生模型沿用 [CERN-OHL-P-2.0](hardware/imu2dxl-rev-a/LICENCE.txt)。BANANA 取电板派生自 [kissqy/Microduck-kissqy](https://github.com/kissqy/Microduck-kissqy) 的香蕉取电板，上游设计资料采用 Personal Non-Commercial License。
